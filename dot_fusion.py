
import tkinter as tk

ROWS, COLS, SIZE = 8, 6, 72

COLORS = [
    "#e53935",
    "#1e88e5",
    "#43a047",
    "#fdd835",
    "#8e24aa",
    "#fb8c00"
]

NAMES = ["Red", "Blue", "Green", "Yellow", "Purple", "Orange"]

BG = "#f6f4ef"
CELL = "#ebe8e0"


class DotFusion(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title("Dot Fusion")
        self.configure(bg=BG)
        self.resizable(False, False)

        self.players = 2
        self.cells = []
        self.cur = 0
        self.played = []
        self.busy = False
        self.done = False

        self.build_setup()
        self.build_game()
        self.show_setup()

    # ---------- SETUP SCREEN ----------

    def build_setup(self):

        f = self.setup_frame = tk.Frame(
            self, bg=BG, padx=30, pady=30
        )

        tk.Label(
            f,
            text="Dot Fusion",
            font=("Helvetica", 26, "bold"),
            bg=BG
        ).pack()

        tk.Label(
            f,
            text="How many players?",
            font=("Helvetica", 14),
            bg=BG
        ).pack(pady=(14, 6))

        row = tk.Frame(f, bg=BG)
        row.pack()

        self.pick_buttons = {}

        for n in range(2, 7):

            b = tk.Button(
                row,
                text=str(n),
                width=3,
                font=("Helvetica", 16, "bold"),
                command=lambda n=n: self.set_players(n)
            )

            b.pack(side="left", padx=4)

            self.pick_buttons[n] = b

        self.set_players(2)

        tk.Button(
            f,
            text="Start game",
            font=("Helvetica", 14, "bold"),
            command=self.start,
            padx=20,
            pady=6
        ).pack(pady=18)

        rules = (
            "Drop a dot on an empty square or one of your own.\n"
            "Full squares burst and spread to their neighbors,\n"
            "turning them into your color. Wipe out everyone\n"
            "else to win."
        )

        tk.Label(
            f,
            text=rules,
            bg=BG,
            fg="#6b6b76",
            font=("Helvetica", 11)
        ).pack()

    # ---------- GAME SCREEN ----------

    def build_game(self):

        f = self.game_frame = tk.Frame(
            self, bg=BG, padx=12, pady=12
        )

        top = tk.Frame(f, bg=BG)
        top.pack(fill="x", pady=(0, 8))

        self.swatch = tk.Canvas(
            top,
            width=28,
            height=28,
            bg=BG,
            highlightthickness=0
        )

        self.swatch.pack(side="left")

        self.turn_label = tk.Label(
            top,
            text="",
            font=("Helvetica", 16, "bold"),
            bg=BG
        )

        self.turn_label.pack(side="left", padx=8)

        self.canvas = tk.Canvas(
            f,
            width=COLS * SIZE,
            height=ROWS * SIZE,
            bg=CELL,
            highlightthickness=4
        )

        self.canvas.pack()

        self.canvas.bind("<Button-1>", self.on_click)

        bottom = tk.Frame(f, bg=BG)
        bottom.pack(pady=(10, 0))

        tk.Button(
            bottom,
            text="Restart",
            command=self.start,
            padx=12
        ).pack(side="left", padx=6)

        tk.Button(
            bottom,
            text="Change players",
            command=self.show_setup,
            padx=12
        ).pack(side="left", padx=6)

    # ---------- SCREEN NAVIGATION ----------

    def show_setup(self):

        self.game_frame.pack_forget()
        self.setup_frame.pack()

    def set_players(self, n):

        self.players = n

        for k, b in self.pick_buttons.items():

            b.configure(
                relief="sunken" if k == n else "raised",
                bg="#5b5bd6" if k == n else "#f0f0f0",
                fg="white" if k == n else "black"
            )

    # ---------- GAME LOGIC ----------

    def start(self):

        self.cells = [
            {"n": 0, "o": -1}
            for _ in range(ROWS * COLS)
        ]

        self.cur = 0
        self.played = [False] * self.players
        self.busy = False
        self.done = False

        self.setup_frame.pack_forget()
        self.game_frame.pack()

        self.draw()

    @staticmethod
    def crit(i):

        x, y = i % COLS, i // COLS

        return (
            4
            - (x in (0, COLS - 1))
            - (y in (0, ROWS - 1))
        )

    @staticmethod
    def neighbors(i):

        x, y = i % COLS, i // COLS

        out = []

        if x > 0:
            out.append(i - 1)

        if x < COLS - 1:
            out.append(i + 1)

        if y > 0:
            out.append(i - COLS)

        if y < ROWS - 1:
            out.append(i + COLS)

        return out

    def count(self, p):

        return sum(
            1 for c in self.cells
            if c["o"] == p
        )

    def is_out(self, p):

        return self.played[p] and self.count(p) == 0

    def winner(self):

        alive = [
            p for p in range(self.players)
            if not self.is_out(p)
        ]

        return alive[0] if len(alive) == 1 else -1

    # ---------- HANDLE PLAYER MOVE ----------

    def on_click(self, event):

        if self.busy or self.done:
            return

        x = event.x // SIZE
        y = event.y // SIZE

        if not (0 <= x < COLS and 0 <= y < ROWS):
            return

        i = y * COLS + x

        c = self.cells[i]

        if c["o"] not in (-1, self.cur):
            return

        self.busy = True

        c["o"] = self.cur
        c["n"] += 1

        self.played[self.cur] = True

        self.draw()

        self.after(150, self.resolve)

    # ---------- CHAIN REACTION ----------

    def resolve(self):

        burst = [
            i for i, c in enumerate(self.cells)
            if c["n"] >= self.crit(i)
        ]

        if not burst:
            return self.end_turn()

        for i in burst:

            c = self.cells[i]

            c["n"] -= self.crit(i)

            if c["n"] == 0:
                c["o"] = -1

            for j in self.neighbors(i):

                self.cells[j]["n"] += 1
                self.cells[j]["o"] = self.cur

        self.draw()

        w = self.winner()

        if w >= 0:
            return self.finish(w)

        self.after(260, self.resolve)

    # ---------- END TURN ----------

    def end_turn(self):

        w = self.winner()

        if w >= 0:
            return self.finish(w)

        while True:

            self.cur = (self.cur + 1) % self.players

            if not self.is_out(self.cur):
                break

        self.busy = False

        self.draw()

    # ---------- WINNER ----------

    def finish(self, w):

        self.done = True
        self.busy = False
        self.cur = w

        self.draw()

        self.turn_label.configure(
            text=f"{NAMES[w]} wins!",
            fg=COLORS[w]
        )

    # ---------- DRAWING BOARD ----------

    def draw(self):

        cv = self.canvas

        cv.delete("all")

        cv.configure(
            highlightbackground=COLORS[self.cur],
            highlightcolor=COLORS[self.cur]
        )

        # INCREASED BALL SIZE
        r = SIZE * 0.21

        for i, c in enumerate(self.cells):

            x0 = (i % COLS) * SIZE
            y0 = (i // COLS) * SIZE

            cv.create_rectangle(
                x0 + 2,
                y0 + 2,
                x0 + SIZE - 2,
                y0 + SIZE - 2,
                fill=CELL,
                outline="#d8d4c9"
            )

            n = min(c["n"], 4)

            if not n:
                continue

            cx = x0 + SIZE / 2
            cy = y0 + SIZE / 2

            # Improved spacing for larger balls
            d = r * 1.12

            offs = {
                1: [(0, 0)],

                2: [
                    (-d, 0),
                    (d, 0)
                ],

                3: [
                    (-d, -d * 0.8),
                    (d, -d * 0.8),
                    (0, d)
                ],

                4: [
                    (-d, -d),
                    (d, -d),
                    (-d, d),
                    (d, d)
                ]

            }[n]

            for dx, dy in offs:

                cv.create_oval(
                    cx + dx - r,
                    cy + dy - r,
                    cx + dx + r,
                    cy + dy + r,
                    fill=COLORS[c["o"]],
                    outline="#555555",
                    width=1
                )

        # CURRENT PLAYER INDICATOR

        self.swatch.delete("all")

        self.swatch.create_oval(
            2, 2, 26, 26,
            fill=COLORS[self.cur],
            outline=""
        )

        if not self.done:

            self.turn_label.configure(
                text=f"{NAMES[self.cur]}'s turn",
                fg="#1d1d22"
            )


if __name__ == "__main__":

    DotFusion().mainloop()
