"""Representa uma jogada completa, sem alterar o tabuleiro."""

# dataclass gera o construtor, a comparação por valor e a representação
# textual. frozen=True impede a alteração dos atributos após a criação.
from dataclasses import dataclass

# Uma casa é representada por (linha, coluna), ambas iniciadas em zero.
Square = tuple[int, int]


def _validate_square(square: Square) -> None:
    """Verifica o formato e os limites de uma coordenada do tabuleiro 8x8."""
    # Tuplas são imutáveis. Exigir duas coordenadas inteiras também evita
    # armazenar listas mutáveis, textos ou booleanos como posições.
    if not isinstance(square, tuple) or len(square) != 2:
        raise ValueError("A casa deve ser uma tupla (linha, coluna).")
    for coordinate in square:
        if type(coordinate) is not int or not 0 <= coordinate < 8:
            raise ValueError("As coordenadas devem ser inteiros de 0 a 7.")


@dataclass(frozen=True)
class Move:
    """Armazena o trajeto de um turno e as casas das peças capturadas.

    path: origem seguida de cada casa de chegada.
    captures: casas das peças adversárias capturadas, na ordem dos saltos.
    A classe valida a estrutura dos dados; Board verificará as regras do jogo.
    """

    # Uma movimentação comum possui duas casas no caminho e zero capturas.
    # Uma captura dupla possui três casas no caminho e duas capturas.
    path: tuple[Square, ...]
    captures: tuple[Square, ...] = ()

    def __post_init__(self) -> None:
        """Valida os dados após o construtor gerado pelo dataclass."""
        # Os dois atributos precisam ser tuplas para que a jogada inteira
        # permaneça imutável, inclusive durante as futuras simulações da IA.
        if not isinstance(self.path, tuple) or not isinstance(self.captures, tuple):
            raise ValueError("path e captures devem ser tuplas.")

        # Toda jogada precisa de uma origem e pelo menos uma chegada.
        if len(self.path) < 2:
            raise ValueError("O caminho precisa de origem e destino.")

        # Valida todas as coordenadas, inclusive as das peças capturadas.
        for square in self.path + self.captures:
            _validate_square(square)

        # Sem captura, o turno contém um único deslocamento.
        if not self.captures and len(self.path) != 2:
            raise ValueError("Uma jogada sem captura possui duas casas.")

        # Em uma sequência de capturas, cada salto captura uma peça.
        # Exemplo: três casas no trajeto representam dois saltos.
        if self.captures and len(self.captures) != len(self.path) - 1:
            raise ValueError("Cada salto deve corresponder a uma captura.")

        # A legalidade (diagonais, ocupação, cor, captura obrigatória etc.)
        # depende do estado do tabuleiro e será responsabilidade de Board.
