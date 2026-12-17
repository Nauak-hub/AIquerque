"""Integra a escolha dos jogadores e o controle da partida no terminal."""

from .game import Game
from .ai_player import AIPlayer


def run_match(game: Game | None = None) -> str | None:
    """Executa uma partida; retorna a cor vencedora, draw ou None se interrompida."""
    # Um cenário personalizado pode ser fornecido pelos testes. Na execução
    # normal, criamos uma partida com dois jogadores humanos e 24 peças.
    if game is None:
        game = Game()

    # Identifica ambos os jogadores sem depender da ordem das cores.
    labels = ["IA" if isinstance(p, AIPlayer) else "Humano" for p in game.players]
    print("Modo: " + " x ".join(labels))
    print("Legenda: b/p = branca/preta; B/P = damas; . = vazia")
    print("Digite o numero da jogada ou q para sair.")

    # A cada passagem, mostramos o estado real controlado por Game.
    # O terminal não altera diretamente nenhuma casa de Board.
    while True:
        print()
        print(game.board)
        print(f"Brancas: {game.board.count_pieces('white')} | "
              f"Pretas: {game.board.count_pieces('black')}")
        print(f"Turnos completos: {game.turn_count}")
        print(f"Turnos sem captura ou promocao: {game.quiet_turns}/40")

        # Verificamos o resultado ANTES de pedir a próxima escolha. Assim,
        # a última posição é exibida e não pedimos jogadas após o término.
        result = game.result()
        if result is not None:
            if result == "draw":
                print("Resultado: empate!")
            elif result == "white":
                print("Resultado: vitoria das brancas!")
            else:
                print("Resultado: vitoria das pretas!")
            return result

        # O jogador atual conhece a maneira de escolher sua jogada.
        # Game continua responsável por aplicar as regras e trocar a vez.
        player = game.current_player
        color_name = "brancas" if player.color == "white" else "pretas"
        print(f"Vez das {color_name}")
        # legal_moves já prioriza capturas: basta verificar a lista retornada.
        if any(move.captures for move in game.legal_moves()):
            print("Captura obrigatoria!")

        # Ctrl+C e fim de entrada (EOF) encerram a sessão sem traceback.
        try:
            move = player.choose_turn(game)
        except (KeyboardInterrupt, EOFError):
            print("\nPartida interrompida.")
            return None

        # HumanPlayer retorna None quando o usuário digita q. Como já
        # verificamos o resultado, isso não representa um empate ou derrota.
        if move is None:
            print("Partida interrompida.")
            return None

        # Uma jogada completa (inclusive vários saltos) conta como um turno.
        # Game valida, altera o tabuleiro, registra a posição e passa a vez.
        if isinstance(player, AIPlayer):
            print(f"IA escolheu: {move.path} | Capturas: {move.captures}")
            if player.last_search is not None:
                stats = player.last_search
                print(f"Avaliacao: {stats.score} | Nos: {stats.nodes} | Cortes: {stats.cutoffs}")
        game.play_turn(move)
