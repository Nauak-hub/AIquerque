"""Ponto de entrada do AIquerque: demonstra o tabuleiro e a movimentação comum."""

# Importamos a versão centralizada e a classe que representa o tabuleiro.
from aiquerque import __version__
from aiquerque.board import Board
from aiquerque.move import Move


def main():
    """Exibe o tabuleiro inicial e demonstra um deslocamento comum."""
    print(f"AIquerque - v{__version__}")
    print("Ambiente configurado com sucesso!")

    # O construtor monta automaticamente a posição inicial das damas.
    board = Board()
    # print chama o método __str__ do tabuleiro.
    print(board)
    print("Legenda: b/p = branca/preta; B/P = damas; . = vazia")
    print(f"Brancas: {board.count_pieces('white')} | Pretas: {board.count_pieces('black')}")

    # Listamos as opções das brancas sem alterar o estado inicial.
    print(f"Movimentos comuns das brancas: {len(board.simple_moves('white'))}")

    # Criamos um deslocamento de uma casa diagonal e aplicamos ao tabuleiro.
    move = Move(((5, 0), (4, 1)))
    board.apply_move(move)
    print("Movimento: (5, 0) -> (4, 1)")
    print(board)


# A demonstração só ocorre ao executar o arquivo diretamente.
if __name__ == "__main__":
    main()
