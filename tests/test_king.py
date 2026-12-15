"""Testa promoção automática e as regras das damas de ambas as cores."""

import unittest

from aiquerque.board import Board
from aiquerque.move import Move
from aiquerque.piece import Piece


def make_board(*pieces) -> Board:
    """Monta um cenário com triplas (casa, cor, is_king)."""
    board = Board(setup=False)
    for square, color, is_king in pieces:
        board.place_piece(square, Piece(color, is_king))
    return board


class TestKing(unittest.TestCase):
    """Valida a promoção, as quatro diagonais e a continuidade das capturas."""

    def test_white_promotion(self):
        """A branca vira dama na linha zero, preservando a instância."""
        board = make_board(((1, 2), "white", False))
        piece = board.get_piece((1, 2))
        board.apply_move(Move(((1, 2), (0, 3))))
        self.assertIs(board.get_piece((0, 3)), piece)
        self.assertTrue(piece.is_king)
        self.assertEqual(piece.color, "white")

    def test_black_promotion(self):
        """A preta vira dama na linha sete."""
        board = make_board(((6, 1), "black", False))
        board.apply_move(Move(((6, 1), (7, 2))))
        self.assertTrue(board.get_piece((7, 2)).is_king)

    def test_no_early_promotion(self):
        """Avançar sem chegar à última linha conserva a peça comum."""
        for origin, dest, color in (((3, 2), (2, 1), "white"), ((4, 3), (5, 2), "black")):
            with self.subTest(color=color):
                board = make_board((origin, color, False))
                board.apply_move(Move((origin, dest)))
                self.assertFalse(board.get_piece(dest).is_king)

    def test_white_capture_promotion(self):
        """Uma captura branca também pode promover a peça."""
        board = make_board(((2, 1), "white", False), ((1, 2), "black", False))
        board.apply_move(Move(((2, 1), (0, 3)), ((1, 2),)))
        self.assertTrue(board.get_piece((0, 3)).is_king)
        self.assertEqual(board.count_pieces("black"), 0)

    def test_black_capture_promotion(self):
        """Uma captura preta também pode promover a peça."""
        board = make_board(((5, 0), "black", False), ((6, 1), "white", False))
        board.apply_move(Move(((5, 0), (7, 2)), ((6, 1),)))
        self.assertTrue(board.get_piece((7, 2)).is_king)
        self.assertIsNone(board.get_piece((6, 1)))

    def test_promotion_ends_sequence(self):
        """A peça não continua como dama no turno em que foi promovida."""
        for origin, mid, end, enemy, color, other in (
            ((2, 1), (1, 2), (0, 3), (1, 4), "white", "black"),
            ((5, 0), (6, 1), (7, 2), (6, 3), "black", "white"),
        ):
            with self.subTest(color=color):
                board = make_board((origin, color, False), (mid, other, False), (enemy, other, False))
                move = Move((origin, end), (mid,))
                self.assertEqual(board.legal_moves(color), [move])
                board.apply_move(move)
                self.assertTrue(board.get_piece(end).is_king)
                self.assertIsNotNone(board.get_piece(enemy))
                # Uma nova consulta já considera a peça promovida.
                self.assertEqual(len(board.capture_moves(color)), 1)

    def test_multiple_capture_promotion(self):
        """A promoção ocorre após todos os saltos de uma peça comum."""
        board = make_board(((4, 1), "white", False), ((3, 2), "black", False), ((1, 4), "black", False))
        move = Move(((4, 1), (2, 3), (0, 5)), ((3, 2), (1, 4)))
        self.assertEqual(board.legal_moves("white"), [move])
        board.apply_move(move)
        self.assertTrue(board.get_piece((0, 5)).is_king)

    def test_king_four_directions(self):
        """Damas de ambas as cores podem usar as quatro diagonais."""
        for color in ("white", "black"):
            with self.subTest(color=color):
                board = make_board(((3, 2), color, True))
                self.assertEqual(set(board.simple_moves(color)), {
                    Move(((3, 2), end)) for end in ((2, 1), (2, 3), (4, 1), (4, 3))
                })

    def test_king_backward_move(self):
        """Uma dama branca recua e mantém seu estado de promoção."""
        board = make_board(((0, 3), "white", True))
        board.apply_move(Move(((0, 3), (1, 2))))
        self.assertTrue(board.get_piece((1, 2)).is_king)
        self.assertIsNone(board.get_piece((0, 3)))

    def test_king_edges(self):
        """No canto, a dama não atravessa as bordas da matriz."""
        board = make_board(((0, 7), "black", True))
        self.assertEqual(board.simple_moves("black"), [Move(((0, 7), (1, 6)))])
        self.assertEqual(board.capture_moves("black"), [])

    def test_king_occupied_destination(self):
        """Uma casa ocupada não é destino de movimento comum."""
        board = make_board(((3, 2), "white", True), ((2, 1), "white", False))
        self.assertNotIn(Move(((3, 2), (2, 1))), board.simple_moves("white"))

    def test_king_no_long_slide(self):
        """A variante não permite deslizar várias casas vazias."""
        board = make_board(((3, 2), "white", True))
        before = str(board)
        with self.assertRaises(ValueError):
            board.apply_move(Move(((3, 2), (5, 4))))
        self.assertEqual(str(board), before)

    def test_king_backward_capture(self):
        """Damas das duas cores podem capturar para trás."""
        for origin, mid, end, color, other in (
            ((3, 2), (4, 3), (5, 4), "white", "black"),
            ((4, 3), (3, 2), (2, 1), "black", "white"),
        ):
            with self.subTest(color=color):
                board = make_board((origin, color, True), (mid, other, False))
                move = Move((origin, end), (mid,))
                self.assertEqual(board.legal_moves(color), [move])
                board.apply_move(move)
                self.assertIsNone(board.get_piece(mid))
                self.assertTrue(board.get_piece(end).is_king)

    def test_king_capture_four_directions(self):
        """Uma dama pode iniciar um salto em qualquer diagonal."""
        board = make_board(((3, 4), "white", True), *((p, "black", False) for p in ((2, 3), (2, 5), (4, 3), (4, 5))))
        # Neste cenário cada salto termina sem outra captura disponível.
        self.assertEqual({m.path[1] for m in board.capture_moves("white")}, {(1, 2), (1, 6), (5, 2), (5, 6)})

    def test_king_changes_direction(self):
        """Uma sequência pode alternar o sentido vertical entre saltos."""
        board = make_board(((3, 2), "white", True), ((2, 3), "black", False), ((2, 5), "black", True))
        move = Move(((3, 2), (1, 4), (3, 6)), ((2, 3), (2, 5)))
        self.assertEqual(board.legal_moves("white"), [move])
        board.apply_move(move)
        self.assertEqual(board.count_pieces("black"), 0)
        self.assertTrue(board.get_piece((3, 6)).is_king)

    def test_king_capture_cycle(self):
        """Uma dama pode voltar à origem sem recapturar adversários removidos."""
        board = make_board(((3, 2), "white", True), *((p, "black", False) for p in ((2, 3), (2, 5), (4, 5), (4, 3))))
        moves = board.legal_moves("white")
        self.assertEqual(len(moves), 2)
        for move in moves:
            self.assertEqual(move.path[-1], (3, 2))
            self.assertEqual(len(set(move.captures)), 4)
        piece = board.get_piece((3, 2))
        board.apply_move(moves[0])
        self.assertIs(board.get_piece((3, 2)), piece)
        self.assertEqual(board.count_pieces("black"), 0)

    def test_king_capture_mandatory(self):
        """Uma captura de dama impede movimento comum de outra peça."""
        board = make_board(((3, 2), "white", True), ((4, 3), "black", False), ((7, 0), "white", False))
        normal = Move(((7, 0), (6, 1)))
        self.assertIn(normal, board.simple_moves("white"))
        self.assertNotIn(normal, board.legal_moves("white"))
        with self.assertRaises(ValueError):
            board.apply_move(normal)

    def test_reject_incomplete_king_capture(self):
        """Uma dama deve concluir todos os saltos disponíveis da sequência."""
        board = make_board(((3, 2), "white", True), ((2, 3), "black", False), ((2, 5), "black", False))
        before = str(board)
        with self.assertRaises(ValueError):
            board.apply_move(Move(((3, 2), (1, 4)), ((2, 3),)))
        self.assertEqual(str(board), before)

    def test_generation_does_not_promote(self):
        """Consultar uma jogada de promoção não altera a peça real."""
        board = make_board(((1, 2), "white", False))
        self.assertIn(Move(((1, 2), (0, 3))), board.legal_moves("white"))
        self.assertFalse(board.get_piece((1, 2)).is_king)

    def test_promotion_on_copy(self):
        """Promover numa simulação não promove a peça do tabuleiro original."""
        board = make_board(((1, 2), "white", False))
        clone = board.copy()
        clone.apply_move(Move(((1, 2), (0, 3))))
        self.assertTrue(clone.get_piece((0, 3)).is_king)
        self.assertFalse(board.get_piece((1, 2)).is_king)
        self.assertIsNone(board.get_piece((0, 3)))

    def test_king_crosses_last_row(self):
        """Uma dama já promovida pode continuar capturando após chegar à borda."""
        board = make_board(((2, 1), "white", True), ((1, 2), "black", False), ((1, 4), "black", False))
        move = Move(((2, 1), (0, 3), (2, 5)), ((1, 2), (1, 4)))
        self.assertEqual(board.legal_moves("white"), [move])
        board.apply_move(move)
        self.assertTrue(board.get_piece((2, 5)).is_king)


if __name__ == "__main__":
    unittest.main()
