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
    cutoffs: int = 0


class Minimax:
    """Escolhe uma jogada considerando as melhores respostas do adversário."""

    def __init__(self, depth: int = 3, alpha_beta: bool = False):
        if type(depth) is not int or depth < 1:
            raise ValueError("A profundidade deve ser um inteiro positivo.")
        if type(alpha_beta) is not bool:
            raise ValueError("alpha_beta deve ser booleano.")
        self.depth = depth
        self.alpha_beta = alpha_beta

    def analyze(self, game: Game) -> SearchResult:
        """Busca a partir do jogador da vez, sem alterar a partida real."""
        if not isinstance(game, Game):
            raise ValueError("Informe um objeto Game.")
        # A perspectiva é fixa mesmo quando a vez muda no estado simulado.
        color = game.current_player.color
        score, move, nodes, cutoffs = self._search(game, self.depth, color, -inf, inf)
        return SearchResult(move, score, nodes, cutoffs)

    def choose_move(self, game: Game) -> Move | None:
        return self.analyze(game).move

    def _search(self, game: Game, depth: int, color: str, alpha: float, beta: float) -> tuple[int, Move | None, int, int]:
        # Condição terminal vem antes do limite: empate e vitória não são
        # equivalentes a uma estimativa de material.
        result = game.result()
        if result is not None:
            score = 0 if result == "draw" else WIN_SCORE if result == color else -WIN_SCORE
            return score, None, 1, 0
        if depth == 0:
            return evaluate(game.board, color), None, 1, 0

        maximizing = game.current_player.color == color
        best_score = -inf if maximizing else inf
        best_move = None
        nodes = 1
        cutoffs = 0
        for move in game.legal_moves():
            # Uma captura múltipla é um turno, portanto consome um nível.
            score, _, child_nodes, child_cutoffs = self._search(
                game.successor(move), depth - 1, color, alpha, beta
            )
            nodes += child_nodes
            cutoffs += child_cutoffs
            # Comparação estrita conserva a primeira alternativa em empates.
            if (maximizing and score > best_score) or (not maximizing and score < best_score):
                best_score, best_move = score, move
            # Alfa limita MAX por baixo; beta limita MIN por cima.
            # O modo sem poda percorre todos os filhos, na mesma ordem.
            if self.alpha_beta:
                if maximizing:
                    alpha = max(alpha, best_score)
                else:
                    beta = min(beta, best_score)
                if alpha >= beta:
                    cutoffs += 1  # evento de corte, não quantidade de nós omitidos
                    break
        return int(best_score), best_move, nodes, cutoffs
