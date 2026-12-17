"""Compara os algoritmos sob as mesmas condições, sem dependências externas."""
from time import perf_counter
from aiquerque.game import Game
from aiquerque.minimax import Minimax


def compare(game: Game, depth: int):
    """Retorna resultado e tempo de cada algoritmo; verifica equivalência."""
    rows = []
    for pruning in (False, True):
        start = perf_counter()
        result = Minimax(depth, alpha_beta=pruning).analyze(game)
        elapsed = perf_counter() - start
        rows.append((result, elapsed))
    plain, pruned = rows[0][0], rows[1][0]
    assert plain.score == pruned.score and plain.move == pruned.move
    assert pruned.nodes <= plain.nodes
    return rows


def main():
    game = Game()
    for depth in (2, 3, 4):
        print(f"Profundidade {depth}")
        for name, (r, elapsed) in zip(("Minimax", "Alfa-Beta"), compare(game, depth)):
            print(f"{name}: score={r.score}, nos={r.nodes}, cortes={r.cutoffs}, tempo={elapsed:.6f}s, jogada={r.move.path}")


if __name__ == "__main__":
    main()
