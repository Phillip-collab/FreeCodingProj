import matplotlib.pyplot as plt
from collections import defaultdict

from TSP import TSPGrid
from algorithms import*


# ---------------------------
# Run experiments
# ---------------------------
def run_experiments(num_trials=100, rows=2, cols=10, min_k=3, max_k=10):
    results = []

    for _ in range(num_trials):
        grid = TSPGrid(rows=rows, cols=cols, start=(0, 0))
        grid.random_required_nodes(min_k=min_k, max_k=max_k)

        k = len(grid.required_nodes)

        # Run your algorithms
        p_optrandom = optrandom(grid)
        p_nn = nearest_neighbor(grid)
        p_onn = optnearest(grid)
        p_snake = snake_algorithm(grid)
        p_optsnake = optsnake(grid)

        # Store results
        results.append(("optrandom", k, grid.path_length(p_optrandom)))
        results.append(("nearest", k, grid.path_length(p_nn)))
        results.append(("optnearest", k, grid.path_length(p_onn)))
        results.append(("snake", k, grid.path_length(p_snake)))
        results.append(("optsnake", k, grid.path_length(p_optsnake)))

    return results


# ---------------------------
# Scatter plot
# ---------------------------
def plot_average_results(results, rows, cols, num_trials):
    colors = {
        "optrandom": "red",
        "nearest": "blue",
        "optnearest": "purple",
        "snake": "green",
        "optsnake" : "yellow"
    }

    from collections import defaultdict
    grouped = defaultdict(list)

    for name, k, length in results:
        grouped[(name, k)].append(length)

    plt.figure(figsize=(8, 6))

    for algo in colors:
        xs = sorted(set(k for (name, k) in grouped if name == algo))
        ys = []

        for k in xs:
            lengths = grouped[(algo, k)]
            avg = sum(lengths) / len(lengths)
            ys.append(avg)

        plt.plot(xs, ys, color=colors[algo], label=f"{algo} (avg)")

    plt.xlabel("Number of Required Nodes")
    plt.ylabel("Average Path Length")

    # 👇 Improved title
    plt.title(f"Average Performance ({rows}x{cols} grid, {num_trials} trials)")

    plt.legend()
    plt.grid(True)

    plt.show()


# ---------------------------
def plot_results(results, rows, cols, num_trials):
    colors = {
        "optrandom": "red",
        "nearest": "blue",
        "optnearest": "purple",
        "snake": "green",
        "optsnake" : "yellow"
    }

    plt.figure(figsize=(8, 6))

    for algo in colors:
        xs = [k for (name, k, length) in results if name == algo]
        ys = [length for (name, k, length) in results if name == algo]

        plt.scatter(xs, ys, color=colors[algo], label=algo, alpha=0.6)

    plt.xlabel("Number of Required Nodes")
    plt.ylabel("Path Length")

    # 👇 Improved title
    plt.title(f"TSP Comparison ({rows}x{cols} grid, {num_trials} trials)")

    plt.legend()
    plt.grid(True)

    plt.show()