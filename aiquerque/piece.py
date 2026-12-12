"""Representa as peças do AIquerque, sem depender do tabuleiro ou da IA."""


class Piece:
    """Armazena a cor e a condição de uma peça (comum ou dama)."""

    def __init__(self, color: str, is_king: bool = False):
        """Cria uma peça branca ou preta; por padrão, ela é comum.

        color: 'white' (branca) ou 'black' (preta).
        is_king: True para uma dama; False para uma peça comum.
        """
        # Aceitamos somente as duas cores existentes no jogo.
        # Isso evita criar peças que não pertencem a nenhum jogador.
        if color not in ("white", "black"):
            raise ValueError("A cor deve ser 'white' ou 'black'.")

        # O estado de promoção precisa ser um valor booleano real.
        # Não aceitamos, por exemplo, a string 'False', que é texto.
        if not isinstance(is_king, bool):
            raise ValueError("is_king deve ser True ou False.")

        # O sublinhado indica atributos de uso interno da classe.
        # A leitura pública será feita pelas propriedades abaixo.
        self._color = color
        self._is_king = is_king

    @property
    def color(self) -> str:
        """Retorna a cor da peça, sem permitir atribuição direta."""
        # A cor permanece a mesma durante toda a partida.
        return self._color

    @property
    def is_king(self) -> bool:
        """Retorna True se a peça for dama; caso contrário, False."""
        # A consulta não altera o estado interno da peça.
        return self._is_king

    def promote(self) -> None:
        """Transforma a peça em dama, preservando a sua cor."""
        # A promoção altera apenas o tipo da peça.
        # Se já for dama, continua sendo dama (operação idempotente).
        # O futuro Board decidirá QUANDO a promoção é permitida.
        self._is_king = True
