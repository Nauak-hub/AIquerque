"""Testa seleção independente e integração real com Tk quando há display."""
import tkinter as tk
import time
import unittest
from unittest.mock import patch

from aiquerque.ai_player import AIPlayer
from aiquerque.board import Board
from aiquerque.game import Game
from aiquerque.gui import GameUI, MoveSelection, make_game, MODES
from aiquerque.move import Move
from aiquerque.piece import Piece
from main import main


def scenario(*pieces):
    board = Board(setup=False)
    for square, color, king in pieces:
        board.place_piece(square, Piece(color, king))
    return Game(board=board)


class TestSelection(unittest.TestCase):
    def test_initial_origins(self):
        self.assertEqual(MoveSelection(Game().legal_moves()).origins, {(5,0),(5,2),(5,4),(5,6)})

    def test_simple_move(self):
        s = MoveSelection(Game().legal_moves())
        self.assertIsNone(s.click((5,0)))
        self.assertEqual(s.destinations, {(4,1)})
        self.assertEqual(s.click((4,1)), Move(((5,0),(4,1))))

    def test_switch_origin(self):
        s = MoveSelection(Game().legal_moves()); s.click((5,0)); s.click((5,2))
        self.assertEqual(s.destinations, {(4,1),(4,3)})

    def test_invalid_click(self):
        s = MoveSelection(Game().legal_moves()); s.click((0,1))
        self.assertEqual(s.path, ())
        s.click((5,0)); s.click((4,3)); self.assertEqual(s.path, ((5,0),))

    def test_multi_capture(self):
        g = scenario(((5,0),'white',False),((4,1),'black',False),((2,3),'black',False))
        s = MoveSelection(g.legal_moves()); s.click((5,0)); self.assertIsNone(s.click((3,2)))
        self.assertEqual(s.destinations, {(1,4)})
        self.assertEqual(g.turn_count, 0)
        self.assertEqual(s.click((1,4)), g.legal_moves()[0])

    def test_cycle(self):
        path = ((3,2),(1,4),(3,6),(5,4),(3,2))
        move = Move(path, ((2,3),(2,5),(4,5),(4,3)))
        s = MoveSelection([move])
        for square in path[:-1]: self.assertIsNone(s.click(square))
        self.assertEqual(s.click(path[-1]), move)

    def test_modes(self):
        self.assertFalse(any(isinstance(p,AIPlayer) for p in make_game(MODES[0],'Normal').players))
        self.assertIsInstance(make_game(MODES[1],'Normal','black').players[0],AIPlayer)
        self.assertIsInstance(make_game(MODES[1],'Fácil').players[1],AIPlayer)
        self.assertTrue(all(isinstance(p,AIPlayer) for p in make_game(MODES[2],'Difícil').players))

    def test_invalid_config(self):
        with self.assertRaises(ValueError): make_game('invalid','Normal')

    def test_cli_gui(self):
        with patch('aiquerque.gui.run_gui') as gui:
            main(['--gui']); gui.assert_called_once()


class TestGameUI(unittest.TestCase):
    def setUp(self):
        try:
            self.root = tk.Tk()
        except tk.TclError as error:
            self.skipTest(f"Display indisponível: {error}")
        self.ui = None

    def tearDown(self):
        if self.ui is not None: self.ui.close()
        else: self.root.destroy()

    def start(self, game):
        self.ui = GameUI(self.root, game)
        self.root.update()

    def wait_turn(self, n):
        deadline = time.monotonic()+8
        while self.ui.game.turn_count < n and time.monotonic()<deadline:
            self.root.update(); time.sleep(.01)
        self.assertGreaterEqual(self.ui.game.turn_count,n)

    def test_click_turn(self):
        self.start(Game()); self.ui.select_square((5,0)); self.ui.select_square((4,1))
        self.assertEqual(self.ui.game.turn_count,1)
        self.assertEqual(self.ui.game.current_player.color,'black')

    def test_capture_result(self):
        self.start(scenario(((5,0),'white',False),((4,1),'black',False),((2,3),'black',False)))
        self.ui.select_square((5,0)); self.ui.select_square((3,2))
        self.assertEqual(self.ui.game.turn_count,0)
        self.ui.select_square((1,4)); self.assertEqual(self.ui.game.result(),'white')
        self.assertIn('Vitória',self.ui.status.get())

    def test_ai_response(self):
        self.start(Game(black=AIPlayer('black','normal')))
        self.ui.select_square((5,0)); self.ui.select_square((4,1)); self.wait_turn(2)
        self.assertEqual(self.ui.game.current_player.color,'white')
        self.assertIn('Nós:',self.ui.metrics.get())

    def test_restart_ignores_stale_search(self):
        self.start(Game()); old = self.ui._generation
        self.ui.mode.set(MODES[0]); self.ui.new_game()
        self.ui._queue.put((old, Move(((5,0),(4,1))),None,None))
        self.ui._poll(); self.assertEqual(self.ui.game.turn_count,0)

    def test_promotion(self):
        self.start(scenario(((1,2),'white',False),((5,6),'black',False)))
        self.ui.select_square((1,2)); self.ui.select_square((0,3))
        self.assertTrue(self.ui.game.board.get_piece((0,3)).is_king)

    def test_ai_ai_automatic(self):
        self.start(make_game(MODES[2],'Fácil')); self.wait_turn(2)
        self.assertGreaterEqual(self.ui.game.turn_count,2)

    def test_terminal_draw(self):
        g = scenario(((7,0),'white',True),((0,7),'black',True))
        for _ in range(2):
            for path in (((7,0),(6,1)),((0,7),(1,6)),((6,1),(7,0)),((1,6),(0,7))):
                g.play_turn(Move(path))
        self.start(g); self.assertEqual(self.ui.status.get(),'Empate!')
