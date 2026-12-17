"""Define o contrato dos jogadores e a escolha humana de uma jogada."""

# ABC e abstractmethod permitem definir uma classe abstrata em Python.
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .game import Game

from .board import Board
from .move import Move


class Player(ABC):
    """Representa um jogador de uma cor, independentemente da estratégia."""

    def __init__(self, color: str):
        """Valida e armazena a cor que o jogador controla."""
        if color not in ("white", "black"):
            raise ValueError("A cor deve ser 'white' ou 'black'.")
        self._color = color

    @property
    def color(self) -> str:
        """Retorna a cor sem permitir sua troca pela interface pública."""
        return self._color

    @abstractmethod
    def choose_move(self, board: Board) -> Move | None:
        """Escolhe uma jogada legal ou retorna None se não houver opções ou houver desistência da sessão."""
        # Cada subclasse define como escolhe: humano ou, futuramente, IA.


    def choose_turn(self, game: "Game") -> Move | None:
        """Escolhe no estado real; humanos só precisam do tabuleiro."""
        return self.choose_move(game.board)


class HumanPlayer(Player):
    """Permite que uma pessoa escolha uma jogada pelo terminal."""

    def choose_move(self, board: Board) -> Move | None:
        """Mostra alternativas numeradas; q encerra a sessão sem executar uma jogada."""
        # Consultamos as regras de Board, inclusive a captura obrigatória.
        moves = board.legal_moves(self.color)
        if not moves:
            return None

        # A numeração começa em 1 para facilitar a escolha humana.
        for index, move in enumerate(moves, start=1):
            print(f"{index}. {move.path} | Capturas: {move.captures}")

        while True:
            # Removemos espaços e aceitamos q ou Q para sair sem jogar.
            answer = input("Escolha uma jogada (ou q para sair): ").strip()
            if answer.lower() == "q":
                return None

            # A conversão pode falhar se o texto não representar um inteiro.
            try:
                choice = int(answer)
            except ValueError:
                print("Opcao invalida. Digite um numero.")
                continue

            # Validamos antes de subtrair 1: índices negativos seriam aceitos
            # pelo Python, mas não representam opções válidas para o usuário.
            if 1 <= choice <= len(moves):
                return moves[choice - 1]
            print("Opcao invalida. Escolha um numero da lista.")
