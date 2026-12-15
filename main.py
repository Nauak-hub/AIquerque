"""Ponto de entrada do AIquerque: demonstra movimentos comuns e capturas consecutivas."""

# Importamos a versão centralizada e a classe que representa o tabuleiro.
from aiquerque import __version__
from aiquerque.board import Board
from aiquerque.move import Move
from aiquerque.piece import Piece


def main():
    """Exibe o tabuleiro inicial, um deslocamento e uma captura dupla."""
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


    # Criamos um cenário pequeno para demonstrar uma captura consecutiva.
    # O tabuleiro inicial continua independente deste exemplo.
    scenario = Board(setup=False)
    scenario.place_piece((5, 0), Piece("white"))
    scenario.place_piece((4, 1), Piece("black"))
    scenario.place_piece((2, 3), Piece("black"))
    print("\nCenario de captura:")
    print(scenario)

    # Há uma única sequência legal neste cenário. O segundo salto é
    # obrigatório porque a mesma peça pode continuar capturando.
    moves = scenario.legal_moves("white")
    print(f"Jogadas legais das brancas: {len(moves)}")
    capture = moves[0]
    print(f"Caminho: {capture.path}")
    print(f"Capturas: {capture.captures}")
    scenario.apply_move(capture)
    print("Tabuleiro apos a captura:")
    print(scenario)
    print(f"Brancas: {scenario.count_pieces('white')} | Pretas: {scenario.count_pieces('black')}")


# A demonstração só ocorre ao executar o arquivo diretamente.
if __name__ == "__main__":
    main()
