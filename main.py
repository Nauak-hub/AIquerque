"""Ponto de entrada: partida interativa ou demonstração das regras."""

# argparse é nativo do Python e interpreta opções da linha de comando.
import argparse

# Importamos a versão centralizada e a classe que representa o tabuleiro.
from aiquerque import __version__
from aiquerque.board import Board
from aiquerque.move import Move
from aiquerque.piece import Piece
from aiquerque.game import Game
from aiquerque.terminal import run_match
from aiquerque.ai_player import AIPlayer


def demo():
    """Exibe movimentos, capturas, promoção, alternância e resultados."""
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


    # Um cenário separado demonstra a promoção e o recuo de uma dama.
    promotion = Board(setup=False)
    promotion.place_piece((1, 2), Piece("white"))
    promotion.apply_move(Move(((1, 2), (0, 3))))
    print("\nCenario de promocao:")
    print(promotion)
    print(f"Promovida: {promotion.get_piece((0, 3)).is_king}")
    # A peça branca pode agora descer, algo proibido antes da promoção.
    promotion.apply_move(Move(((0, 3), (1, 2))))
    print("Dama apos recuar:")
    print(promotion)


    # Game coordena uma partida separada, sem pedir entrada ao usuário.
    # Cada jogada válida passa a vez ao outro jogador.
    game = Game()
    print("\nCenario de turnos:")
    print(f"Jogador da vez: {game.current_player.color}")
    game.play_turn(Move(((5, 0), (4, 1))))
    print(f"Jogador da vez: {game.current_player.color}")
    game.play_turn(Move(((2, 1), (3, 0))))
    print(f"Jogador da vez: {game.current_player.color}")
    print(f"Turnos completos: {game.turn_count}")


    # A captura da última adversária encerra a partida com vitória branca.
    final_board = Board(setup=False)
    final_board.place_piece((5, 0), Piece("white"))
    final_board.place_piece((4, 1), Piece("black"))
    final_game = Game(board=final_board)
    print("\nCenario de resultado:")
    print(f"Resultado inicial: {final_game.result()}")
    final_game.play_turn(final_game.legal_moves()[0])
    print(f"Vencedor: {final_game.result()}")

    # Duas damas afastadas repetem a posição inicial duas vezes.
    # A terceira ocorrência (inicial + duas repetições) encerra a partida.
    draw_board = Board(setup=False)
    draw_board.place_piece((7, 0), Piece("white", True))
    draw_board.place_piece((0, 7), Piece("black", True))
    draw_game = Game(board=draw_board)
    cycle = (((7, 0), (6, 1)), ((0, 7), (1, 6)),
             ((6, 1), (7, 0)), ((1, 6), (0, 7)))
    for _ in range(2):
        for path in cycle:
            draw_game.play_turn(Move(path))
    print(f"Resultado por repeticao: {draw_game.result()}")
    print(f"Turnos sem captura ou promocao: {draw_game.quiet_turns}")


def main(argv=None) -> None:
    """Seleciona o modo de execução; argv permite simular opções nos testes."""
    # Sem argumentos, o programa abre uma partida humana completa.
    parser = argparse.ArgumentParser(description="AIquerque - jogo de damas")
    parser.add_argument("--demo", action="store_true",
                        help="Exibe os cenários das etapas anteriores e termina.")
    parser.add_argument("--mode", choices=("human", "ai", "ai-ai"), default="human",
                        help="Humano x humano, humano x IA ou IA x IA.")
    parser.add_argument("--difficulty", choices=("easy", "normal", "hard"), default="normal")
    parser.add_argument("--ai-color", choices=("white", "black"), default="black")
    parser.add_argument("--seed", type=int, default=None, help="Semente da IA facil.")
    parser.add_argument("--gui", action="store_true", help="Abre a interface gráfica.")
    args = parser.parse_args(argv)

    if args.gui:
        from aiquerque.gui import run_gui
        run_gui()
    elif args.demo:
        demo()
    else:
        print(f"AIquerque - v{__version__}")
        if args.mode == "human":
            run_match()
        else:
            # Instâncias independentes, inclusive para a escolha aleatória.
            white = AIPlayer("white", args.difficulty, args.seed) if args.mode == "ai-ai" or args.ai_color == "white" else None
            black_seed = None if args.seed is None else args.seed + 1
            black = AIPlayer("black", args.difficulty, black_seed) if args.mode == "ai-ai" or args.ai_color == "black" else None
            run_match(Game(white=white, black=black))


# Executa o modo escolhido somente quando este arquivo é iniciado diretamente.
if __name__ == "__main__":
    main()
