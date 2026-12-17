"""Testes de estados independentes e decisões de busca."""
import unittest
from aiquerque.board import Board
from aiquerque.game import Game
from aiquerque.move import Move
from aiquerque.piece import Piece
from aiquerque.minimax import Minimax, WIN_SCORE


def scenario(*pieces):
    board = Board(setup=False)
    for square, color, king in pieces:
        board.place_piece(square, Piece(color, king))
    return Game(board=board)


def cycle(game):
    for path in (((7, 0), (6, 1)), ((0, 7), (1, 6)), ((6, 1), (7, 0)), ((1, 6), (0, 7))):
        game.play_turn(Move(path))


class TestMinimax(unittest.TestCase):
    def test_depth_validation(self):
        for invalid in (0, -1, True, 1.5, "3"):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                Minimax(invalid)

    def test_invalid_game(self):
        with self.assertRaises(ValueError):
            Minimax().analyze(Board())

    def test_copy_preserves_turn_and_history(self):
        game = Game()
        game.play_turn(game.legal_moves()[0])
        clone = game.copy()
        self.assertEqual(clone.current_player.color, "black")
        self.assertEqual(clone.turn_count, 1)
        self.assertEqual(clone.quiet_turns, 1)
        self.assertEqual(clone._position_counts, game._position_counts)
        self.assertIsNot(clone._position_counts, game._position_counts)

    def test_successor_independent(self):
        game = Game()
        before = str(game.board)
        a, b = game.legal_moves()[:2]
        first, second = game.successor(a), game.successor(b)
        self.assertEqual(str(game.board), before)
        self.assertNotEqual(str(first.board), str(second.board))
        self.assertEqual(first.turn_count, 1)
        self.assertEqual(game.turn_count, 0)

    def test_successor_preserves_repetition(self):
        game = scenario(((7, 0), "white", True), ((0, 7), "black", True))
        cycle(game)
        clone = game.copy()
        cycle(clone)
        self.assertEqual(clone.result(), "draw")
        self.assertIsNone(game.result())

    def test_successor_invalid(self):
        game = Game()
        with self.assertRaises(ValueError):
            game.successor(Move(((2, 1), (3, 0))))
        self.assertEqual(game.turn_count, 0)

    def test_initial_depth_one(self):
        game = Game()
        result = Minimax(1).analyze(game)
        self.assertEqual(result.move, game.legal_moves()[0])
        self.assertEqual(result.score, 0)
        self.assertEqual(result.nodes, 8)

    def test_terminal_win(self):
        game = scenario(((5, 0), "white", False))
        result = Minimax(1).analyze(game)
        self.assertEqual(result.score, WIN_SCORE)
        self.assertIsNone(result.move)

    def test_terminal_loss(self):
        game = scenario(((0, 7), "black", True))
        self.assertEqual(Minimax(1).analyze(game).score, -WIN_SCORE)

    def test_terminal_draw(self):
        game = scenario(((7, 0), "white", True), ((0, 7), "black", True))
        cycle(game); cycle(game)
        self.assertEqual(Minimax(1).analyze(game).score, 0)
        self.assertIsNone(Minimax(1).choose_move(game))

    def test_capture_win_at_depth_limit(self):
        game = scenario(((5, 0), "white", False), ((4, 1), "black", False))
        result = Minimax(1).analyze(game)
        self.assertEqual(result.score, WIN_SCORE)
        self.assertEqual(result.move.captures, ((4, 1),))

    def test_multiple_capture_one_level(self):
        game = scenario(((5, 0), "white", False), ((4, 1), "black", False), ((2, 3), "black", False))
        result = Minimax(1).analyze(game)
        self.assertEqual(result.nodes, 2)
        self.assertEqual(len(result.move.captures), 2)
        self.assertEqual(result.score, WIN_SCORE)

    def test_prefers_capture_king(self):
        game = scenario(((5, 2), "white", False), ((4, 1), "black", False), ((4, 3), "black", True))
        self.assertEqual(Minimax(1).choose_move(game).captures, ((4, 3),))

    def test_avoids_opponent_capture(self):
        # A primeira diagonal permite que a preta capture a branca; a segunda não.
        game = scenario(((5, 2), "white", False), ((3, 0), "black", False), ((0, 7), "black", True))
        self.assertEqual(Minimax(1).choose_move(game).path[-1], (4, 1))
        self.assertEqual(Minimax(2).choose_move(game).path[-1], (4, 3))

    def test_black_perspective(self):
        game = Game()
        game.play_turn(game.legal_moves()[0])
        self.assertIn(Minimax(2).choose_move(game), game.legal_moves())

    def test_search_does_not_mutate(self):
        game = Game()
        before = (str(game.board), game.turn_count, game.quiet_turns, game._position_counts.copy())
        Minimax(3).analyze(game)
        self.assertEqual(before, (str(game.board), game.turn_count, game.quiet_turns, game._position_counts))
