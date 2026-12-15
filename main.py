"""Ponto de entrada do AIquerque: demonstra o estado inicial do tabuleiro."""

# Importamos a versão centralizada e a classe que representa o tabuleiro.
from aiquerque import __version__
from aiquerque.board import Board


def main():
    """Exibe a identificação, o tabuleiro e a quantidade de peças."""
    print(f"AIquerque - v{__version__}")
    print("Ambiente configurado com sucesso!")

    # O construtor monta automaticamente a posição inicial das damas.
    board = Board()
    # print chama o método __str__ do tabuleiro.
    print(board)
    print("Legenda: b/p = branca/preta; B/P = damas; . = vazia")
    print(f"Brancas: {board.count_pieces('white')} | Pretas: {board.count_pieces('black')}")


# A demonstração só ocorre ao executar o arquivo diretamente.
if __name__ == "__main__":
    main()
