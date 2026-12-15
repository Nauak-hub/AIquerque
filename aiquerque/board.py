"""Armazena o tabuleiro e implementa movimentos, capturas e promoção de peças."""

# Reutilizamos a representação e a validação de coordenadas de Move,
# evitando repetir a mesma regra de limites em arquivos diferentes.
from .move import Move, Square, _validate_square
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

    @staticmethod
    def _directions(piece: Piece) -> tuple[int, ...]:
        """Retorna os sentidos de linha permitidos para a peça."""
        # Damas podem subir e descer; peças comuns só avançam.
        if piece.is_king:
            return (-1, 1)
        return (-1,) if piece.color == "white" else (1,)

    def simple_moves(self, color: str) -> list[Move]:
        """Lista deslocamentos comuns de uma cor, sem considerar capturas.

        Peças comuns avançam e damas avançam ou recuam. Para respeitar
        a captura obrigatória, consulte legal_moves() em vez deste método.
        A consulta não modifica o tabuleiro.
        """
        if color not in ("white", "black"):
            raise ValueError("A cor deve ser 'white' ou 'black'.")

        moves: list[Move] = []

        # Percorremos todas as casas para encontrar as peças da cor pedida.
        for row in range(8):
            for col in range(8):
                piece = self._cells[row][col]
                if piece is None or piece.color != color:
                    continue

                # A mesma regra serve para peças comuns e damas.
                # Para cada sentido de linha, examinamos as duas colunas.
                for direction in self._directions(piece):
                    for col_step in (-1, 1):
                        new_row = row + direction
                        new_col = col + col_step

                        # Verificamos os limites ANTES de acessar a matriz.
                        # Isso também impede índices negativos de voltar ao fim.
                        if not (0 <= new_row < 8 and 0 <= new_col < 8):
                            continue

                        # A casa precisa estar vazia. Um passo diagonal a partir
                        # de uma casa escura sempre termina em outra casa escura.
                        if self._cells[new_row][new_col] is None:
                            moves.append(Move(((row, col), (new_row, new_col))))

        return moves

    def capture_moves(self, color: str) -> list[Move]:
        """Lista todas as sequências completas de captura da cor solicitada."""
        if color not in ("white", "black"):
            raise ValueError("A cor deve ser 'white' ou 'black'.")

        moves: list[Move] = []
        # Procuramos capturas em todas as peças da cor, não apenas
        # na peça selecionada. Isso permite exigir a captura no turno inteiro.
        for row in range(8):
            for col in range(8):
                piece = self._cells[row][col]
                if piece is None or piece.color != color:
                    continue
                # O caminho começa na origem, sem peças capturadas.
                moves.extend(self._capture_sequences(((row, col),), ()))
        return moves

    def _capture_sequences(
        self, path: tuple[Square, ...], captures: tuple[Square, ...]
    ) -> list[Move]:
        """Explora recursivamente os saltos possíveis no estado simulado.

        path guarda a origem e cada chegada; captures guarda as casas
        adversárias removidas até aqui. Retornamos apenas turnos completos.
        """
        row, col = path[-1]
        piece = self._cells[row][col]
        sequences: list[Move] = []

        # Damas podem mudar de direção entre saltos. A retirada de cada
        # adversário na cópia impede capturar a mesma peça novamente.
        for direction in self._directions(piece):
            for col_step in (-1, 1):
                # A peça adversária fica a uma casa; a chegada, a duas.
                middle = (row + direction, col + col_step)
                destination = (row + 2 * direction, col + 2 * col_step)
                new_row, new_col = destination

                # Se a chegada está dentro do tabuleiro, o ponto intermediário
                # também está. A verificação impede índices negativos.
                if not (0 <= new_row < 8 and 0 <= new_col < 8):
                    continue
                enemy = self.get_piece(middle)
                if enemy is None or enemy.color == piece.color:
                    continue
                if self.get_piece(destination) is not None:
                    continue

                # Cada ramo recebe uma cópia independente. Retiramos a peça
                # capturada nela, sem alterar o tabuleiro real nem outros ramos.
                clone = self.copy()
                moving_piece = clone._cells[row][col]
                clone._cells[row][col] = None
                mid_row, mid_col = middle
                clone._cells[mid_row][mid_col] = None
                clone._cells[new_row][new_col] = moving_piece

                # A chamada recursiva procura o próximo salto da MESMA peça.
                # As tuplas são imutáveis: concatená-las cria novos trajetos.
                sequences.extend(clone._capture_sequences(
                    path + (destination,), captures + (middle,)
                ))

        # Caso-base: sem continuação, o turno termina. Não registramos
        # um caminho sem captura. Uma peça que chega à última linha também
        # não tem saltos para frente, então sua sequência termina aqui.
        # Não promovemos durante a simulação de saltos: a promoção acontece
        # apenas na aplicação do turno completo, impedindo continuar como dama.
        if not sequences and captures:
            return [Move(path, captures)]
        return sequences

    def legal_moves(self, color: str) -> list[Move]:
        """Prioriza capturas completas; sem capturas, retorna passos comuns."""
        # Qualquer captura disponível impede todos os movimentos comuns
        # da mesma cor. Não exigimos a sequência de maior comprimento.
        captures = self.capture_moves(color)
        if captures:
            return captures
        return self.simple_moves(color)

    def apply_move(self, move: Move) -> None:
        """Valida e aplica um turno completo, comum ou de captura.

        Promove a peça ao final da jogada, se alcançar sua última linha.
        Game será responsável por controlar o jogador da vez.
        """
        if not isinstance(move, Move):
            raise ValueError("Informe um objeto Move.")

        # O caminho pode conter vários saltos; usamos a primeira e a
        # última casa para identificar origem e destino final.
        origin, destination = move.path[0], move.path[-1]
        piece = self.get_piece(origin)
        if piece is None:
            raise ValueError("A origem não possui peça.")

        # A igualdade por conteúdo de Move valida também o trajeto inteiro
        # e a ordem das capturas. Nenhuma alteração ocorre antes deste teste.
        if move not in self.legal_moves(piece.color):
            raise ValueError("Jogada inválida.")

        # Retira a peça da origem e todas as adversárias registradas na
        # jogada válida. As chegadas intermediárias ficam vazias.
        row, col = origin
        self._cells[row][col] = None
        for captured_row, captured_col in move.captures:
            self._cells[captured_row][captured_col] = None

        # Transfere a mesma instância para o destino final.
        new_row, new_col = destination
        self._cells[new_row][new_col] = piece

        # Cada cor tem sua própria linha de promoção. A peça só se torna
        # dama depois de executar todos os saltos do turno validado.
        promotion_row = 0 if piece.color == "white" else 7
        if not piece.is_king and new_row == promotion_row:
            piece.promote()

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
