"""Jogador artificial: aleatório ou Minimax com poda Alfa-Beta."""
import random

from .board import Board
from .game import Game
from .minimax import Minimax, SearchResult
from .move import Move
from .player import Player


class AIPlayer(Player):
    """Implementa o mesmo contrato de Player, sem depender de teclado."""
    def __init__(self, color: str, difficulty: str = "normal", seed: int | None = None):
        super().__init__(color)
        if difficulty not in ("easy", "normal", "hard"):
            raise ValueError("Dificuldade inválida.")
        self.difficulty = difficulty
        self._rng = random.Random(seed)
        # Normal e difícil usam poda: o valor ótimo é o mesmo que sem poda.
        self._engine = None if difficulty == "easy" else Minimax(3 if difficulty == "normal" else 5, alpha_beta=True)
        self.last_search: SearchResult | None = None

    def choose_move(self, board: Board) -> Move | None:
        """Analisa um tabuleiro isolado, sem histórico prévio de partida."""
        return self.choose_turn(Game(board=board, starting_color=self.color))

    def choose_turn(self, game: Game) -> Move | None:
        """Usa o estado completo para preservar empates e a vez durante a busca."""
        if not isinstance(game, Game) or game.current_player.color != self.color:
            raise ValueError("Informe uma partida na vez desta IA.")
        self.last_search = None
        moves = game.legal_moves()
        if not moves:
            return None
        if self._engine is None:
            return self._rng.choice(moves)
        self.last_search = self._engine.analyze(game)
        return self.last_search.move
