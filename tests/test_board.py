"""Testes da estrutura do tabuleiro, sem regras de movimentação."""

import unittest

from aiquerque.board import Board
from aiquerque.piece import Piece


class TestBoard(unittest.TestCase):
    """Verifica a configuração, as consultas e a independência de cópias."""

    def test_dimensions(self):
        """O tabuleiro possui oito linhas de oito casas."""
        board = Board()
        self.assertEqual(len(board.cells), 8)
        self.assertTrue(all(len(row) == 8 for row in board.cells))

    def test_initial_counts(self):
        """A posição inicial possui doze peças de cada cor e 40 vazias."""
        board = Board()
        self.assertEqual(board.count_pieces("white"), 12)
        self.assertEqual(board.count_pieces("black"), 12)
        self.assertEqual(sum(cell is None for row in board.cells for cell in row), 40)

    def test_initial_positions(self):
        """Confere cada uma das 64 casas da posição inicial."""
        board = Board()
        for row in range(8):
            for col in range(8):
                with self.subTest(row=row, col=col):
                    piece = board.get_piece((row, col))
                    if (row + col) % 2 == 0 or row in (3, 4):
                        self.assertIsNone(piece)
                    else:
                        self.assertIsInstance(piece, Piece)
                        self.assertEqual(piece.color, "black" if row < 3 else "white")
                        self.assertFalse(piece.is_king)

    def test_empty_board(self):
        """setup=False cria 64 casas vazias e nenhuma peça."""
        board = Board(setup=False)
        self.assertTrue(all(cell is None for row in board.cells for cell in row))
        self.assertEqual(board.count_pieces("white"), 0)
        self.assertEqual(board.count_pieces("black"), 0)

    def test_invalid_setup(self):
        """Valores que não são booleanos não configuram o tabuleiro."""
        for value in (None, 0, 1, "False"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                Board(setup=value)

    def test_get_piece(self):
        """A consulta distingue uma casa ocupada de uma casa vazia."""
        board = Board()
        self.assertEqual(board.get_piece((5, 0)).color, "white")
        self.assertEqual(board.get_piece((0, 1)).color, "black")
        self.assertIsNone(board.get_piece((3, 0)))

    def test_invalid_coordinates(self):
        """Consulta e inserção rejeitam casas fora dos limites ou malformadas."""
        board = Board(setup=False)
        for square in ((-1, 0), (8, 0), (0, 8), (True, 1), (1,), [1, 2]):
            with self.subTest(square=square):
                with self.assertRaises(ValueError):
                    board.get_piece(square)
                with self.assertRaises(ValueError):
                    board.place_piece(square, Piece("white"))

    def test_place_piece(self):
        """Uma casa escura livre recebe a peça informada, sem mudar outras casas."""
        board = Board(setup=False)
        piece = Piece("white", True)
        board.place_piece((5, 0), piece)
        self.assertIs(board.get_piece((5, 0)), piece)
        self.assertIsNone(board.get_piece((3, 0)))
        self.assertEqual(board.count_pieces("white"), 1)

    def test_reject_light_square(self):
        """Uma casa clara não pode receber uma peça."""
        board = Board(setup=False)
        with self.assertRaises(ValueError):
            board.place_piece((0, 0), Piece("white"))
        self.assertIsNone(board.get_piece((0, 0)))

    def test_reject_occupied_square(self):
        """A inserção não substitui uma peça existente."""
        board = Board()
        original = board.get_piece((0, 1))
        with self.assertRaises(ValueError):
            board.place_piece((0, 1), Piece("white"))
        self.assertIs(board.get_piece((0, 1)), original)

    def test_reject_invalid_piece(self):
        """A casa só aceita objetos Piece, não textos ou None."""
        board = Board(setup=False)
        for value in (None, "white", 1):
            with self.subTest(value=value), self.assertRaises(ValueError):
                board.place_piece((5, 0), value)

    def test_reject_same_instance_twice(self):
        """Uma instância de peça não ocupa duas casas ao mesmo tempo."""
        board = Board(setup=False)
        piece = Piece("white")
        board.place_piece((5, 0), piece)
        with self.assertRaises(ValueError):
            board.place_piece((5, 2), piece)
        self.assertIsNone(board.get_piece((5, 2)))

    def test_invalid_color(self):
        """Contagens de cores desconhecidas são rejeitadas."""
        with self.assertRaises(ValueError):
            Board().count_pieces("red")

    def test_cells_read_only(self):
        """A visão pública não permite substituir diretamente uma casa."""
        board = Board()
        with self.assertRaises(TypeError):
            board.cells[0][1] = None
        self.assertIsNotNone(board.get_piece((0, 1)))

    def test_independent_pieces_and_boards(self):
        """Peças iniciais e tabuleiros distintos não compartilham instâncias."""
        first, second = Board(), Board()
        pieces = [piece for row in first.cells for piece in row if piece is not None]
        self.assertEqual(len({id(piece) for piece in pieces}), 24)
        first.get_piece((0, 1)).promote()
        self.assertFalse(first.get_piece((0, 3)).is_king)
        self.assertFalse(second.get_piece((0, 1)).is_king)

    def test_copy_preserves_state(self):
        """A cópia conserva posições, cores e damas, com objetos distintos."""
        original = Board()
        original.get_piece((5, 0)).promote()
        cloned = original.copy()
        self.assertIsNot(original, cloned)
        self.assertEqual(str(original), str(cloned))
        for row in range(8):
            for col in range(8):
                a, b = original.get_piece((row, col)), cloned.get_piece((row, col))
                if a is None:
                    self.assertIsNone(b)
                else:
                    self.assertIsNot(a, b)
                    self.assertEqual((a.color, a.is_king), (b.color, b.is_king))

    def test_copy_independent(self):
        """Alterar uma peça ou preencher uma casa na cópia não afeta a origem."""
        original = Board()
        cloned = original.copy()
        cloned.get_piece((5, 0)).promote()
        cloned.place_piece((3, 0), Piece("black"))
        self.assertFalse(original.get_piece((5, 0)).is_king)
        self.assertIsNone(original.get_piece((3, 0)))
        self.assertEqual(original.count_pieces("black"), 12)
        self.assertEqual(cloned.count_pieces("black"), 13)

    def test_text_representation(self):
        """O texto mostra coordenadas, casas vazias e os quatro tipos de peça."""
        board = Board(setup=False)
        board.place_piece((0, 1), Piece("black", True))
        board.place_piece((1, 0), Piece("black"))
        board.place_piece((5, 0), Piece("white", True))
        board.place_piece((7, 0), Piece("white"))
        lines = str(board).splitlines()
        self.assertEqual(len(lines), 9)
        self.assertEqual(lines[0], "  0 1 2 3 4 5 6 7")
        self.assertEqual(lines[1], "0 . P . . . . . .")
        self.assertEqual(lines[2], "1 p . . . . . . .")
        self.assertEqual(lines[6], "5 B . . . . . . .")
        self.assertEqual(lines[8], "7 b . . . . . . .")


if __name__ == "__main__":
    unittest.main()
