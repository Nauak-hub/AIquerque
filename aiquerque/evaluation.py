"""Avaliação heurística de material para a futura busca Minimax."""

from .board import Board

# Pesos definidos na variante didática do projeto.
MAN_VALUE = 1
KING_VALUE = 3


def evaluate(board: Board, color: str) -> int:
    """Retorna a diferença de material na perspectiva da cor informada.

    Positivo indica vantagem material; negativo, desvantagem; zero,
    equilíbrio. Não determina o resultado da partida e não altera o
    tabuleiro. Estados terminais serão tratados separadamente na busca.
    """
    if not isinstance(board, Board):
        raise ValueError("Informe um objeto Board.")
    if color not in ("white", "black"):
        raise ValueError("A cor deve ser 'white' ou 'black'.")

    score = 0

    # Percorre as 64 casas pela interface pública de Board.
    for row in board.cells:
        for piece in row:
            # Casas vazias não possuem valor material.
            if piece is None:
                continue

            # Uma dama vale três pontos no total, não um mais três.
            value = KING_VALUE if piece.is_king else MAN_VALUE

            # Soma as peças da perspectiva avaliada e subtrai as adversárias.
            if piece.color == color:
                score += value
            else:
                score -= value

    return score
