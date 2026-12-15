"""Testes de movimentos comuns, sem capturas ou promoção automática."""

import unittest

from aiquerque.board import Board
from aiquerque.move import Move
from aiquerque.piece import Piece


class TestMovement(unittest.TestCase):
    """Valida a geração e a aplicação de deslocamentos de peças comuns."""

    def test_initial_moves(self):
        """Cada jogador começa com exatamente sete deslocamentos comuns."""
        board = Board()
        # Conferimos as alternativas exatas, não apenas sua quantidade.
        for color, row, target in (("white", 5, 4), ("black", 2, 3)):
            with self.subTest(color=color):
                expected = {
                    Move(((row, col), (target, dest)))
                    for col in range(8) if (row + col) % 2 == 1
                    for dest in (col - 1, col + 1) if 0 <= dest < 8
                }
                moves = board.simple_moves(color)
                self.assertEqual(len(moves), 7)
                self.assertEqual(set(moves), expected)

    def test_white_direction(self):
        """Brancas avançam para linhas menores, em duas diagonais."""
        board = Board(setup=False)
        board.place_piece((5, 2), Piece("white"))
        self.assertEqual(board.simple_moves("white"), [
            Move(((5, 2), (4, 1))), Move(((5, 2), (4, 3)))
        ])

    def test_black_direction(self):
        """Pretas avançam para linhas maiores, em duas diagonais."""
        board = Board(setup=False)
        board.place_piece((2, 3), Piece("black"))
        self.assertEqual(board.simple_moves("black"), [
            Move(((2, 3), (3, 2))), Move(((2, 3), (3, 4)))
        ])

    def test_board_edges(self):
        """Não há retorno pela borda nem acesso a índices fora da matriz."""
        for color, origin, expected in (
            ("white", (5, 0), (4, 1)), ("black", (2, 7), (3, 6))
        ):
            with self.subTest(color=color):
                board = Board(setup=False)
                board.place_piece(origin, Piece(color))
                self.assertEqual(board.simple_moves(color), [Move((origin, expected))])

    def test_last_row(self):
        """Peças comuns na última linha não geram passos fora do tabuleiro."""
        board = Board(setup=False)
        board.place_piece((0, 1), Piece("white"))
        board.place_piece((7, 0), Piece("black"))
        for color in ("white", "black"):
            self.assertEqual(board.simple_moves(color), [])

    def test_occupied_destinations(self):
        """Casas ocupadas por qualquer cor bloqueiam o movimento comum."""
        board = Board(setup=False)
        board.place_piece((5, 2), Piece("white"))
        board.place_piece((4, 1), Piece("white"))
        board.place_piece((4, 3), Piece("black"))
        # A peça em (5, 2) não pode ir para nenhuma das duas casas.
        self.assertFalse(any(m.path[0] == (5, 2) for m in board.simple_moves("white")))

    def test_empty_board(self):
        """Sem peças, a lista de movimentos é vazia para ambas as cores."""
        board = Board(setup=False)
        self.assertEqual(board.simple_moves("white"), [])
        self.assertEqual(board.simple_moves("black"), [])

    def test_invalid_color(self):
        """Uma cor desconhecida é rejeitada."""
        with self.assertRaises(ValueError):
            Board().simple_moves("red")

    def test_generation_preserves_board(self):
        """Consultar movimentos não altera nenhuma peça ou casa."""
        board = Board()
        before = board.cells
        text = str(board)
        board.simple_moves("white")
        board.simple_moves("black")
        self.assertEqual(board.cells, before)
        self.assertEqual(str(board), text)

    def test_apply_valid_move(self):
        """A aplicação transfere a mesma peça e conserva as contagens."""
        board = Board()
        piece = board.get_piece((5, 0))
        board.apply_move(Move(((5, 0), (4, 1))))
        self.assertIsNone(board.get_piece((5, 0)))
        self.assertIs(board.get_piece((4, 1)), piece)
        self.assertEqual(board.count_pieces("white"), 12)
        self.assertEqual(board.count_pieces("black"), 12)

    def test_apply_black_move(self):
        """A aplicação funciona também para uma peça preta."""
        board = Board()
        piece = board.get_piece((2, 1))
        board.apply_move(Move(((2, 1), (3, 0))))
        self.assertIsNone(board.get_piece((2, 1)))
        self.assertIs(board.get_piece((3, 0)), piece)

    def test_reject_invalid_geometry(self):
        """Horizontal, vertical, retorno e salto sem captura são recusados."""
        board = Board(setup=False)
        board.place_piece((5, 2), Piece("white"))
        before = str(board)
        for destination in ((5, 4), (4, 2), (6, 3), (3, 4), (5, 2)):
            with self.subTest(destination=destination), self.assertRaises(ValueError):
                board.apply_move(Move(((5, 2), destination)))
            self.assertEqual(str(board), before)

    def test_reject_occupied_destination(self):
        """Uma tentativa inválida não substitui a peça que ocupa o destino."""
        for color in ("white", "black"):
            with self.subTest(color=color):
                board = Board(setup=False)
                board.place_piece((5, 2), Piece("white"))
                occupant = Piece(color)
                board.place_piece((4, 3), occupant)
                with self.assertRaises(ValueError):
                    board.apply_move(Move(((5, 2), (4, 3))))
                self.assertIs(board.get_piece((4, 3)), occupant)
                self.assertIsNotNone(board.get_piece((5, 2)))

    def test_reject_empty_origin(self):
        """Não é possível mover uma casa vazia."""
        board = Board(setup=False)
        with self.assertRaises(ValueError):
            board.apply_move(Move(((5, 0), (4, 1))))
        self.assertEqual(board.count_pieces("white"), 0)

    def test_reject_wrong_type(self):
        """A aplicação exige uma instância da classe Move."""
        with self.assertRaises(ValueError):
            Board().apply_move(((5, 0), (4, 1)))

    def test_reject_capture(self):
        """Capturas ainda não são executadas; o cenário permanece intacto."""
        board = Board(setup=False)
        board.place_piece((5, 0), Piece("white"))
        board.place_piece((4, 1), Piece("black"))
        before = str(board)
        with self.assertRaises(ValueError):
            board.apply_move(Move(((5, 0), (3, 2)), ((4, 1),)))
        self.assertEqual(str(board), before)

    def test_king_movement_scope(self):
        """Damas são representadas, mas não se movem nesta etapa isolada."""
        board = Board(setup=False)
        board.place_piece((4, 3), Piece("white", True))
        self.assertEqual(board.simple_moves("white"), [])
        with self.assertRaises(ValueError):
            board.apply_move(Move(((4, 3), (3, 2))))

    def test_copy_move_independent(self):
        """Mover uma peça na cópia conserva o estado do original."""
        board = Board()
        clone = board.copy()
        clone.apply_move(Move(((5, 0), (4, 1))))
        self.assertIsNotNone(board.get_piece((5, 0)))
        self.assertIsNone(board.get_piece((4, 1)))
        self.assertIsNotNone(clone.get_piece((4, 1)))


if __name__ == "__main__":
    unittest.main()
