"""Testes da avaliação de material e integração com as regras existentes."""

import unittest

from aiquerque.board import Board
from aiquerque.evaluation import evaluate, MAN_VALUE, KING_VALUE
from aiquerque.game import Game
from aiquerque.move import Move
from aiquerque.piece import Piece


class TestEvaluation(unittest.TestCase):
    """Verifica a pontuação, as perspectivas e a preservação do estado."""

    def test_weights(self):
        """Confirma os pesos definidos para comuns e damas."""
        self.assertEqual((MAN_VALUE, KING_VALUE), (1, 3))

    def test_initial_board(self):
        """As doze peças de cada lado começam com material igual."""
        board = Board()
        for color in ("white", "black"):
            with self.subTest(color=color):
                self.assertEqual(evaluate(board, color), 0)

    def test_empty_board(self):
        """Um tabuleiro vazio tem diferença material zero, não resultado de jogo."""
        board = Board(setup=False)
        self.assertEqual(evaluate(board, "white"), 0)
        self.assertEqual(evaluate(board, "black"), 0)

    def test_common_piece(self):
        """Uma peça comum vale exatamente um ponto para a própria cor."""
        for color in ("white", "black"):
            with self.subTest(color=color):
                board = Board(setup=False)
                board.place_piece((5, 0), Piece(color))
                self.assertEqual(evaluate(board, color), 1)

    def test_king_value(self):
        """Uma dama vale três pontos, em ambas as cores."""
        for color in ("white", "black"):
            with self.subTest(color=color):
                board = Board(setup=False)
                board.place_piece((3, 2), Piece(color, True))
                self.assertEqual(evaluate(board, color), 3)

    def test_mixed_material(self):
        """Duas comuns e uma dama brancas contra uma dama preta: 5 - 3."""
        board = Board(setup=False)
        board.place_piece((5, 0), Piece("white"))
        board.place_piece((5, 2), Piece("white"))
        board.place_piece((7, 0), Piece("white", True))
        board.place_piece((0, 7), Piece("black", True))
        self.assertEqual(evaluate(board, "white"), 2)
        self.assertEqual(evaluate(board, "black"), -2)

    def test_equal_material_different_counts(self):
        """Três comuns têm o mesmo material de uma dama."""
        board = Board(setup=False)
        for square in ((5, 0), (5, 2), (5, 4)):
            board.place_piece(square, Piece("white"))
        board.place_piece((0, 7), Piece("black", True))
        self.assertEqual(evaluate(board, "white"), 0)
        self.assertEqual(evaluate(board, "black"), 0)

    def test_opposite_perspectives(self):
        """A troca da perspectiva inverte exatamente o sinal da avaliação."""
        board = Board(setup=False)
        board.place_piece((5, 0), Piece("white"))
        board.place_piece((0, 7), Piece("black", True))
        self.assertEqual(evaluate(board, "white"), -2)
        self.assertEqual(evaluate(board, "black"), 2)
        self.assertEqual(evaluate(board, "white"), -evaluate(board, "black"))

    def test_invalid_color(self):
        """Cores e tipos inválidos não são aceitos."""
        for color in ("red", "WHITE", "", None, 1):
            with self.subTest(color=color):
                with self.assertRaises(ValueError):
                    evaluate(Board(), color)

    def test_invalid_board(self):
        """Somente objetos Board podem ser avaliados."""
        for board in (None, [], "board", Piece("white")):
            with self.subTest(board=board):
                with self.assertRaises(ValueError):
                    evaluate(board, "white")

    def test_evaluation_does_not_mutate(self):
        """Consultas repetidas preservam casas, identidade e estado das peças."""
        board = Board()
        piece = board.get_piece((5, 0))
        before = str(board)
        self.assertEqual(evaluate(board, "white"), evaluate(board, "white"))
        self.assertEqual(str(board), before)
        self.assertIs(board.get_piece((5, 0)), piece)
        self.assertFalse(piece.is_king)

    def test_simple_move_preserves_score(self):
        """Deslocar sem capturar ou promover não muda o material."""
        board = Board()
        before = evaluate(board, "white")
        board.apply_move(Move(((5, 0), (4, 1))))
        self.assertEqual(evaluate(board, "white"), before)

    def test_capture_king_changes_score(self):
        """Capturar uma dama adversária melhora a avaliação em três pontos."""
        board = Board(setup=False)
        board.place_piece((5, 0), Piece("white"))
        board.place_piece((4, 1), Piece("black", True))
        before = evaluate(board, "white")
        board.apply_move(board.legal_moves("white")[0])
        self.assertEqual(evaluate(board, "white") - before, 3)

    def test_promotion_changes_score_in_copy(self):
        """Promover aumenta em dois pontos e não afeta a posição original."""
        board = Board(setup=False)
        board.place_piece((1, 2), Piece("white"))
        board.place_piece((7, 0), Piece("black", True))
        before = evaluate(board, "white")
        clone = board.copy()
        clone.apply_move(Move(((1, 2), (0, 3))))
        self.assertEqual(evaluate(clone, "white"), before + 2)
        self.assertEqual(evaluate(board, "white"), before)
        self.assertFalse(board.get_piece((1, 2)).is_king)

    def test_material_is_not_terminal_result(self):
        """Material equilibrado pode coexistir com derrota por bloqueio."""
        board = Board(setup=False)
        board.place_piece((0, 1), Piece("white"))
        board.place_piece((7, 0), Piece("black"))
        game = Game(board=board)
        self.assertEqual(evaluate(board, "white"), 0)
        self.assertEqual(game.result(), "black")


if __name__ == "__main__":
    unittest.main()
