"""Armazena o estado do tabuleiro; as regras de jogadas virão depois."""

# Reutilizamos a representação e a validação de coordenadas de Move,
# evitando repetir a mesma regra de limites em arquivos diferentes.
from .move import Square, _validate_square
from .piece import Piece


class Board:
    """Representa um tabuleiro 8x8 com peças brancas e pretas."""

    def __init__(self, setup: bool = True):
        """Cria a posição inicial ou, com setup=False, um tabuleiro vazio."""
        if not isinstance(setup, bool):
            raise ValueError("setup deve ser True ou False.")

        # Cada linha é uma lista independente. None representa casa vazia.
        # Não usamos [[None] * 8] * 8, pois isso repetiria a mesma linha.
        self._cells: list[list[Piece | None]] = [
            [None for _ in range(8)] for _ in range(8)
        ]

        if setup:
            # As peças pretas começam em cima e as brancas embaixo.
            for row in range(8):
                for col in range(8):
                    # Só as casas escuras recebem peças.
                    if (row + col) % 2 == 1:
                        if row < 3:
                            self._cells[row][col] = Piece("black")
                        elif row > 4:
                            self._cells[row][col] = Piece("white")

    @property
    def cells(self) -> tuple[tuple[Piece | None, ...], ...]:
        """Retorna uma visão imutável da estrutura de linhas e colunas."""
        # As tuplas impedem a alteração direta das casas por esta interface.
        # As peças contidas nelas continuam sendo os objetos Piece originais.
        return tuple(tuple(row) for row in self._cells)

    def get_piece(self, square: Square) -> Piece | None:
        """Consulta uma casa; devolve a peça encontrada ou None."""
        _validate_square(square)
        row, col = square
        return self._cells[row][col]

    def place_piece(self, square: Square, piece: Piece) -> None:
        """Posiciona uma peça em casa escura e vazia, para montar cenários."""
        _validate_square(square)
        row, col = square

        # Este método prepara posições de teste, não executa uma jogada.
        if not isinstance(piece, Piece):
            raise ValueError("Informe um objeto Piece.")
        if (row + col) % 2 == 0:
            raise ValueError("A peça deve ficar em uma casa escura.")
        if self._cells[row][col] is not None:
            raise ValueError("A casa já está ocupada.")

        # Uma mesma instância não pode representar duas peças no tabuleiro.
        # Usamos 'is' para comparar a identidade, não apenas a cor.
        for line in self._cells:
            if any(cell is piece for cell in line):
                raise ValueError("A peça já está no tabuleiro.")

        self._cells[row][col] = piece

    def count_pieces(self, color: str) -> int:
        """Conta peças comuns e damas da cor informada."""
        if color not in ("white", "black"):
            raise ValueError("A cor deve ser 'white' ou 'black'.")

        # Percorre as 64 casas e soma somente peças da cor solicitada.
        total = 0
        for row in self._cells:
            for piece in row:
                if piece is not None and piece.color == color:
                    total += 1
        return total

    def copy(self) -> "Board":
        """Cria um tabuleiro independente, inclusive suas peças mutáveis."""
        # Começamos vazio para não duplicar as peças iniciais.
        new_board = Board(setup=False)
        for row in range(8):
            for col in range(8):
                piece = self._cells[row][col]
                if piece is not None:
                    # Criamos outra instância de Piece, preservando seu estado.
                    # Assim, promover uma peça na cópia não afeta a original.
                    new_board._cells[row][col] = Piece(piece.color, piece.is_king)
        return new_board

    def __str__(self) -> str:
        """Produz uma representação textual com coordenadas e símbolos."""
        # b/p: peça branca/preta; B/P: dama branca/preta; ponto: casa vazia.
        lines = ["  0 1 2 3 4 5 6 7"]
        for index, row in enumerate(self._cells):
            symbols = []
            for piece in row:
                if piece is None:
                    symbol = "."
                else:
                    symbol = "b" if piece.color == "white" else "p"
                    if piece.is_king:
                        symbol = symbol.upper()
                symbols.append(symbol)
            # Acrescenta a coordenada da linha e separa as casas por espaços.
            lines.append(f"{index} " + " ".join(symbols))
        return "\n".join(lines)
