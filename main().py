from TSP import TSPGrid
from algorithms import*
from experiments import plot_average_results, run_experiments, plot_results


def main():
    # Create a 2×n grid
    num_trials = 150
    rows = 2
    cols = 30

    results = run_experiments(num_trials, rows, cols, min_k=1, max_k=cols*rows)

    plot_results(results, rows, cols, num_trials)
    plot_average_results(results, rows, cols, num_trials)


def one_experiment():
    grid = TSPGrid(rows=15, cols=15, start=(6, 6))
    grid.random_required_nodes(min_k=40, max_k=60)

    # Run algorithm
    path = nearest_neighbor(grid)

    # Print results
    print("Path:", path)
    print("Length:", grid.path_length(path))

    # Plot
    grid.plot_path(path, title="Nearest Neighbor")

    path = snake_algorithm(grid)

    # Print results
    print("Path:", path)
    print("Length:", grid.path_length(path))

    # Plot
    grid.plot_path(path, title="Snake Algorithm")

    # path = furthest_node(grid)

    # # Print results
    # print("Path:", path)
    # print("Length:", grid.path_length(path))

    # # Plot
    # grid.plot_path(path, title="Furthest Node")

    # path = random_algorithm(grid)

    # # Print results
    # print("Path:", path)
    # print("Length:", grid.path_length(path))

    # # Plot
    # grid.plot_path(path, title="Random Algorithm")

    path = optrandom(grid)
    print("Path:", path)
    print("Length optrandom:", grid.path_length(path))
    grid.plot_path(path, title="Optrandom Algorithm")

    path = optnearest(grid)
    print("Path:", path)
    print("Length optnearest:", grid.path_length(path))
    grid.plot_path(path, title="Optnearest Algorithm")

    path = optsnake(grid)
    print("Path:", path)
    print("Length optsnake:", grid.path_length(path))
    grid.plot_path(path, title="Optsnake Algorithm")

def compare_random():
    grid = TSPGrid(rows=15, cols=15, start=(6, 6))
    grid.random_required_nodes(min_k=40, max_k=60)

    path = optrandom(grid)
    print("Path:", path)
    print("Length optrandom:", grid.path_length(path))
    grid.plot_path(path, title="Optrandom Algorithm")

    path = costly_relocation_full(random_algorithm(grid), grid, top_k=5, max_iters=50)
    print("Path after costly relocation:", path)
    print("Length after costly relocation:", grid.path_length(path))
    grid.plot_path(path, title="Costly Relocation Full")

    path = costly_relocation_full(optrandom(grid), grid, top_k=5, max_iters=50)
    print("Path after costly relocation optrand:", path)
    print("Length after costly relocation optrand:", grid.path_length(path))
    grid.plot_path(path, title="Costly Relocation Optrand")

def compare_nearest():
    grid = TSPGrid(rows=15, cols=15, start=(6, 6))
    grid.random_required_nodes(min_k=40, max_k=60)

    path = optnearest(grid)
    print("Path optnearest:", path)
    print("Length optnearest:", grid.path_length(path))
    grid.plot_path(path, title="optnearest")

    path = costly_relocation_full(nearest_neighbor(grid), grid, top_k=5, max_iters=50)
    print("Path costnearest:", path)
    print("length costnearest", grid.path_length(path))
    grid.plot_path(path, title="Costnearest")

    path = costly_relocation_full(optnearest(grid), grid, top_k=5, max_iters=50)
    print("Path after costly relocation optnearest:", path) 
    print("Length after costly relocation optnearest:", grid.path_length(path))
    grid.plot_path(path, title="Costly Relocation optNearest") 

def compare_snake():
    grid = TSPGrid(rows=15, cols=15, start=(6, 6))
    grid.random_required_nodes(min_k=40, max_k=60)

    path = optsnake(grid)
    print("Path optsnake:", path)
    print("Length optsnake:", grid.path_length(path))
    grid.plot_path(path, title="OptSnake")

    path = costly_relocation_full(snake_algorithm(grid), grid, top_k=5, max_iters=50)
    print("Path after costly relocation CostSnake:", path)
    print("Length after costly relocation CostSnake:", grid.path_length(path))
    grid.plot_path(path, title="CostSnake")

    path = costly_relocation_full(optsnake(grid), grid, top_k=5, max_iters=50)
    print("costoptsnake:", path)
    print("costoptsnake", grid.path_length(path))
    grid.plot_path(path, title="CostOptSnake")

def compare_finalopt():
    grid = TSPGrid(rows=15, cols=15, start=(0, 0))
    grid.random_required_nodes(min_k=40, max_k=60)

    path = finalopt(snake_algorithm(grid), grid)
    print("Path finaloptsnake:", path)
    print("Length finaloptsnake:", grid.path_length(path))
    grid.plot_path(path, title="FinalOptsnake")

    path = finalopt(nearest_neighbor(grid), grid)
    print("Path finaloptnearest:", path)
    print("Length finaloptnearest:", grid.path_length(path))
    grid.plot_path(path, title="FinalOptnearest")

    path = finalopt(random_algorithm(grid), grid)
    print("Path finaloptrandom:", path)
    print("Length finaloptrandom:", grid.path_length(path))
    grid.plot_path(path, title="FinalOptrandom")

if __name__ == "__main__":
    #main()
    #one_experiment()
    # compare_random()
    # compare_nearest()
    # compare_snake()
    compare_finalopt()