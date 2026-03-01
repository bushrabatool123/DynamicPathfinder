import tkinter as tk
import time
import random
import math
import heapq

CELL_SIZE = 25


class PathFindingApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Dynamic Pathfinding Agent")
        self.root.resizable(False, False)
        self.root.configure(bg="#f2f2f2")

        self.rows = 20
        self.cols = 20

        self.start = (0, 0)
        self.goal = (19, 19)

        self.obstacles = set()
        self.nodes_visited = 0

        self.create_ui()
        self.create_grid()



    def create_ui(self):

        main_frame = tk.Frame(self.root, padx=10, pady=10, bg="#f2f2f2")
        main_frame.pack()


        control_frame = tk.LabelFrame(
            main_frame,
            text="Controls",
            padx=10,
            pady=10,
            font=("Arial", 10, "bold"),
            bg="#f2f2f2"
        )
        control_frame.pack(fill="x", pady=5)

        row1 = tk.Frame(control_frame, bg="#f2f2f2")
        row1.pack(pady=5)

        tk.Button(row1, text="Run", width=10,
                  bg="#4CAF50", fg="white",
                  command=self.run_search).pack(side=tk.LEFT, padx=5)

        tk.Button(row1, text="Random Maze", width=12,
                  bg="#2196F3", fg="white",
                  command=self.generate_random).pack(side=tk.LEFT, padx=5)

        tk.Button(row1, text="Clear Maze", width=12,
                  bg="#FF9800", fg="white",
                  command=self.clear_maze).pack(side=tk.LEFT, padx=5)

        tk.Button(row1, text="Reset", width=10,
                  bg="#f44336", fg="white",
                  command=self.reset_grid).pack(side=tk.LEFT, padx=5)

        # Row 2 Options
        row2 = tk.Frame(control_frame, bg="#f2f2f2")
        row2.pack(pady=5)

        tk.Label(row2, text="Algorithm:", bg="#f2f2f2").pack(side=tk.LEFT, padx=5)

        self.algo_var = tk.StringVar(value="A*")
        tk.OptionMenu(row2, self.algo_var, "A*", "GBFS").pack(side=tk.LEFT)

        tk.Label(row2, text="Heuristic:", bg="#f2f2f2").pack(side=tk.LEFT, padx=10)

        self.heur_var = tk.StringVar(value="Manhattan")
        tk.OptionMenu(row2, self.heur_var,
                      "Manhattan", "Euclidean").pack(side=tk.LEFT)

        # Metrics Display
        self.metrics_label = tk.Label(
            main_frame,
            text="Nodes: 0 | Cost: 0 | Time: 0ms",
            font=("Consolas", 11),
            bg="#f2f2f2",
            fg="#333"
        )
        self.metrics_label.pack(pady=8)


    def create_grid(self):

        self.canvas = tk.Canvas(
            self.root,
            width=self.cols * CELL_SIZE,
            height=self.rows * CELL_SIZE,
            bg="white",
            highlightthickness=1
        )

        self.canvas.pack(pady=10)

        self.canvas.bind("<Button-1>", self.toggle_obstacle)

        self.grid = []

        for r in range(self.rows):
            row = []
            for c in range(self.cols):

                x1 = c * CELL_SIZE
                y1 = r * CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE

                rect = self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill="white",
                    outline="#ddd"
                )
                row.append(rect)

            self.grid.append(row)

        self.draw_special_nodes()

    def draw_special_nodes(self):
        self.color_cell(self.start, "blue")
        self.color_cell(self.goal, "purple")


    def color_cell(self, pos, color):
        r, c = pos
        self.canvas.itemconfig(self.grid[r][c], fill=color)

    def toggle_obstacle(self, event):

        c = event.x // CELL_SIZE
        r = event.y // CELL_SIZE

        if 0 <= r < self.rows and 0 <= c < self.cols:

            if (r, c) in [self.start, self.goal]:
                return

            if (r, c) in self.obstacles:
                self.obstacles.remove((r, c))
                self.color_cell((r, c), "white")
            else:
                self.obstacles.add((r, c))
                self.color_cell((r, c), "black")

 

    def generate_random(self):

        self.clear_maze()

        density = 0.3

        for r in range(self.rows):
            for c in range(self.cols):
                if random.random() < density:
                    if (r, c) not in [self.start, self.goal]:
                        self.obstacles.add((r, c))
                        self.color_cell((r, c), "black")

    def clear_maze(self):

        self.obstacles.clear()

        for r in range(self.rows):
            for c in range(self.cols):
                self.color_cell((r, c), "white")

        self.draw_special_nodes()

    def reset_grid(self):
        self.clear_maze()
        self.metrics_label.config(text="Nodes: 0 | Cost: 0 | Time: 0ms")


    def heuristic(self, a, b):

        if self.heur_var.get() == "Manhattan":
            return abs(a[0] - b[0]) + abs(a[1] - b[1])
        else:
            return math.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)

    def run_search(self):

        self.clear_maze_visuals()
        self.nodes_visited = 0

        start_time = time.time()

        if self.algo_var.get() == "A*":
            path = self.a_star()
        else:
            path = self.gbfs()

        end_time = time.time()

        if path:
            for node in path:
                if node not in [self.start, self.goal]:
                    self.color_cell(node, "green")

        cost = len(path) if path else 0
        time_taken = int((end_time - start_time) * 1000)

        self.metrics_label.config(
            text=f"Nodes: {self.nodes_visited} | Cost: {cost} | Time: {time_taken}ms"
        )

    def clear_maze_visuals(self):

        for r in range(self.rows):
            for c in range(self.cols):
                if (r, c) not in self.obstacles:
                    self.color_cell((r, c), "white")

        self.draw_special_nodes()

    def a_star(self):

        open_list = []
        heapq.heappush(open_list, (0, self.start))

        g_cost = {self.start: 0}
        parent = {}
        visited = set()

        while open_list:

            _, current = heapq.heappop(open_list)

            if current in visited:
                continue

            visited.add(current)
            self.color_cell(current, "red")
            self.root.update_idletasks()
            self.nodes_visited += 1

            if current == self.goal:
                return self.reconstruct_path(parent)

            for neighbor in self.get_neighbors(current):

                tentative_g = g_cost[current] + 1

                if neighbor not in g_cost or tentative_g < g_cost[neighbor]:

                    g_cost[neighbor] = tentative_g
                    f = tentative_g + self.heuristic(neighbor, self.goal)
                    heapq.heappush(open_list, (f, neighbor))
                    parent[neighbor] = current

        return None



    def gbfs(self):

        open_list = []
        heapq.heappush(open_list,
                       (self.heuristic(self.start, self.goal), self.start))

        parent = {}
        visited = set()

        while open_list:

            _, current = heapq.heappop(open_list)

            if current in visited:
                continue

            visited.add(current)
            self.color_cell(current, "yellow")
            self.root.update_idletasks()
            self.nodes_visited += 1

            if current == self.goal:
                return self.reconstruct_path(parent)

            for neighbor in self.get_neighbors(current):

                if neighbor not in visited:
                    f = self.heuristic(neighbor, self.goal)
                    heapq.heappush(open_list, (f, neighbor))
                    parent[neighbor] = current

        return None

  
    def get_neighbors(self, node):

        r, c = node
        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        result = []

        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            if 0 <= nr < self.rows and 0 <= nc < self.cols:
                if (nr, nc) not in self.obstacles:
                    result.append((nr, nc))

        return result

    def reconstruct_path(self, parent):

        path = []
        current = self.goal

        while current in parent:
            path.append(current)
            current = parent[current]

        path.append(self.start)
        path.reverse()

        return path



root = tk.Tk()
app = PathFindingApp(root)
root.mainloop()