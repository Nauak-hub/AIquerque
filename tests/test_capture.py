"""Testes de capturas, sequências completas e prioridade das jogadas."""

import unittest

from aiquerque.board import Board
from aiquerque.move import Move
from aiquerque.piece import Piece


def make_board(*pieces) -> Board:
    """Monta um cenário vazio a partir de pares (coordenada, cor)."""
    board = Board(setup=False)
    for square, color in pieces:
        board.place_piece(square, Piece(color))
    return board


class TestCapture(unittest.TestCase):
    """Cada teste constrói seu próprio cenário, sem depender dos outros."""

    def test_white_capture(self):
        """Brancas saltam para linhas menores e registram a casa adversária."""
        board = make_board(((5, 0), "white"), ((4, 1), "black"))
        self.assertEqual(board.capture_moves("white"), [
            Move(((5, 0), (3, 2)), ((4, 1),))
        ])

    def test_black_capture(self):
        """Pretas saltam para linhas maiores."""
        board = make_board(((2, 3), "black"), ((3, 2), "white"))
        self.assertEqual(board.capture_moves("black"), [
            Move(((2, 3), (4, 1)), ((3, 2),))
        ])

    def test_capture_both_diagonals(self):
        """Uma peça pode escolher entre capturas à esquerda e à direita."""
        board = make_board(((5, 2), "white"), ((4, 1), "black"), ((4, 3), "black"))
        self.assertEqual(set(board.capture_moves("white")), {
            Move(((5, 2), (3, 0)), ((4, 1),)),
            Move(((5, 2), (3, 4)), ((4, 3),)),
        })

    def test_no_enemy(self):
        """Uma casa intermediária vazia não permite saltar."""
        board = make_board(((5, 0), "white"))
        self.assertEqual(board.capture_moves("white"), [])

    def test_friendly_piece(self):
        """Não é permitido capturar uma peça da própria cor."""
        board = make_board(((5, 0), "white"), ((4, 1), "white"))
        self.assertEqual(board.capture_moves("white"), [])

    def test_occupied_landing(self):
        """A chegada precisa estar vazia, independentemente da cor ocupante."""
        for color in ("white", "black"):
            with self.subTest(color=color):
                board = make_board(((5, 0), "white"), ((4, 1), "black"), ((3, 2), color))
                self.assertFalse(any(m.path[0] == (5, 0) for m in board.capture_moves("white")))

    def test_capture_edges(self):
        """Saltos fora dos limites não acessam índices negativos ou inexistentes."""
        for origin, enemy in (((5, 6), (4, 7)), ((2, 1), (1, 0)), ((1, 2), (0, 3))):
            with self.subTest(origin=origin):
                board = make_board((origin, "white"), (enemy, "black"))
                self.assertEqual(board.capture_moves("white"), [])

    def test_no_backward_capture(self):
        """Peças comuns não capturam para trás nesta variante."""
        for color, origin, enemy in (("white", (3, 2), (4, 3)), ("black", (4, 3), (3, 2))):
            with self.subTest(color=color):
                other = "black" if color == "white" else "white"
                board = make_board((origin, color), (enemy, other))
                self.assertEqual(board.capture_moves(color), [])

    def test_apply_single_capture(self):
        """Uma captura retira o adversário e transfere a mesma instância."""
        board = make_board(((5, 0), "white"), ((4, 1), "black"))
        piece = board.get_piece((5, 0))
        board.apply_move(Move(((5, 0), (3, 2)), ((4, 1),)))
        self.assertIsNone(board.get_piece((5, 0)))
        self.assertIsNone(board.get_piece((4, 1)))
        self.assertIs(board.get_piece((3, 2)), piece)
        self.assertEqual(board.count_pieces("white"), 1)
        self.assertEqual(board.count_pieces("black"), 0)

    def test_apply_black_capture(self):
        """A aplicação de uma captura funciona também para as pretas."""
        board = make_board(((2, 3), "black"), ((3, 2), "white"))
        board.apply_move(Move(((2, 3), (4, 1)), ((3, 2),)))
        self.assertEqual(board.get_piece((4, 1)).color, "black")
        self.assertIsNone(board.get_piece((3, 2)))
        self.assertEqual(board.count_pieces("white"), 0)

    def test_multiple_captures(self):
        """Dois saltos são gerados e aplicados como um turno único."""
        board = make_board(((5, 0), "white"), ((4, 1), "black"), ((2, 3), "black"))
        move = Move(((5, 0), (3, 2), (1, 4)), ((4, 1), (2, 3)))
        self.assertEqual(board.legal_moves("white"), [move])
        piece = board.get_piece((5, 0))
        board.apply_move(move)
        for square in ((5, 0), (4, 1), (3, 2), (2, 3)):
            self.assertIsNone(board.get_piece(square))
        self.assertIs(board.get_piece((1, 4)), piece)
        self.assertEqual(board.count_pieces("black"), 0)

    def test_three_captures(self):
        """A recursão não limita a sequência a apenas dois saltos."""
        board = make_board(((7, 0), "white"), ((6, 1), "black"),
                           ((4, 3), "black"), ((2, 5), "black"))
        move = Move(((7, 0), (5, 2), (3, 4), (1, 6)), ((6, 1), (4, 3), (2, 5)))
        self.assertEqual(board.capture_moves("white"), [move])
        board.apply_move(move)
        self.assertEqual(board.count_pieces("black"), 0)
        self.assertEqual(board.get_piece((1, 6)).color, "white")

    def test_branching_sequences(self):
        """Após um salto, as duas continuações são exploradas separadamente."""
        board = make_board(((5, 2), "white"), ((4, 3), "black"),
                           ((2, 3), "black"), ((2, 5), "black"))
        self.assertEqual(set(board.capture_moves("white")), {
            Move(((5, 2), (3, 4), (1, 2)), ((4, 3), (2, 3))),
            Move(((5, 2), (3, 4), (1, 6)), ((4, 3), (2, 5))),
        })

    def test_no_maximum_capture_rule(self):
        """Sequências completas de tamanhos diferentes são igualmente legais."""
        board = make_board(((5, 2), "white"), ((4, 1), "black"),
                           ((4, 3), "black"), ((2, 5), "black"))
        shorter = Move(((5, 2), (3, 0)), ((4, 1),))
        longer = Move(((5, 2), (3, 4), (1, 6)), ((4, 3), (2, 5)))
        self.assertEqual(set(board.legal_moves("white")), {shorter, longer})
        board.apply_move(shorter)
        self.assertEqual(board.count_pieces("black"), 2)

    def test_mandatory_capture(self):
        """Captura de uma peça impede um passo comum de outra peça da cor."""
        board = make_board(((5, 0), "white"), ((4, 1), "black"), ((5, 6), "white"))
        normal = Move(((5, 6), (4, 5)))
        self.assertIn(normal, board.simple_moves("white"))
        self.assertEqual(board.legal_moves("white"), [Move(((5, 0), (3, 2)), ((4, 1),))])
        before = str(board)
        with self.assertRaises(ValueError):
            board.apply_move(normal)
        self.assertEqual(str(board), before)

    def test_reject_incomplete_sequence(self):
        """É inválido parar no primeiro salto quando a mesma peça pode continuar."""
        board = make_board(((5, 0), "white"), ((4, 1), "black"), ((2, 3), "black"))
        before = board.cells
        with self.assertRaises(ValueError):
            board.apply_move(Move(((5, 0), (3, 2)), ((4, 1),)))
        self.assertEqual(board.cells, before)

    def test_same_piece_continuation(self):
        """A existência de outra peça que captura não prolonga o turno atual."""
        board = make_board(((5, 0), "white"), ((4, 1), "black"),
                           ((5, 6), "white"), ((4, 5), "black"))
        self.assertEqual(set(board.legal_moves("white")), {
            Move(((5, 0), (3, 2)), ((4, 1),)),
            Move(((5, 6), (3, 4)), ((4, 5),)),
        })

    def test_wrong_capture_data(self):
        """Casas capturadas incorretas ou em ordem errada não alteram o estado."""
        board = make_board(((5, 0), "white"), ((4, 1), "black"), ((2, 3), "black"))
        before = str(board)
        path = ((5, 0), (3, 2), (1, 4))
        for captures in (((2, 3), (4, 1)), ((4, 1), (2, 5)), ((4, 1), (4, 1))):
            with self.subTest(captures=captures), self.assertRaises(ValueError):
                board.apply_move(Move(path, captures))
            self.assertEqual(str(board), before)

    def test_last_row_ends_capture(self):
        """Chegar à última linha encerra a sequência e promove a peça."""
        board = make_board(((2, 1), "white"), ((1, 2), "black"), ((1, 4), "black"))
        move = Move(((2, 1), (0, 3)), ((1, 2),))
        self.assertEqual(board.legal_moves("white"), [move])
        board.apply_move(move)
        self.assertTrue(board.get_piece((0, 3)).is_king)
        self.assertIsNotNone(board.get_piece((1, 4)))

    def test_legal_moves_without_capture(self):
        """Sem capturas, a geração legal reutiliza os movimentos comuns."""
        board = Board()
        for color in ("white", "black"):
            with self.subTest(color=color):
                self.assertEqual(board.capture_moves(color), [])
                self.assertEqual(board.legal_moves(color), board.simple_moves(color))
                self.assertEqual(len(board.legal_moves(color)), 7)

    def test_generation_preserves_board(self):
        """Explorar caminhos alternativos não altera peças nem a matriz real."""
        board = make_board(((5, 2), "white"), ((4, 3), "black"),
                           ((2, 3), "black"), ((2, 5), "black"))
        before, text = board.cells, str(board)
        self.assertEqual(len(board.capture_moves("white")), 2)
        self.assertEqual(board.cells, before)
        self.assertEqual(str(board), text)

    def test_copy_capture_independent(self):
        """Executar uma captura em uma cópia não modifica o tabuleiro original."""
        board = make_board(((5, 0), "white"), ((4, 1), "black"))
        clone = board.copy()
        clone.apply_move(clone.legal_moves("white")[0])
        self.assertEqual(clone.count_pieces("black"), 0)
        self.assertEqual(board.count_pieces("black"), 1)
        self.assertIsNotNone(board.get_piece((5, 0)))
        self.assertIsNone(board.get_piece((3, 2)))

    def test_invalid_color(self):
        """Ambas as consultas rejeitam cores desconhecidas."""
        for method in (Board().capture_moves, Board().legal_moves):
            with self.assertRaises(ValueError):
                method("red")

    def test_king_capture_scope(self):
        """Damas podem capturar e também podem ser capturadas."""
        board = Board(setup=False)
        board.place_piece((5, 0), Piece("white", True))
        board.place_piece((4, 1), Piece("black"))
        self.assertEqual(board.capture_moves("white"), [
            Move(((5, 0), (3, 2)), ((4, 1),))
        ])
        board = Board(setup=False)
        board.place_piece((5, 0), Piece("white"))
        board.place_piece((4, 1), Piece("black", True))
        board.apply_move(board.legal_moves("white")[0])
        self.assertEqual(board.count_pieces("black"), 0)


if __name__ == "__main__":
    unittest.main()
