"""Testes do contrato Player e das escolhas humanas no terminal."""

import unittest
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO

from aiquerque.board import Board
from aiquerque.move import Move
from aiquerque.piece import Piece
from aiquerque.player import Player, HumanPlayer


class TestPlayer(unittest.TestCase):
    """Verifica abstração, herança, cor e leitura das opções."""

    def test_abstract_player(self):
        """Player não pode ser criado sem implementar choose_move."""
        with self.assertRaises(TypeError):
            Player("white")

    def test_human_inherits_player(self):
        """HumanPlayer respeita o contrato da classe base."""
        self.assertIsInstance(HumanPlayer("white"), Player)

    def test_colors(self):
        """As duas cores são aceitas e preservadas."""
        for color in ("white", "black"):
            with self.subTest(color=color):
                self.assertEqual(HumanPlayer(color).color, color)

    def test_invalid_color(self):
        """O jogador não pode possuir uma cor desconhecida."""
        for color in ("red", None, 1):
            with self.subTest(color=color):
                with self.assertRaises(ValueError):
                    HumanPlayer(color)

    def test_color_read_only(self):
        """A propriedade pública não permite trocar a cor."""
        player = HumanPlayer("white")
        with self.assertRaises(AttributeError):
            player.color = "black"

    def test_choose_move(self):
        """A segunda opção numerada corresponde ao índice 1 da lista."""
        board = Board()
        expected = board.legal_moves("white")[1]
        # patch simula a entrada sem exigir teclado durante os testes.
        with patch("builtins.input", return_value="2"), redirect_stdout(StringIO()):
            chosen = HumanPlayer("white").choose_move(board)
        self.assertEqual(chosen, expected)

    def test_retry_invalid_input(self):
        """Texto, zero e índice acima do limite são rejeitados antes da escolha."""
        board = Board()
        output = StringIO()
        with patch("builtins.input", side_effect=["abc", "0", "-1", "8", "1"]) as read:
            with redirect_stdout(output):
                chosen = HumanPlayer("white").choose_move(board)
        self.assertEqual(chosen, board.legal_moves("white")[0])
        self.assertEqual(read.call_count, 5)
        self.assertEqual(output.getvalue().count("Opcao invalida."), 4)

    def test_no_moves(self):
        """Sem alternativas, retorna None sem solicitar entrada."""
        with patch("builtins.input") as read:
            self.assertIsNone(HumanPlayer("white").choose_move(Board(setup=False)))
            read.assert_not_called()

    def test_mandatory_capture_choice(self):
        """O humano recebe uma sequência completa, respeitando a captura obrigatória."""
        board = Board(setup=False)
        board.place_piece((5, 0), Piece("white"))
        board.place_piece((5, 6), Piece("white"))
        board.place_piece((4, 1), Piece("black"))
        board.place_piece((2, 3), Piece("black"))
        expected = Move(((5, 0), (3, 2), (1, 4)), ((4, 1), (2, 3)))
        output = StringIO()
        with patch("builtins.input", return_value="1"), redirect_stdout(output):
            chosen = HumanPlayer("white").choose_move(board)
        self.assertEqual(chosen, expected)
        self.assertEqual(len(output.getvalue().splitlines()), 1)

    def test_choice_does_not_change_board(self):
        """Escolher não executa a jogada; o tabuleiro permanece igual."""
        board = Board()
        before = str(board)
        with patch("builtins.input", return_value="1"), redirect_stdout(StringIO()):
            HumanPlayer("black").choose_move(board)
        self.assertEqual(str(board), before)


if __name__ == "__main__":
    unittest.main()
