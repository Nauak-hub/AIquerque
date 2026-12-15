"""Testes de integração da partida no terminal, sem depender de teclado real."""

import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from aiquerque.board import Board
from aiquerque.game import Game
from aiquerque.move import Move
from aiquerque.piece import Piece
from aiquerque.terminal import run_match
from main import main


def make_game(*pieces):
    """Monta um cenário com triplas (casa, cor, é dama)."""
    board = Board(setup=False)
    for square, color, king in pieces:
        board.place_piece(square, Piece(color, king))
    return Game(board=board)


class TestTerminal(unittest.TestCase):
    """Verifica a interação do terminal com as regras de Game e Board."""

    def run_input(self, game, answers):
        """Simula respostas e captura as mensagens sem imprimir no executor."""
        output = StringIO()
        with patch("builtins.input", side_effect=answers) as read:
            with redirect_stdout(output):
                result = run_match(game)
        return result, output.getvalue(), read.call_count

    def test_initial_display(self):
        """O tabuleiro inicial e as opções aparecem antes da primeira escolha."""
        game = Game()
        result, text, calls = self.run_input(game, ["q"])
        self.assertIsNone(result)
        self.assertIn("Brancas: 12 | Pretas: 12", text)
        self.assertIn("Vez das brancas", text)
        self.assertIn("1. ((5, 0), (4, 1))", text)
        self.assertIn("7. ((5, 6), (4, 7))", text)
        self.assertEqual(calls, 1)

    def test_alternating_turns(self):
        """Duas escolhas reais alternam as cores e atualizam a matriz."""
        game = Game()
        _, text, _ = self.run_input(game, ["1", "1", "q"])
        self.assertIn("Vez das pretas", text)
        self.assertEqual(text.count("Vez das brancas"), 2)
        self.assertEqual(game.turn_count, 2)
        self.assertEqual(game.current_player.color, "white")
        self.assertEqual(game.board.get_piece((4, 1)).color, "white")
        self.assertEqual(game.board.get_piece((3, 0)).color, "black")

    def test_invalid_inputs(self):
        """Entradas inválidas não contam como turnos nem mudam o jogador."""
        game = Game()
        _, text, calls = self.run_input(game, ["abc", "0", "8", "1", "q"])
        self.assertEqual(text.count("Opcao invalida."), 3)
        self.assertEqual(calls, 5)
        self.assertEqual(game.turn_count, 1)
        self.assertEqual(game.current_player.color, "black")

    def test_quit(self):
        """q encerra a sessão sem declarar empate ou modificar a partida."""
        game = Game()
        before = str(game.board)
        result, text, _ = self.run_input(game, ["q"])
        self.assertIsNone(result)
        self.assertIn("Partida interrompida.", text)
        self.assertNotIn("Resultado:", text)
        self.assertEqual(str(game.board), before)
        self.assertEqual(game.turn_count, 0)
        self.assertIsNone(game.result())

    def test_uppercase_quit(self):
        """A opção Q também funciona com espaços."""
        game = Game()
        result, text, _ = self.run_input(game, [" Q "])
        self.assertIsNone(result)
        self.assertIn("Partida interrompida.", text)
        self.assertEqual(game.turn_count, 0)

    def test_eof(self):
        """Fim de entrada encerra sem propagar EOFError."""
        game = Game()
        result, text, _ = self.run_input(game, [EOFError()])
        self.assertIsNone(result)
        self.assertIn("Partida interrompida.", text)
        self.assertEqual(game.turn_count, 0)

    def test_keyboard_interrupt(self):
        """Ctrl+C durante a escolha interrompe sem traceback."""
        game = Game()
        result, text, _ = self.run_input(game, [KeyboardInterrupt()])
        self.assertIsNone(result)
        self.assertIn("Partida interrompida.", text)
        self.assertEqual(game.turn_count, 0)

    def test_capture_and_white_win(self):
        """A última captura exibe o resultado e não pede outro movimento."""
        game = make_game(((5, 0), "white", False), ((4, 1), "black", False))
        result, text, calls = self.run_input(game, ["1"])
        self.assertEqual(result, "white")
        self.assertIn("Captura obrigatoria!", text)
        self.assertIn("Resultado: vitoria das brancas!", text)
        self.assertIn("Brancas: 1 | Pretas: 0", text)
        self.assertEqual(calls, 1)

    def test_multiple_capture(self):
        """A opção de dois saltos aplica a sequência inteira em um turno."""
        game = make_game(((5, 0), "white", False), ((4, 1), "black", False),
                         ((2, 3), "black", False))
        result, text, calls = self.run_input(game, ["1"])
        self.assertEqual(result, "white")
        self.assertIn("((5, 0), (3, 2), (1, 4))", text)
        self.assertEqual(game.turn_count, 1)
        self.assertEqual(calls, 1)
        self.assertEqual(game.board.get_piece((1, 4)).color, "white")
        self.assertEqual(game.board.count_pieces("black"), 0)

    def test_promotion(self):
        """A promoção é exibida como B no tabuleiro e a vez passa às pretas."""
        game = make_game(((1, 2), "white", False), ((5, 6), "black", True))
        # A segunda opção chega a (0, 3), promovendo a peça.
        result, text, _ = self.run_input(game, ["2", "q"])
        self.assertIsNone(result)
        self.assertTrue(game.board.get_piece((0, 3)).is_king)
        self.assertIn("0 . . . B . . . .", text)
        self.assertIn("Vez das pretas", text)
        self.assertEqual(game.quiet_turns, 0)

    def test_black_win(self):
        """Uma partida já terminada por bloqueio não solicita entrada."""
        game = make_game(((0, 1), "white", False), ((7, 0), "black", True))
        result, text, calls = self.run_input(game, [])
        self.assertEqual(result, "black")
        self.assertIn("Resultado: vitoria das pretas!", text)
        self.assertEqual(calls, 0)

    def test_threefold_draw(self):
        """Duas repetições completas, escolhidas por números, encerram a partida."""
        def scenario():
            return make_game(((7, 0), "white", True), ((0, 7), "black", True))

        # Descobrimos os índices para um ciclo conhecido em uma partida de
        # referência. O terminal recebe apenas os números, como um humano.
        reference = scenario()
        cycle = (((7, 0), (6, 1)), ((0, 7), (1, 6)),
                 ((6, 1), (7, 0)), ((1, 6), (0, 7)))
        answers = []
        for path in cycle * 2:
            move = Move(path)
            answers.append(str(reference.legal_moves().index(move) + 1))
            reference.play_turn(move)
        game = scenario()
        result, text, calls = self.run_input(game, answers)
        self.assertEqual(result, "draw")
        self.assertIn("Resultado: empate!", text)
        self.assertEqual(game.turn_count, 8)
        self.assertEqual(calls, 8)

    def test_complete_match_from_initial_board(self):
        """Escolher sempre a primeira opção termina uma partida real de 24 peças."""
        game = Game()
        output = StringIO()
        # A entrada é sempre 1; as regras de Game e Board são reais.
        with patch("builtins.input", return_value="1") as read, redirect_stdout(output):
            result = run_match(game)
        self.assertIn(result, ("white", "black", "draw"))
        self.assertEqual(result, game.result())
        self.assertEqual(read.call_count, game.turn_count)
        self.assertGreater(game.turn_count, 2)
        self.assertIn("Resultado:", output.getvalue())

    def test_main_default(self):
        """Sem opções, main inicia o modo interativo."""
        with patch("main.run_match") as play, redirect_stdout(StringIO()):
            main([])
        play.assert_called_once_with()

    def test_main_demo(self):
        """--demo seleciona apenas as demonstrações anteriores."""
        with patch("main.demo") as demo, patch("main.run_match") as play:
            main(["--demo"])
        demo.assert_called_once_with()
        play.assert_not_called()


if __name__ == "__main__":
    unittest.main()
