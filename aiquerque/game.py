"""Coordena os jogadores e os turnos sem duplicar as regras do tabuleiro."""

from .board import Board
from .move import Move
from .player import Player, HumanPlayer


class Game:
    """Mantém o tabuleiro, os dois jogadores e o controle dos turnos."""

    def __init__(self, white: Player | None = None,
                 black: Player | None = None, board: Board | None = None):
        """Cria uma partida; por padrão, dois humanos e a posição inicial."""
        # None indica que devemos criar o componente padrão. Cada Game
        # recebe seus próprios objetos, sem compartilhar instâncias padrão.
        if white is None:
            white = HumanPlayer("white")
        if black is None:
            black = HumanPlayer("black")
        if board is None:
            board = Board()

        # Aceitamos qualquer subclasse de Player que tenha a cor correta.
        # Isso permitirá integrar AIPlayer sem modificar o controle de turnos.
        if not isinstance(white, Player) or white.color != "white":
            raise ValueError("O jogador branco deve ser Player da cor white.")
        if not isinstance(black, Player) or black.color != "black":
            raise ValueError("O jogador preto deve ser Player da cor black.")
        if not isinstance(board, Board):
            raise ValueError("Informe um objeto Board.")

        # Se um tabuleiro foi fornecido, a partida utiliza esse mesmo objeto.
        # Isso permite montar posições específicas para os testes.
        self._board = board
        self._players = (white, black)
        self._current_index = 0  # Brancas começam.
        self._turn_count = 0     # Conta somente turnos completos e válidos.

    @property
    def board(self) -> Board:
        """Retorna o tabuleiro da partida para consultas e exibição."""
        return self._board

    @property
    def current_player(self) -> Player:
        """Retorna o jogador que tem a vez."""
        return self._players[self._current_index]

    @property
    def turn_count(self) -> int:
        """Retorna a quantidade de turnos válidos já executados."""
        return self._turn_count

    def legal_moves(self) -> list[Move]:
        """Consulta somente as jogadas legais do jogador da vez."""
        return self._board.legal_moves(self.current_player.color)

    def play_turn(self, move: Move) -> None:
        """Executa uma jogada válida e passa a vez ao outro jogador."""
        if not isinstance(move, Move):
            raise ValueError("Informe um objeto Move.")

        # Board valida a geometria e as capturas, mas não sabe de quem é a vez.
        # Game verifica a propriedade da peça antes de delegar a execução.
        piece = self._board.get_piece(move.path[0])
        if piece is None or piece.color != self.current_player.color:
            raise ValueError("A origem deve conter uma peça do jogador da vez.")

        # Se Board rejeitar a jogada, lançará ValueError. As linhas seguintes
        # não serão executadas: a vez e o contador permanecem inalterados.
        self._board.apply_move(move)

        # Alterna entre índices 0 e 1. Uma captura múltipla conta como um turno.
        self._current_index = 1 - self._current_index
        self._turn_count += 1
