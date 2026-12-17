"""Equivalência da poda, integração do agente e modos reais."""
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch
from aiquerque.ai_player import AIPlayer
from aiquerque.board import Board
from aiquerque.game import Game
from aiquerque.minimax import Minimax
from aiquerque.move import Move
from aiquerque.player import Player
from aiquerque.terminal import run_match
from benchmark import compare
from main import main
from tests.test_minimax import scenario, cycle


class TestAI(unittest.TestCase):
    def test_invalid_pruning(self):
        with self.assertRaises(ValueError):
            Minimax(2, alpha_beta=1)

    def test_equivalence_initial(self):
        for depth in (1, 2, 3):
            with self.subTest(depth=depth):
                compare(Game(), depth)

    def test_pruning_reduces_nodes(self):
        (plain, _), (pruned, _) = compare(Game(), 3)
        self.assertLess(pruned.nodes, plain.nodes)
        self.assertGreater(pruned.cutoffs, 0)

    def test_equivalence_tactical(self):
        game = scenario(((5, 2), "white", False), ((3, 0), "black", False), ((0, 7), "black", True))
        compare(game, 3)

    def test_equivalence_black(self):
        game = Game(); game.play_turn(game.legal_moves()[0]); compare(game, 3)

    def test_equivalence_history(self):
        game = scenario(((7, 0), "white", True), ((0, 7), "black", True))
        cycle(game); compare(game, 3)

    def test_player_contract(self):
        self.assertIsInstance(AIPlayer("white"), Player)

    def test_invalid_difficulty(self):
        with self.assertRaises(ValueError):
            AIPlayer("white", "impossible")

    def test_easy_seed(self):
        game = Game()
        a, b = AIPlayer("white", "easy", 4), AIPlayer("white", "easy", 4)
        self.assertEqual(a.choose_turn(game), b.choose_turn(game))
        self.assertIn(a.choose_turn(game), game.legal_moves())
        self.assertIsNone(a.last_search)

    def test_normal_and_hard(self):
        game = scenario(((5, 0), "white", False), ((4, 1), "black", False))
        for difficulty in ("normal", "hard"):
            ai = AIPlayer("white", difficulty)
            self.assertEqual(ai.choose_turn(game), game.legal_moves()[0])
            self.assertEqual(ai.last_search.score, 1000)
            self.assertEqual(ai._engine.depth, 3 if difficulty == "normal" else 5)

    def test_wrong_turn(self):
        with self.assertRaises(ValueError):
            AIPlayer("black").choose_turn(Game())

    def test_board_only_black(self):
        board = Board()
        self.assertIn(AIPlayer("black", "easy").choose_move(board), board.legal_moves("black"))

    def test_terminal_agent(self):
        game = scenario(((5, 0), "white", False))
        self.assertIsNone(AIPlayer("white").choose_turn(game))

    def test_agent_preserves_history(self):
        game = scenario(((7, 0), "white", True), ((0, 7), "black", True)); cycle(game)
        before = game._position_counts.copy()
        AIPlayer("white").choose_turn(game)
        self.assertEqual(game._position_counts, before)
        self.assertEqual(game.turn_count, 4)

    def test_human_vs_ai(self):
        game = Game(black=AIPlayer("black", "easy", 1))
        with patch("builtins.input", side_effect=["1", "q"]) as read, redirect_stdout(StringIO()) as out:
            self.assertIsNone(run_match(game))
        self.assertEqual(game.turn_count, 2)
        self.assertEqual(read.call_count, 2)
        self.assertIn("IA escolheu", out.getvalue())

    def test_ai_vs_ai_full(self):
        game = Game(white=AIPlayer("white", "easy", 0), black=AIPlayer("black", "easy", 1))
        with patch("builtins.input", side_effect=AssertionError("IA nao deve pedir teclado")), redirect_stdout(StringIO()):
            result = run_match(game)
        self.assertIn(result, ("white", "black", "draw"))
        self.assertEqual(result, game.result())
        self.assertGreater(game.turn_count, 0)

    def test_cli_modes(self):
        with patch("main.run_match") as run, redirect_stdout(StringIO()):
            main(["--mode", "ai", "--ai-color", "white", "--difficulty", "hard"])
            self.assertIsInstance(run.call_args.args[0].players[0], AIPlayer)
            self.assertEqual(run.call_args.args[0].players[0].difficulty, "hard")
            main(["--mode", "ai-ai", "--difficulty", "easy"])
            self.assertTrue(all(isinstance(p, AIPlayer) for p in run.call_args.args[0].players))

    def test_start_color_validation(self):
        with self.assertRaises(ValueError):
            Game(starting_color="red")
