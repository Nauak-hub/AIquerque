"""Testes de integração entre Game, Player, Board e Move."""

import unittest

from aiquerque.board import Board
from aiquerque.move import Move
from aiquerque.piece import Piece
from aiquerque.player import Player, HumanPlayer
from aiquerque.game import Game


class FirstMovePlayer(Player):
    """Subclasse de teste que escolhe a primeira opção, sem IA ou teclado."""

    def choose_move(self, board: Board) -> Move | None:
        moves = board.legal_moves(self.color)
        return moves[0] if moves else None


class TestGame(unittest.TestCase):
    """Valida configuração, alternância e preservação de estados inválidos."""

    def test_initial_state(self):
        """Brancas começam, com 24 peças e nenhum turno completo."""
        game = Game()
        self.assertEqual(game.current_player.color, "white")
        self.assertIsInstance(game.current_player, HumanPlayer)
        self.assertEqual(game.turn_count, 0)
        self.assertEqual(game.board.count_pieces("white"), 12)
        self.assertEqual(game.board.count_pieces("black"), 12)

    def test_independent_games(self):
        """Partidas padrão não compartilham tabuleiros nem jogadores."""
        first, second = Game(), Game()
        self.assertIsNot(first.board, second.board)
        self.assertIsNot(first.current_player, second.current_player)
        first.play_turn(first.legal_moves()[0])
        self.assertEqual(second.turn_count, 0)
        self.assertEqual(second.current_player.color, "white")
        self.assertIsNotNone(second.board.get_piece((5, 0)))

    def test_custom_board(self):
        """Um cenário fornecido é utilizado como tabuleiro da partida."""
        board = Board(setup=False)
        self.assertIs(Game(board=board).board, board)

    def test_invalid_players(self):
        """Rejeita objetos de outro tipo ou jogadores com a cor trocada."""
        for kwargs in ({"white": HumanPlayer("black")}, {"black": HumanPlayer("white")},
                       {"white": "white"}, {"black": 1}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                Game(**kwargs)

    def test_invalid_board(self):
        """Rejeita um objeto que não represente um tabuleiro."""
        with self.assertRaises(ValueError):
            Game(board=[])

    def test_polymorphism(self):
        """Game aceita uma implementação diferente do contrato Player."""
        white = FirstMovePlayer("white")
        black = FirstMovePlayer("black")
        game = Game(white, black)
        self.assertIs(game.current_player, white)
        game.play_turn(game.current_player.choose_move(game.board))
        self.assertIs(game.current_player, black)
        game.play_turn(game.current_player.choose_move(game.board))
        self.assertIs(game.current_player, white)
        self.assertEqual(game.turn_count, 2)

    def test_legal_moves_current_color(self):
        """A consulta acompanha o jogador da vez após uma jogada."""
        game = Game()
        self.assertEqual(game.legal_moves(), game.board.legal_moves("white"))
        game.play_turn(game.legal_moves()[0])
        self.assertEqual(game.legal_moves(), game.board.legal_moves("black"))

    def test_alternating_turns(self):
        """Uma jogada branca e uma preta completam dois turnos."""
        game = Game()
        game.play_turn(Move(((5, 0), (4, 1))))
        self.assertEqual(game.current_player.color, "black")
        self.assertEqual(game.turn_count, 1)
        game.play_turn(Move(((2, 1), (3, 0))))
        self.assertEqual(game.current_player.color, "white")
        self.assertEqual(game.turn_count, 2)
        self.assertEqual(game.board.get_piece((3, 0)).color, "black")

    def assert_rejected_without_change(self, game, move):
        """Auxiliar: verifica estado, jogador e contador após rejeição."""
        before = str(game.board)
        player = game.current_player
        count = game.turn_count
        with self.assertRaises(ValueError):
            game.play_turn(move)
        self.assertEqual(str(game.board), before)
        self.assertIs(game.current_player, player)
        self.assertEqual(game.turn_count, count)

    def test_reject_opponent_move(self):
        """Pretas não podem jogar no primeiro turno, mesmo com jogada legal."""
        game = Game()
        self.assert_rejected_without_change(game, game.board.legal_moves("black")[0])

    def test_reject_same_player_twice(self):
        """Brancas não podem jogar novamente antes das pretas."""
        game = Game()
        game.play_turn(game.legal_moves()[0])
        self.assert_rejected_without_change(game, game.board.legal_moves("white")[0])

    def test_reject_invalid_geometry(self):
        """Board rejeita geometria proibida sem passar a vez."""
        self.assert_rejected_without_change(Game(), Move(((5, 0), (3, 0))))

    def test_reject_empty_origin(self):
        """Não se pode jogar a partir de uma casa vazia."""
        self.assert_rejected_without_change(Game(), Move(((4, 1), (3, 2))))

    def test_reject_invalid_type(self):
        """Uma string não substitui o objeto Move."""
        self.assert_rejected_without_change(Game(), "5,0 -> 4,1")

    def test_multiple_capture_one_turn(self):
        """Dois saltos da mesma peça contam como um único turno."""
        board = Board(setup=False)
        board.place_piece((5, 0), Piece("white"))
        board.place_piece((4, 1), Piece("black"))
        board.place_piece((2, 3), Piece("black"))
        game = Game(board=board)
        game.play_turn(game.legal_moves()[0])
        self.assertEqual(game.turn_count, 1)
        self.assertEqual(game.current_player.color, "black")
        self.assertEqual(board.count_pieces("black"), 0)
        self.assertEqual(board.get_piece((1, 4)).color, "white")

    def test_reject_incomplete_capture(self):
        """Uma sequência interrompida não muda o estado nem o turno."""
        board = Board(setup=False)
        board.place_piece((5, 0), Piece("white"))
        board.place_piece((4, 1), Piece("black"))
        board.place_piece((2, 3), Piece("black"))
        self.assert_rejected_without_change(Game(board=board), Move(((5, 0), (3, 2)), ((4, 1),)))

    def test_mandatory_capture(self):
        """Game mantém a prioridade das capturas determinada pelo tabuleiro."""
        board = Board(setup=False)
        board.place_piece((5, 0), Piece("white"))
        board.place_piece((5, 6), Piece("white"))
        board.place_piece((4, 1), Piece("black"))
        game = Game(board=board)
        self.assert_rejected_without_change(game, Move(((5, 6), (4, 7))))
        self.assertTrue(all(move.captures for move in game.legal_moves()))

    def test_promotion_passes_turn(self):
        """A promoção acontece antes da troca do jogador da vez."""
        board = Board(setup=False)
        board.place_piece((1, 2), Piece("white"))
        # A partida precisa ter adversário para não começar encerrada.
        board.place_piece((6, 7), Piece("black"))
        game = Game(board=board)
        game.play_turn(Move(((1, 2), (0, 3))))
        self.assertTrue(board.get_piece((0, 3)).is_king)
        self.assertEqual(game.current_player.color, "black")
        self.assertEqual(game.turn_count, 1)

    def test_no_legal_moves(self):
        """Sem alternativas, a consulta retorna lista vazia sem trocar a vez."""
        game = Game(board=Board(setup=False))
        self.assertEqual(game.legal_moves(), [])
        self.assertEqual(game.current_player.color, "white")
        self.assertEqual(game.turn_count, 0)

    def test_read_only_properties(self):
        """As propriedades públicas não permitem trocar o estado por atribuição."""
        game = Game()
        for name, value in (("current_player", HumanPlayer("black")), ("turn_count", 5), ("board", Board())):
            with self.subTest(name=name), self.assertRaises(AttributeError):
                setattr(game, name, value)


if __name__ == "__main__":
    unittest.main()
