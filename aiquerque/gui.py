"""Interface gráfica Tkinter: apresenta o jogo sem duplicar suas regras."""
import tkinter as tk
from tkinter import ttk
from queue import Queue, Empty
from threading import Thread

from . import __version__
from .ai_player import AIPlayer
from .game import Game
from .move import Move, Square

MODES = ("Humano × Humano", "Humano × IA", "IA × IA")
LEVELS = {"Fácil": "easy", "Normal": "normal", "Difícil": "hard"}
COLORS = {"white": "Brancas", "black": "Pretas"}


class MoveSelection:
    """Seleciona um caminho completo dentre as alternativas já legais.

    Não modifica o tabuleiro. Uma sequência múltipla só é aplicada ao fim.
    """
    def __init__(self, moves: list[Move]):
        self.moves = tuple(moves)
        self.path: tuple[Square, ...] = ()

    @property
    def origins(self) -> set[Square]:
        return {move.path[0] for move in self.moves}

    @property
    def destinations(self) -> set[Square]:
        if not self.path:
            return set()
        n = len(self.path)
        return {m.path[n] for m in self.moves
                if len(m.path) > n and m.path[:n] == self.path}

    def click(self, square: Square) -> Move | None:
        # Uma chegada válida tem prioridade, inclusive retorno à origem.
        if square in self.destinations:
            self.path += (square,)
            return next((m for m in self.moves if m.path == self.path), None)
        # Antes do primeiro salto, é possível trocar a peça selecionada.
        if len(self.path) <= 1 and square in self.origins:
            self.path = (square,)
        return None


def make_game(mode: str, level: str, human_color: str = "white") -> Game:
    """Cria jogadores de acordo com as opções da interface."""
    if mode not in MODES or level not in LEVELS or human_color not in COLORS:
        raise ValueError("Configuração de partida inválida.")
    difficulty = LEVELS[level]
    white = AIPlayer("white", difficulty) if mode == MODES[2] or (mode == MODES[1] and human_color == "black") else None
    black = AIPlayer("black", difficulty) if mode == MODES[2] or (mode == MODES[1] and human_color == "white") else None
    return Game(white=white, black=black)


class GameUI:
    """Coordena eventos, desenho e busca da IA em uma janela Tkinter."""
    CELL = 60
    MARGIN = 26
    BG = "#17242b"
    PANEL = "#24343b"
    LIGHT = "#e8d9b9"
    DARK = "#806249"
    ACCENT = "#83c7a0"

    def __init__(self, root: tk.Tk, game: Game | None = None):
        self.root = root
        self.root.title(f"AIquerque | v{__version__}")
        self.root.configure(bg=self.BG)
        self.root.resizable(False, False)
        self.mode = tk.StringVar(value=MODES[1])
        self.level = tk.StringVar(value="Normal")
        self.human_color = tk.StringVar(value="Brancas")
        self.status = tk.StringVar()
        self.score = tk.StringVar()
        self.metrics = tk.StringVar(value="Nenhuma busca realizada.")
        self._generation = 0  # identifica a partida para descartar buscas antigas
        self._busy = False
        self._closed = False
        self._queue = Queue()
        self._build()
        self._reset(game if game is not None else make_game(MODES[1], "Normal"))
        self.root.protocol("WM_DELETE_WINDOW", self.close)
        self.root.after(40, self._poll)

    def _build(self):
        """Monta os controles e o tabuleiro, uma única vez."""
        header = tk.Frame(self.root, bg=self.BG, padx=18, pady=12)
        header.pack(fill="x")
        tk.Label(header, text="AIquerque", font=("TkDefaultFont", 24, "bold"), bg=self.BG, fg="#ffffff").pack(side="left")
        tk.Label(header, text="DAMAS  /  BUSCA COMPETITIVA", bg=self.BG, fg=self.ACCENT).pack(side="right", pady=8)
        body = tk.Frame(self.root, bg=self.BG, padx=12, pady=4)
        body.pack()
        size = self.MARGIN * 2 + self.CELL * 8
        self.canvas = tk.Canvas(body, width=size, height=size, bg=self.BG, highlightthickness=0)
        self.canvas.pack(side="left")
        self.canvas.bind("<Button-1>", self._on_click)
        panel = tk.Frame(body, bg=self.PANEL, padx=16, pady=10, width=285)
        panel.pack(side="left", fill="y", padx=(8, 4), pady=10)
        panel.pack_propagate(False)
        def label(text):
            tk.Label(panel, text=text, bg=self.PANEL, fg="#e4edea", anchor="w").pack(fill="x", pady=(6, 2))
        label("Modo de jogo")
        ttk.Combobox(panel, textvariable=self.mode, values=MODES, state="readonly", width=21).pack(fill="x")
        label("Dificuldade da IA")
        ttk.Combobox(panel, textvariable=self.level, values=tuple(LEVELS), state="readonly").pack(fill="x")
        label("Sua cor (Humano × IA)")
        ttk.Combobox(panel, textvariable=self.human_color, values=tuple(COLORS.values()), state="readonly").pack(fill="x")
        ttk.Button(panel, text="Nova partida", command=self.new_game).pack(fill="x", pady=8)
        tk.Label(panel, textvariable=self.score, bg=self.PANEL, fg="white", justify="left", anchor="w", font=("TkDefaultFont", 11)).pack(fill="x", pady=5)
        label("Última busca da IA")
        tk.Label(panel, textvariable=self.metrics, bg=self.PANEL, fg=self.ACCENT, wraplength=245, justify="left", anchor="w").pack(fill="x")
        tk.Label(panel, text="Clique nas chegadas verdes.\nComplete o caminho da captura.\nD = dama.", bg=self.PANEL, fg="#c3d0cd", justify="left", anchor="w").pack(fill="x", pady=8)
        ttk.Button(panel, text="Sair", command=self.close).pack(fill="x", side="bottom")
        tk.Label(self.root, textvariable=self.status, bg=self.BG, fg="white", font=("TkDefaultFont", 12, "bold"), wraplength=790, pady=12).pack(fill="x")

    def new_game(self):
        """Aplica as opções atuais; descarta resultados da partida anterior."""
        color = "white" if self.human_color.get() == "Brancas" else "black"
        self._reset(make_game(self.mode.get(), self.level.get(), color))

    def _reset(self, game: Game):
        self._generation += 1
        self._busy = False
        self.game = game
        self.metrics.set("Nenhuma busca realizada.")
        self._refresh()

    def _refresh(self):
        """Consulta resultado e alternativas após cada turno completo."""
        result = self.game.result()
        self.selection = MoveSelection(self.game.legal_moves())
        self.score.set(f"Brancas: {self.game.board.count_pieces('white')}   Pretas: {self.game.board.count_pieces('black')}\nTurnos: {self.game.turn_count}\nSem captura/promoção: {self.game.quiet_turns}/40")
        self._draw()
        if result is not None:
            self.status.set("Empate!" if result == "draw" else f"Vitória das {COLORS[result].lower()}!")
        elif isinstance(self.game.current_player, AIPlayer):
            self.status.set(f"IA ({COLORS[self.game.current_player.color]}) pensando…")
            generation = self._generation
            self.root.after(120, lambda: self._start_ai(generation))
        else:
            capture = any(m.captures for m in self.selection.moves)
            self.status.set(f"Vez das {COLORS[self.game.current_player.color].lower()}" + (" — captura obrigatória" if capture else " — selecione uma peça"))

    def _draw(self):
        """Desenha o estado real e o caminho selecionado, sem mover peças."""
        self.canvas.delete("all")
        c, m = self.CELL, self.MARGIN
        human = not isinstance(self.game.current_player, AIPlayer)
        destinations = self.selection.destinations if human else set()
        for i in range(8):
            self.canvas.create_text(m+i*c+c/2, 12, text=str(i), fill="#c3d0cd")
            self.canvas.create_text(12, m+i*c+c/2, text=str(i), fill="#c3d0cd")
        for r in range(8):
            for col in range(8):
                square = (r, col)
                x, y = m+col*c, m+r*c
                fill = self.DARK if (r+col)%2 else self.LIGHT
                self.canvas.create_rectangle(x, y, x+c, y+c, fill=fill, outline=fill)
                if human and square in self.selection.path:
                    self.canvas.create_rectangle(x+2, y+2, x+c-2, y+c-2, outline=self.ACCENT, width=3)
                piece = self.game.board.get_piece(square)
                if piece is not None:
                    face = "#f7efd9" if piece.color == "white" else "#283540"
                    self.canvas.create_oval(x+8, y+9, x+c-8, y+c-7, fill="#4a3b32", outline="")
                    self.canvas.create_oval(x+8, y+5, x+c-8, y+c-11, fill=face, outline="#bda17a", width=2)
                    self.canvas.create_oval(x+15, y+12, x+c-15, y+c-18, outline="#bda17a")
                    if piece.is_king:
                        self.canvas.create_text(x+c/2, y+c/2-3, text="D", fill="#b38a35", font=("TkDefaultFont", 20, "bold"))
                    if human and square in self.selection.origins and not self.selection.path:
                        self.canvas.create_oval(x+3, y+3, x+c-3, y+c-3, outline=self.ACCENT, width=2)
                if square in destinations:
                    self.canvas.create_oval(x+c/2-8, y+c/2-8, x+c/2+8, y+c/2+8, fill=self.ACCENT, outline="#254f39", width=2)
        if human and len(self.selection.path) > 1:
            points = [v for r,col in self.selection.path for v in (m+col*c+c/2, m+r*c+c/2)]
            self.canvas.create_line(*points, fill=self.ACCENT, width=3, dash=(5, 3))

    def _on_click(self, event):
        r = (event.y-self.MARGIN)//self.CELL
        c = (event.x-self.MARGIN)//self.CELL
        if 0 <= r < 8 and 0 <= c < 8:
            self.select_square((r,c))

    def select_square(self, square: Square):
        """Ignora cliques na vez da IA e aplica somente uma jogada completa."""
        if self._busy or self.game.result() is not None or isinstance(self.game.current_player, AIPlayer):
            return
        move = self.selection.click(square)
        if move is not None:
            self.game.play_turn(move)
            self._refresh()
        else:
            self._draw()
            if self.selection.path:
                self.status.set("Selecione a próxima chegada verde." if len(self.selection.path)>1 else "Selecione uma chegada verde.")

    def _start_ai(self, generation: int):
        """Busca em cópia independente; a thread não acessa widgets Tk."""
        if self._closed or generation != self._generation or self._busy or self.game.result() is not None:
            return
        player = self.game.current_player
        if not isinstance(player, AIPlayer):
            return
        snapshot = self.game.copy()
        self._busy = True
        def search():
            try:
                move = player.choose_turn(snapshot)
                self._queue.put((generation, move, player.last_search, None))
            except Exception as error:
                self._queue.put((generation, None, None, str(error)))
        Thread(target=search, daemon=True).start()

    def _poll(self):
        """Recebe a resposta da IA no thread principal; ignora buscas antigas."""
        if self._closed:
            return
        try:
            while True:
                generation, move, metrics, error = self._queue.get_nowait()
                if generation != self._generation:
                    continue
                self._busy = False
                if error or move is None:
                    self.status.set(f"Busca interrompida: {error or 'sem jogada'}. Inicie nova partida.")
                    continue
                if metrics is None:
                    self.metrics.set("Escolha aleatória (nível fácil).")
                else:
                    self.metrics.set(f"Avaliação: {metrics.score:+d}\nNós: {metrics.nodes} | Cortes: {metrics.cutoffs}")
                try:
                    self.game.play_turn(move)
                except ValueError as error:
                    self.status.set(f"Jogada da IA rejeitada: {error}")
                    continue
                self._refresh()
        except Empty:
            pass
        self.root.after(40, self._poll)

    def close(self):
        """Fecha a janela; buscas em andamento não acessam mais a interface."""
        self._closed = True
        self._generation += 1
        self.root.destroy()


def run_gui():
    """Abre a janela principal; o terminal continua disponível separadamente."""
    root = tk.Tk()
    GameUI(root)
    root.mainloop()
