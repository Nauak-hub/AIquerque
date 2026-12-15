"""Validação integrada da Fase 02, sem implementar uma estratégia de IA."""

import random
import subprocess
import sys
import unittest
from pathlib import Path

from aiquerque.game import Game


# Cada escolha usa somente a lista legal. A semente torna o sorteio repetível.
def simulate_match(test, white_mode="random", black_mode="random", seed=0):
    """Executa uma partida e verifica invariantes depois de cada turno."""
    rng = random.Random(seed)
    game = Game()
    # Histórico independente, usando o texto do tabuleiro e a cor da vez.
    key = (str(game.board), game.current_player.color)
    seen = {key: 1}
    quiet = captures = promotions = 0

    # Limite de segurança do teste: não é uma regra adicional do jogo.
    for _ in range(1200):
        result = game.result()
        if result is not None:
            break

        color = game.current_player.color
        opponent = "black" if color == "white" else "white"
        before = str(game.board)
        turns = game.turn_count
        own = game.board.count_pieces(color)
        enemy = game.board.count_pieces(opponent)
        moves = game.legal_moves()
        test.assertTrue(moves)
        test.assertEqual(str(game.board), before)
        test.assertEqual(game.turn_count, turns)
        test.assertEqual(game.current_player.color, color)
        # A prioridade de captura deve ser uniforme na lista de alternativas.
        if game.board.capture_moves(color):
            test.assertTrue(all(move.captures for move in moves))

        mode = white_mode if color == "white" else black_mode
        if mode == "first":
            move = moves[0]
        elif mode == "last":
            move = moves[-1]
        else:
            move = rng.choice(moves)

        piece = game.board.get_piece(move.path[0])
        was_king = piece.is_king
        # Aplicar a mesma jogada em uma cópia não altera o estado real.
        clone = game.board.copy()
        clone.apply_move(move)
        test.assertEqual(str(game.board), before)
        test.assertEqual(piece.is_king, was_king)

        # Somente Game altera a partida e atualiza o histórico.
        game.play_turn(move)
        test.assertEqual(str(game.board), str(clone))
        test.assertEqual(game.current_player.color, opponent)
        test.assertEqual(game.turn_count, turns + 1)
        test.assertEqual(game.board.count_pieces(color), own)
        test.assertEqual(game.board.count_pieces(opponent), enemy - len(move.captures))
        test.assertEqual(len(move.captures), len(set(move.captures)))
        test.assertIs(game.board.get_piece(move.path[-1]), piece)
        promoted = not was_king and move.path[-1][0] == (0 if color == "white" else 7)
        test.assertEqual(piece.is_king, was_king or promoted)
        captures += len(move.captures)
        promotions += int(promoted)
        quiet = 0 if move.captures or promoted else quiet + 1
        test.assertEqual(game.quiet_turns, quiet)

        # Nenhuma peça pode ocupar casa clara ou aparecer em duas casas.
        occupied = []
        for row, line in enumerate(game.board.cells):
            for col, cell in enumerate(line):
                if cell is not None:
                    test.assertEqual((row + col) % 2, 1)
                    occupied.append(id(cell))
        test.assertEqual(len(occupied), len(set(occupied)))
        test.assertEqual(len(occupied), 24 - captures)

        # Calcula a condição esperada com o histórico independente.
        key = (str(game.board), opponent)
        seen[key] = seen.get(key, 0) + 1
        if game.board.count_pieces(opponent) == 0 or not game.board.legal_moves(opponent):
            expected = color
        elif seen[key] >= 3 or quiet >= 40:
            expected = "draw"
        else:
            expected = None
        test.assertEqual(game.result(), expected)
    else:
        test.fail("Partida excedeu o limite de segurança do teste.")

    # Depois do resultado não é permitido executar outra jogada.
    test.assertIn(result, ("white", "black", "draw"))
    test.assertEqual(game.legal_moves(), [])
    return {"white_mode": white_mode, "black_mode": black_mode, "seed": seed,
            "result": result, "turns": game.turn_count, "captures": captures,
            "promotions": promotions, "white": game.board.count_pieces("white"),
            "black": game.board.count_pieces("black")}


class TestPhase02(unittest.TestCase):
    """Testa a integração das regras em partidas e processos independentes."""

    def test_fixed_choice_matches(self):
        """Primeira/última alternativa em quatro combinações de jogadores."""
        for white in ("first", "last"):
            for black in ("first", "last"):
                with self.subTest(white=white, black=black):
                    simulate_match(self, white, black)

    def test_seeded_random_matches(self):
        """24 partidas com escolhas sorteadas e sementes de 0 a 23."""
        for seed in range(24):
            with self.subTest(seed=seed):
                simulate_match(self, seed=seed)

    def test_reproducible_match(self):
        """A mesma semente produz as mesmas métricas e o mesmo resultado."""
        self.assertEqual(simulate_match(self, seed=7), simulate_match(self, seed=7))

    def run_cli(self, args, answers=""):
        """Executa main.py em outro processo com limite de segurança."""
        root = Path(__file__).resolve().parents[1]
        return subprocess.run([sys.executable, "main.py", *args], cwd=root,
                              input=answers, text=True, capture_output=True,
                              timeout=15, encoding="utf-8", env=None)

    def test_cli_complete_match(self):
        """Uma partida real pelo terminal termina sem erro ou entrada extra."""
        process = self.run_cli([], "1\n" * 1200)
        self.assertEqual(process.returncode, 0, process.stderr)
        self.assertEqual(process.stderr, "")
        self.assertIn("Resultado: vitoria das pretas!", process.stdout)
        self.assertIn("Turnos completos: 44", process.stdout)
        self.assertIn("Brancas: 0 | Pretas: 8", process.stdout)

    def test_cli_invalid_input_and_quit(self):
        """Entrada inválida e saída voluntária não executam turno."""
        process = self.run_cli([], "abc\n0\nq\n")
        self.assertEqual(process.returncode, 0, process.stderr)
        self.assertEqual(process.stderr, "")
        self.assertIn("Opcao invalida", process.stdout)
        self.assertIn("Partida interrompida.", process.stdout)
        self.assertNotIn("Resultado:", process.stdout)
        self.assertNotIn("Vez das pretas", process.stdout)

    def test_cli_demo(self):
        """Demonstrações anteriores funcionam sem solicitar entrada."""
        process = self.run_cli(["--demo"])
        self.assertEqual(process.returncode, 0, process.stderr)
        self.assertEqual(process.stderr, "")
        self.assertIn("Resultado por repeticao: draw", process.stdout)
        self.assertNotIn("Escolha uma jogada", process.stdout)


if __name__ == "__main__":
    unittest.main()
