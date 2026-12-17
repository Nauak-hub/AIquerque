"""Busca competitiva com profundidade limitada e perspectiva fixa."""
from dataclasses import dataclass
from math import inf

from .evaluation import evaluate
from .game import Game
from .move import Move

# Mesmo um tabuleiro artificial cheio de damas vale menos de 1000 pontos.
WIN_SCORE = 1000


@dataclass(frozen=True)
class SearchResult:
    """Decisão e métricas de uma busca (raiz incluída nos nós)."""
    move: Move | None
    score: int
    nodes: int


class Minimax:
    """Escolhe uma jogada considerando as melhores respostas do adversário."""

    def __init__(self, depth: int = 3):
        if type(depth) is not int or depth < 1:
            raise ValueError("A profundidade deve ser um inteiro positivo.")
        self.depth = depth

    def analyze(self, game: Game) -> SearchResult:
        """Busca a partir do jogador da vez, sem alterar a partida real."""
        if not isinstance(game, Game):
            raise ValueError("Informe um objeto Game.")
        # A perspectiva é fixa mesmo quando a vez muda no estado simulado.
        color = game.current_player.color
        score, move, nodes = self._search(game, self.depth, color)
        return SearchResult(move, score, nodes)

    def choose_move(self, game: Game) -> Move | None:
        return self.analyze(game).move

    def _search(self, game: Game, depth: int, color: str) -> tuple[int, Move | None, int]:
        # Condição terminal vem antes do limite: empate e vitória não são
        # equivalentes a uma estimativa de material.
        result = game.result()
        if result is not None:
            score = 0 if result == "draw" else WIN_SCORE if result == color else -WIN_SCORE
            return score, None, 1
        if depth == 0:
            return evaluate(game.board, color), None, 1

        maximizing = game.current_player.color == color
        best_score = -inf if maximizing else inf
        best_move = None
        nodes = 1
        for move in game.legal_moves():
            # Uma captura múltipla é um turno, portanto consome um nível.
            score, _, child_nodes = self._search(game.successor(move), depth - 1, color)
            nodes += child_nodes
            # Comparação estrita conserva a primeira alternativa em empates.
            if (maximizing and score > best_score) or (not maximizing and score < best_score):
                best_score, best_move = score, move
        return int(best_score), best_move, nodes
