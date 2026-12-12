"""Testes unitários da classe Piece, independentes de tabuleiro e interface."""

import unittest

from aiquerque.piece import Piece


class TestPiece(unittest.TestCase):
    """Verifica criação, validação, promoção e encapsulamento das peças."""

    def test_white_piece(self):
        """Uma peça branca começa como peça comum."""
        piece = Piece("white")
        self.assertEqual(piece.color, "white")
        self.assertFalse(piece.is_king)

    def test_black_piece(self):
        """Uma peça preta começa como peça comum."""
        piece = Piece("black")
        self.assertEqual(piece.color, "black")
        self.assertFalse(piece.is_king)

    def test_create_king(self):
        """É possível criar diretamente uma dama para cenários de teste."""
        # Testamos as duas cores sem duplicar o código de verificação.
        for color in ("white", "black"):
            with self.subTest(color=color):
                piece = Piece(color, is_king=True)
                self.assertEqual(piece.color, color)
                self.assertTrue(piece.is_king)

    def test_invalid_color(self):
        """Cores fora do conjunto permitido são rejeitadas."""
        for color in ("red", "WHITE", "", None):
            with self.subTest(color=color):
                # O teste passa somente se o erro esperado ocorrer.
                with self.assertRaises(ValueError):
                    Piece(color)

    def test_invalid_king_value(self):
        """O estado de promoção deve ser booleano, não texto ou número."""
        for value in ("False", 1, None):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    Piece("white", is_king=value)

    def test_promote(self):
        """Promover transforma uma peça comum em dama."""
        for color in ("white", "black"):
            with self.subTest(color=color):
                piece = Piece(color)
                piece.promote()
                self.assertTrue(piece.is_king)
                # A cor não pode mudar durante a promoção.
                self.assertEqual(piece.color, color)

    def test_promote_twice(self):
        """Promover uma dama novamente não altera sua cor ou seu tipo."""
        piece = Piece("black")
        piece.promote()
        piece.promote()
        self.assertTrue(piece.is_king)
        self.assertEqual(piece.color, "black")

    def test_independent_pieces(self):
        """Promover uma instância não promove outra peça da mesma cor."""
        first = Piece("white")
        second = Piece("white")
        first.promote()
        self.assertTrue(first.is_king)
        self.assertFalse(second.is_king)

    def test_color_read_only(self):
        """A interface pública não permite trocar a cor por atribuição."""
        piece = Piece("white")
        with self.assertRaises(AttributeError):
            piece.color = "black"
        self.assertEqual(piece.color, "white")

    def test_king_read_only(self):
        """A promoção deve acontecer pelo método, não por atribuição pública."""
        piece = Piece("white")
        with self.assertRaises(AttributeError):
            piece.is_king = True
        self.assertFalse(piece.is_king)


# Também permite executar apenas este módulo de testes.
if __name__ == "__main__":
    unittest.main()
