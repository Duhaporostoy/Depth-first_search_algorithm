import random
import tkinter as tk

# ──────────────────────────────────────────────
#  Maze generation  (Randomized DFS)
# ──────────────────────────────────────────────

def generate_maze(rows: int, cols: int):
    """
    Returns a dict  walls[(r,c)] = {N, S, E, W}  where True means wall present.
    Also returns visited set (all cells, since the maze is fully connected).
    """
    # Every cell starts fully walled
    walls = {
        (r, c): {"N": True, "S": True, "E": True, "W": True}
        for r in range(rows)
        for c in range(cols)
    }

    visited = set()

    def neighbours(r, c):
        result = []
        if r > 0:        result.append((r - 1, c, "N", "S"))
        if r < rows - 1: result.append((r + 1, c, "S", "N"))
        if c > 0:        result.append((r, c - 1, "W", "E"))
        if c < cols - 1: result.append((r, c + 1, "E", "W"))
        return result

    def dfs(r, c):
        visited.add((r, c))
        nbrs = neighbours(r, c)
        random.shuffle(nbrs)
        for nr, nc, wall_from, wall_to in nbrs:
            if (nr, nc) not in visited:
                # Remove wall between (r,c) and (nr,nc)
                walls[(r,  c )][wall_from] = False
                walls[(nr, nc)][wall_to  ] = False
                dfs(nr, nc)

    # Use iterative DFS to avoid Python recursion limit on large mazes
    def dfs_iterative(start_r, start_c):
        stack = [(start_r, start_c)]
        visited.add((start_r, start_c))
        while stack:
            r, c = stack[-1]
            unvisited_nbrs = [(nr, nc, wf, wt)
                              for nr, nc, wf, wt in neighbours(r, c)
                              if (nr, nc) not in visited]
            if unvisited_nbrs:
                nr, nc, wf, wt = random.choice(unvisited_nbrs)
                walls[(r,  c )][wf] = False
                walls[(nr, nc)][wt] = False
                visited.add((nr, nc))
                stack.append((nr, nc))
            else:
                stack.pop()

    dfs_iterative(0, 0)
    return walls


# ──────────────────────────────────────────────
#  Tkinter visualisation
# ──────────────────────────────────────────────

CELL  = 30          # pixels per cell
PAD   = 20          # canvas padding
ROWS  = 20
COLS  = 25

BG_COLOR    = "#1e1e2e"
WALL_COLOR  = "#cdd6f4"
START_COLOR = "#a6e3a1"
END_COLOR   = "#f38ba8"


def draw_maze(canvas, walls, rows, cols, cell=CELL, pad=PAD):
    canvas.delete("all")

    # Background
    canvas.configure(bg=BG_COLOR)

    def x(c): return pad + c * cell
    def y(r): return pad + r * cell

    # Start / End markers
    canvas.create_rectangle(x(0), y(0), x(1), y(1),
                             fill=START_COLOR, outline="")
    canvas.create_rectangle(x(cols-1), y(rows-1), x(cols), y(rows),
                             fill=END_COLOR, outline="")

    # Draw walls
    for (r, c), w in walls.items():
        lw = 2
        if w["N"]:
            canvas.create_line(x(c), y(r), x(c+1), y(r),
                                fill=WALL_COLOR, width=lw)
        if w["S"]:
            canvas.create_line(x(c), y(r+1), x(c+1), y(r+1),
                                fill=WALL_COLOR, width=lw)
        if w["W"]:
            canvas.create_line(x(c), y(r), x(c), y(r+1),
                                fill=WALL_COLOR, width=lw)
        if w["E"]:
            canvas.create_line(x(c+1), y(r), x(c+1), y(r+1),
                                fill=WALL_COLOR, width=lw)

    # Labels
    canvas.create_text(x(0)+cell//2, y(0)+cell//2,
                       text="S", fill="#1e1e2e", font=("Arial", 10, "bold"))
    canvas.create_text(x(cols-1)+cell//2, y(rows-1)+cell//2,
                       text="E", fill="#1e1e2e", font=("Arial", 10, "bold"))


def main():
    root = tk.Tk()
    root.title("Maze Generator — Randomized DFS")
    root.configure(bg=BG_COLOR)
    root.resizable(False, False)

    canvas_w = COLS * CELL + 2 * PAD
    canvas_h = ROWS * CELL + 2 * PAD

    canvas = tk.Canvas(root, width=canvas_w, height=canvas_h, bg=BG_COLOR,
                        highlightthickness=0)
    canvas.pack(padx=10, pady=10)

    def new_maze():
        walls = generate_maze(ROWS, COLS)
        draw_maze(canvas, walls, ROWS, COLS)

    btn_frame = tk.Frame(root, bg=BG_COLOR)
    btn_frame.pack(pady=(0, 10))

    btn = tk.Button(
        btn_frame, text="🔀  New Maze",
        command=new_maze,
        bg="#313244", fg=WALL_COLOR,
        activebackground="#45475a", activeforeground=WALL_COLOR,
        relief="flat", padx=16, pady=6,
        font=("Arial", 11, "bold"), cursor="hand2"
    )
    btn.pack()

    info = tk.Label(
        root,
        text=f"Grid: {ROWS}×{COLS}   |   🟢 Start   🔴 End",
        bg=BG_COLOR, fg="#6c7086",
        font=("Arial", 9)
    )
    info.pack(pady=(0, 8))

    new_maze()          # draw on startup
    root.mainloop()


if __name__ == "__main__":
    main()