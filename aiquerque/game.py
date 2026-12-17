"""Coordena os jogadores, turnos e resultados da partida."""

from .board import Board
from .move import Move
from .player import Player, HumanPlayer


class Game:
    """Mantém o tabuleiro, os jogadores, os turnos e o resultado."""

    def __init__(self, white: Player | None = None,
                 black: Player | None = None, board: Board | None = None,
                 *, starting_color: str = "white"):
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
        # A partida padrão começa pelas brancas. A cor opcional serve
        # para análise isolada de um tabuleiro sem histórico.
        if starting_color not in ("white", "black"):
            raise ValueError("Cor inicial inválida.")
        self._current_index = 0 if starting_color == "white" else 1
        self._turn_count = 0     # Conta somente turnos completos e válidos.

        # Conta turnos consecutivos sem captura nem promoção. A posição
        # inicial já representa a primeira ocorrência para a repetição.
        self._quiet_turns = 0
        self._position_counts = {self._position_key(): 1}

    @property
    def board(self) -> Board:
        """Retorna o tabuleiro da partida para consultas e exibição."""
        return self._board

    @property
    def players(self) -> tuple[Player, Player]:
        """Jogadores branco e preto, para exibição do modo de partida."""
        return self._players

    @property
    def current_player(self) -> Player:
        """Retorna o jogador que tem a vez."""
        return self._players[self._current_index]

    @property
    def turn_count(self) -> int:
        """Retorna a quantidade de turnos válidos já executados."""
        return self._turn_count

    @property
    def quiet_turns(self) -> int:
        """Retorna os turnos consecutivos sem captura nem promoção."""
        return self._quiet_turns

    def _position_key(self) -> tuple:
        """Identifica a posição por conteúdo e pela cor que tem a vez."""
        # Cada casa vira None ou uma tupla (cor, condição de dama).
        # As tuplas são imutáveis e podem ser chaves de um dicionário.
        # Não usamos a identidade dos objetos Piece, apenas seus valores.
        cells = tuple(
            tuple(None if piece is None else (piece.color, piece.is_king)
                  for piece in row)
            for row in self._board.cells
        )
        return (self.current_player.color, cells)

    def result(self) -> str | None:
        """Retorna white/black (vencedor), draw (empate) ou None (em jogo)."""
        current = self.current_player.color
        opponent = self._players[1 - self._current_index].color

        # Vitória tem prioridade sobre empate. Se a cor da vez não possui
        # peças, perdeu. Um cenário artificial sem peças de ambos os lados
        # também segue esta primeira regra, de forma determinística.
        if self._board.count_pieces(current) == 0:
            return opponent
        if self._board.count_pieces(opponent) == 0:
            return current
        # Consultamos Board diretamente, para não chamar legal_moves de
        # Game, que por sua vez depende do resultado da partida.
        if not self._board.legal_moves(current):
            return opponent

        # Verifica a frequência da posição atual e o limite de 40 turnos
        # individuais. Consultar o resultado não incrementa o histórico.
        if self._position_counts.get(self._position_key(), 0) >= 3:
            return "draw"
        if self._quiet_turns >= 40:
            return "draw"
        return None

    def legal_moves(self) -> list[Move]:
        """Consulta as jogadas da vez, ou lista vazia se a partida terminou."""
        if self.result() is not None:
            return []
        return self._board.legal_moves(self.current_player.color)

    def play_turn(self, move: Move) -> None:
        """Executa uma jogada válida e passa a vez ao outro jogador."""
        if not isinstance(move, Move):
            raise ValueError("Informe um objeto Move.")

        # Não se pode continuar depois de uma vitória ou de um empate.
        if self.result() is not None:
            raise ValueError("A partida já terminou.")

        # Board valida a geometria e as capturas, mas não sabe de quem é a vez.
        # Game verifica a propriedade da peça antes de delegar a execução.
        piece = self._board.get_piece(move.path[0])
        if piece is None or piece.color != self.current_player.color:
            raise ValueError("A origem deve conter uma peça do jogador da vez.")

        # Se Board rejeitar a jogada, lançará ValueError. As linhas seguintes
        # não serão executadas: a vez e o contador permanecem inalterados.
        # Guardamos o tipo anterior para detectar uma promoção real.
        # Board transfere a mesma instância e a promove, se necessário.
        was_king = piece.is_king
        self._board.apply_move(move)

        # Captura ou promoção reinicia a contagem. Um salto múltiplo é
        # um só turno, e movimentar uma dama já promovida não reinicia.
        if move.captures or (not was_king and piece.is_king):
            self._quiet_turns = 0
        else:
            self._quiet_turns += 1

        # Alterna entre índices 0 e 1. Uma captura múltipla conta como um turno.
        self._current_index = 1 - self._current_index
        self._turn_count += 1

        # Só registramos a posição depois da troca de jogador: a mesma
        # disposição das peças com a outra cor na vez é outro estado.
        key = self._position_key()
        self._position_counts[key] = self._position_counts.get(key, 0) + 1

    def copy(self) -> "Game":
        """Copia o estado para busca, sem compartilhar peças nem histórico.

        Os jogadores da cópia são humanos inertes: a busca nunca pede input.
        Apenas suas cores importam; estratégias e geradores não são copiados.
        """
        clone = Game(board=self._board.copy())
        clone._current_index = self._current_index
        clone._turn_count = self._turn_count
        clone._quiet_turns = self._quiet_turns
        # Chaves são tuplas imutáveis; valores são inteiros.
        clone._position_counts = self._position_counts.copy()
        return clone

    def successor(self, move: Move) -> "Game":
        """Retorna um novo estado após uma jogada completa, sem alterar este."""
        clone = self.copy()
        clone.play_turn(move)
        return clone
