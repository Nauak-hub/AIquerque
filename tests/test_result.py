"""Testes das condições de vitória, derrota, empate e do histórico."""

import unittest

from aiquerque.board import Board
from aiquerque.game import Game
from aiquerque.move import Move
from aiquerque.piece import Piece


def make_game(*pieces):
    """Monta uma partida a partir de triplas (casa, cor, is_king)."""
    board = Board(setup=False)
    for square, color, is_king in pieces:
        board.place_piece(square, Piece(color, is_king))
    return Game(board=board)


def distant_kings():
    """Duas damas afastadas, sem capturas nos ciclos de teste."""
    return make_game(((7, 0), "white", True), ((0, 7), "black", True))


# Quatro turnos devolvem ambas as damas à posição inicial.
CYCLE = (((7, 0), (6, 1)), ((0, 7), (1, 6)),
         ((6, 1), (7, 0)), ((1, 6), (0, 7)))


def play_cycle(game):
    """Executa um ciclo completo sem modificar o histórico diretamente."""
    for path in CYCLE:
        game.play_turn(Move(path))


class TestResult(unittest.TestCase):
    """Verifica resultados por jogadas reais e cenários controlados."""

    def test_initial_ongoing(self):
        """A posição inicial normal não possui vencedor ou empate."""
        game = Game()
        self.assertIsNone(game.result())
        self.assertEqual(game.quiet_turns, 0)
        self.assertEqual(len(game.legal_moves()), 7)

    def test_white_wins_last_capture(self):
        """Capturar a última preta produz vitória branca."""
        game = make_game(((5, 0), "white", False), ((4, 1), "black", False))
        game.play_turn(game.legal_moves()[0])
        self.assertEqual(game.result(), "white")
        self.assertEqual(game.current_player.color, "black")
        self.assertEqual(game.turn_count, 1)

    def test_black_wins_last_capture(self):
        """Depois de um passo branco, a preta captura a última branca."""
        game = make_game(((5, 2), "white", False), ((3, 2), "black", False))
        game.play_turn(Move(((5, 2), (4, 3))))
        game.play_turn(Move(((3, 2), (5, 4)), ((4, 3),)))
        self.assertEqual(game.result(), "black")
        self.assertEqual(game.turn_count, 2)

    def test_white_no_pieces(self):
        """Brancas sem material perdem na posição inicial personalizada."""
        game = make_game(((2, 1), "black", False))
        self.assertEqual(game.result(), "black")

    def test_black_no_pieces(self):
        """Pretas sem material perdem mesmo antes do primeiro turno."""
        game = make_game(((5, 0), "white", False))
        self.assertEqual(game.result(), "white")
        self.assertEqual(game.legal_moves(), [])

    def test_empty_artificial_board(self):
        """Caso artificial sem material de ambos: perde a cor da vez."""
        self.assertEqual(Game(board=Board(setup=False)).result(), "black")

    def test_white_blocked(self):
        """Peça branca bloqueada perde mesmo sem ter sido capturada."""
        game = make_game(((1, 0), "white", False), ((0, 1), "black", False))
        self.assertEqual(game.board.count_pieces("white"), 1)
        self.assertEqual(game.result(), "black")

    def test_black_blocked_after_turn(self):
        """A vitória branca ocorre quando chega a vez da preta bloqueada."""
        game = make_game(((5, 0), "white", True), ((7, 6), "white", False),
                         ((6, 7), "black", False))
        self.assertIsNone(game.result())
        game.play_turn(Move(((5, 0), (4, 1))))
        self.assertEqual(game.result(), "white")
        self.assertEqual(game.board.count_pieces("black"), 1)

    def test_initial_position_counted(self):
        """A posição de partida é a primeira ocorrência do histórico."""
        game = distant_kings()
        self.assertEqual(game._position_counts, {game._position_key(): 1})

    def test_second_occurrence_ongoing(self):
        """A primeira repetição produz duas ocorrências, não um empate."""
        game = distant_kings()
        play_cycle(game)
        self.assertEqual(game._position_counts[game._position_key()], 2)
        self.assertIsNone(game.result())

    def test_threefold_repetition(self):
        """A terceira ocorrência termina a partida após oito turnos."""
        game = distant_kings()
        play_cycle(game)
        play_cycle(game)
        self.assertEqual(game.result(), "draw")
        self.assertEqual(game.turn_count, 8)
        self.assertEqual(game.quiet_turns, 8)
        self.assertEqual(game.legal_moves(), [])

    def test_position_key_includes_turn(self):
        """A mesma matriz com outra cor na vez tem outra chave."""
        game = distant_kings()
        key = game._position_key()
        # Isolamos o componente da chave sem alterar nenhuma peça.
        game._current_index = 1
        self.assertNotEqual(game._position_key(), key)

    def test_position_key_includes_king(self):
        """Peça comum e dama não representam a mesma posição."""
        common = make_game(((5, 0), "white", False), ((0, 7), "black", True))
        king = make_game(((5, 0), "white", True), ((0, 7), "black", True))
        self.assertNotEqual(common._position_key(), king._position_key())

    def test_position_key_by_content(self):
        """Instâncias distintas com conteúdo igual têm a mesma chave."""
        first, second = distant_kings(), distant_kings()
        self.assertIsNot(first.board.get_piece((7, 0)), second.board.get_piece((7, 0)))
        self.assertEqual(first._position_key(), second._position_key())

    def test_quiet_turn_increment(self):
        """Dois deslocamentos sem promoção ou captura somam dois turnos."""
        game = Game()
        game.play_turn(Move(((5, 0), (4, 1))))
        game.play_turn(Move(((2, 1), (3, 0))))
        self.assertEqual(game.quiet_turns, 2)

    def test_capture_resets_quiet_turns(self):
        """Uma captura depois de um movimento comum zera o contador."""
        game = make_game(((5, 2), "white", False), ((3, 2), "black", False))
        game.play_turn(Move(((5, 2), (4, 3))))
        self.assertEqual(game.quiet_turns, 1)
        game.play_turn(game.legal_moves()[0])
        self.assertEqual(game.quiet_turns, 0)

    def test_promotion_resets_quiet_turns(self):
        """Uma promoção sem captura também reinicia a contagem."""
        game = make_game(((2, 1), "white", False), ((0, 7), "black", True))
        game.play_turn(Move(((2, 1), (1, 2))))
        game.play_turn(Move(((0, 7), (1, 6))))
        self.assertEqual(game.quiet_turns, 2)
        game.play_turn(Move(((1, 2), (0, 3))))
        self.assertEqual(game.quiet_turns, 0)
        self.assertTrue(game.board.get_piece((0, 3)).is_king)

    def test_existing_king_does_not_reset(self):
        """Uma dama que retorna à última linha não é promovida de novo."""
        game = distant_kings()
        play_cycle(game)
        self.assertEqual(game.quiet_turns, 4)

    def test_forty_quiet_turns(self):
        """Ciclos de 4 e 6 posições evitam a terceira ocorrência antes de 40."""
        white = ((5, 2), (6, 3), (7, 2), (6, 1))
        black = ((0, 5), (1, 6), (2, 7), (3, 6), (2, 5), (1, 4))
        game = make_game((white[0], "white", True), (black[0], "black", True))
        # Cada cor alterna sua própria sequência. Não há captura nem promoção.
        for i in range(20):
            for path in (white, black):
                self.assertIsNone(game.result())
                game.play_turn(Move((path[i % len(path)], path[(i + 1) % len(path)])))
                if game.turn_count == 39:
                    self.assertEqual(game.quiet_turns, 39)
                    self.assertIsNone(game.result())
        self.assertEqual(game.turn_count, 40)
        self.assertEqual(game.quiet_turns, 40)
        self.assertLess(max(game._position_counts.values()), 3)
        self.assertEqual(game.result(), "draw")

    def test_win_precedes_draw(self):
        """Isola a prioridade: vitória por bloqueio vence os dois limiares."""
        game = make_game(((1, 0), "white", False), ((0, 1), "black", False))
        # Injetamos os limiares apenas neste teste de prioridade.
        game._quiet_turns = 40
        game._position_counts[game._position_key()] = 3
        self.assertEqual(game.result(), "black")

    def test_reject_after_win(self):
        """Não é permitido jogar após vitória, mesmo se Board aceitar."""
        game = make_game(((5, 0), "white", False))
        before = str(game.board)
        with self.assertRaisesRegex(ValueError, "partida já terminou"):
            game.play_turn(Move(((5, 0), (4, 1))))
        self.assertEqual(str(game.board), before)
        self.assertEqual(game.turn_count, 0)

    def test_reject_after_draw(self):
        """Após empate, a posição e os contadores permanecem inalterados."""
        game = distant_kings()
        play_cycle(game)
        play_cycle(game)
        before = (str(game.board), game.turn_count, game.quiet_turns,
                  game.current_player.color, game._position_counts.copy())
        with self.assertRaisesRegex(ValueError, "partida já terminou"):
            game.play_turn(Move(CYCLE[0]))
        self.assertEqual(before, (str(game.board), game.turn_count, game.quiet_turns,
                                  game.current_player.color, game._position_counts))

    def test_invalid_turn_does_not_change_history(self):
        """Jogada inválida não altera contadores nem registra ocorrência."""
        game = distant_kings()
        game.play_turn(Move(CYCLE[0]))
        before = game._position_counts.copy()
        with self.assertRaises(ValueError):
            game.play_turn(Move(CYCLE[0]))
        self.assertEqual(game._position_counts, before)
        self.assertEqual(game.quiet_turns, 1)
        self.assertEqual(game.turn_count, 1)
        self.assertEqual(game.current_player.color, "black")

    def test_queries_do_not_change_history(self):
        """Consultar resultado e jogadas não conta como um novo turno."""
        game = distant_kings()
        before = game._position_counts.copy()
        for _ in range(5):
            self.assertIsNone(game.result())
            self.assertTrue(game.legal_moves())
        self.assertEqual(game._position_counts, before)
        self.assertEqual(game.quiet_turns, 0)

    def test_independent_histories(self):
        """Cada Game possui seu próprio histórico e contador."""
        first, second = distant_kings(), distant_kings()
        play_cycle(first)
        self.assertEqual(second._position_counts[second._position_key()], 1)
        self.assertEqual(second.quiet_turns, 0)
        self.assertEqual(first.quiet_turns, 4)

    def test_quiet_turns_read_only(self):
        """O contador é uma propriedade sem setter público."""
        game = Game()
        with self.assertRaises(AttributeError):
            game.quiet_turns = 40


if __name__ == "__main__":
    unittest.main()
