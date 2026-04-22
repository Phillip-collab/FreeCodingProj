from importlib.resources import path
import random
import matplotlib.pyplot as plt

class TSPGrid:
    def __init__(self, rows=2, cols=5, start=(0,0)):
        self.rows = rows
        self.cols = cols
        self.start = start
        # All nodes in the grid
        self.grid = [(r, c) for r in range(rows) for c in range(cols)]
        # Subset of nodes that must be visited
        self.required_nodes = set()
        # Ensure start is always required
        self.required_nodes.add(start)

    # --- Node management ---
    def mark_required_nodes(self, nodes):
        """Specify which nodes must be visited"""
        for node in nodes:
            if node in self.grid:
                self.required_nodes.add(node)

    # --- Distance calculation ---
    @staticmethod
    def manhattan(a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def path_length(self, path):
        """Compute total Manhattan distance of a path"""
        total = 0
        for i in range(len(path) - 1):
            total += self.manhattan(path[i], path[i+1])
        return total

    # --- Random problem generator ---
    def random_required_nodes(self, min_k=3, max_k=None):
        if max_k is None:
            max_k = len(self.grid)

        k = random.randint(min_k, max_k)
        self.required_nodes = set(random.sample(self.grid, k))
        self.required_nodes.add(self.start)

    # --- Visualization ---
    def plot_path(self, path, title="TSP Path"):

        plt.figure(figsize=(self.cols, self.rows))

        # Build continuous Manhattan path (node-to-node)
        x_coords = []
        y_coords = []

        for i in range(len(path) - 1):
            r1, c1 = path[i]
            r2, c2 = path[i+1]

            if i == 0:
                x_coords.append(c1)
                y_coords.append(r1)

            # horizontal move
            x_coords.append(c2)
            y_coords.append(r1)

            # vertical move
            x_coords.append(c2)
            y_coords.append(r2)

        # Path
        plt.plot(x_coords, y_coords, color='blue', marker='o', label="Path", zorder=1)

        # Required nodes (ordered)
        required_ordered = [node for node in path if node in self.required_nodes]
        for idx, (r, c) in enumerate(required_ordered, start=1):
            plt.scatter(c, r, color='red', s=120, marker='s', edgecolors='black', zorder=2)
            plt.text(c + 0.1, r + 0.1, str(idx), fontsize=10, zorder=3)

        # Start node
        plt.scatter(self.start[1], self.start[0],
                    marker='*', s=200, color='green',
                    label="Start", zorder=4)

        # ✅ End node
        end = path[-1]
        plt.scatter(end[1], end[0],
                    marker='X', s=200, color='purple',
                    label="End", zorder=5)

        # Grid
        plt.xticks(range(self.cols))
        plt.yticks(range(self.rows))
        plt.grid(True)
        plt.gca().invert_yaxis()
        plt.gca().set_aspect('equal', adjustable='box')  # keeps grid square

        # ✅ Title with all info
        plt.title(
            f"{title} | Grid: {self.rows}x{self.cols} | "
            f"Required: {len(self.required_nodes)} | "
            f"Length: {self.path_length(path)}"
        )

        plt.legend()

        plt.savefig(f"{title}.png")
        plt.close()