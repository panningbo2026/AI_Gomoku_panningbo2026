import tkinter as tk
from tkinter import messagebox
from engine.game import GameState, BLACK, WHITE, EMPTY
from engine import ai

CELL_SIZE = 30
BOARD_PIXEL = 15 * CELL_SIZE

class GomokuApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gomoku - Play vs Computer")
        self.state = GameState()
        self.difficulty = "Easy"
        self.canvas = tk.Canvas(root, width=BOARD_PIXEL, height=BOARD_PIXEL, bg="#F0D9B5")
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.on_click)
        self.draw_grid()
        menubar = tk.Menu(root)
        game_menu = tk.Menu(menubar, tearoff=0)
        game_menu.add_command(label="New Game", command=self.new_game)
        game_menu.add_command(label="Undo", command=self.undo)
        diff_menu = tk.Menu(game_menu, tearoff=0)
        diff_menu.add_command(label="Easy", command=lambda: self.set_difficulty("Easy"))
        diff_menu.add_command(label="Hard", command=lambda: self.set_difficulty("Hard"))
        game_menu.add_cascade(label="Difficulty", menu=diff_menu)
        menubar.add_cascade(label="Game", menu=game_menu)
        root.config(menu=menubar)

    def draw_grid(self):
        self.canvas.delete("all")
        for i in range(16):
            x = i * CELL_SIZE
            self.canvas.create_line(x, 0, x, BOARD_PIXEL, fill="#000")
            self.canvas.create_line(0, x, BOARD_PIXEL, x, fill="#000")
        self.redraw_stones()

    def redraw_stones(self):
        for r in range(self.state.size):
            for c in range(self.state.size):
                v = self.state.board[r][c]
                if v != EMPTY:
                    self.draw_stone(r,c,v)

    def draw_stone(self, row, col, player):
        x = col * CELL_SIZE + CELL_SIZE//2
        y = row * CELL_SIZE + CELL_SIZE//2
        r = CELL_SIZE//2 - 2
        color = "black" if player == BLACK else "white"
        self.canvas.create_oval(x-r, y-r, x+r, y+r, fill=color, outline="#000")

    def on_click(self, event):
        col = event.x // CELL_SIZE
        row = event.y // CELL_SIZE
        if self.state.make_move(row, col):
            self.draw_grid()
            if self.state.status == "WIN":
                messagebox.showinfo("Game Over", "You win!" if self.state.winner == BLACK else "Computer wins")
                return
            if self.state.status == "DRAW":
                messagebox.showinfo("Game Over", "Draw")
                return
            # AI move
            self.root.after(100, self.ai_move)

    def ai_move(self):
        if self.state.status != "IN_PROGRESS":
            return
        ai_player = WHITE
        if self.difficulty == "Easy":
            mv = ai.choose_move_easy(self.state)
        else:
            mv = ai.choose_move_hard(self.state, ai_player)
        if mv:
            self.state.make_move(mv[0], mv[1])
            self.draw_grid()
            if self.state.status == "WIN":
                messagebox.showinfo("Game Over", "Computer wins" if self.state.winner == WHITE else "You win")
            elif self.state.status == "DRAW":
                messagebox.showinfo("Game Over", "Draw")

    def new_game(self):
        self.state = GameState()
        self.draw_grid()

    def undo(self):
        self.state.undo()
        self.draw_grid()

    def set_difficulty(self, level: str):
        self.difficulty = level


def main():
    root = tk.Tk()
    app = GomokuApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
