import random
from TSP import TSPGrid

def nearest_neighbor(problem):
    current = problem.start
    unvisited = set(problem.required_nodes)
    unvisited.remove(current)

    path = [current]

    while unvisited:
        next_node = min(
            unvisited,
            key=lambda p: problem.manhattan(current, p)
        )
        path.append(next_node)
        unvisited.remove(next_node)
        current = next_node

    return path

def snake_algorithm(grid):
    start = grid.start
    required = set(grid.required_nodes)

    if not required:
        return [start]

    rows, cols = grid.rows, grid.cols

    path = [start]
    visited_required = set()

    # ---------------------------
    # Helper: snake order for a row
    # ---------------------------
    def row_order(r, left_to_right=True):
        if left_to_right:
            return [(r, c) for c in range(cols)]
        else:
            return [(r, c) for c in reversed(range(cols))]

    # ---------------------------
    # STEP 1: go downward from start
    # ---------------------------
    start_row = start[0]

    for r in range(start_row, rows):
        left_to_right = (r % 2 == 0)
        for node in row_order(r, left_to_right):
            if node in required and node not in visited_required:
                path.append(node)
                visited_required.add(node)

    # ---------------------------
    # STEP 2: find closest row ABOVE with remaining nodes
    # ---------------------------
    remaining = required - visited_required
    if not remaining:
        return path

    rows_with_remaining = sorted(set(r for r, c in remaining))
    closest_row = max(r for r in rows_with_remaining if r < rows - 1)

    # ---------------------------
    # STEP 3: jump there
    # ---------------------------
    current = path[-1]
    target_nodes = [(closest_row, c) for c in range(cols)]
    jump_target = min(target_nodes, key=lambda p: grid.manhattan(current, p))

    path.append(jump_target)

    # ---------------------------
    # STEP 4: snake upward
    # ---------------------------
    for r in reversed(range(0, closest_row + 1)):
        left_to_right = (r % 2 == 0)
        for node in row_order(r, left_to_right):
            if node in required and node not in visited_required:
                path.append(node)
                visited_required.add(node)

    return path

def furthest_node(problem):
    current = problem.start
    unvisited = set(problem.required_nodes)
    unvisited.remove(current)

    path = [current]

    while unvisited:
        next_node = max(
            unvisited,
            key=lambda p: problem.manhattan(current, p)
        )
        path.append(next_node)
        unvisited.remove(next_node)
        current = next_node

    return path

def random_algorithm(grid):
    required = set(grid.required_nodes)
    current = grid.start

    path = [current]

    # Remove start if it's in required
    if current in required:
        required.remove(current)

    while required:
        next_node = random.choice(list(required))
        path.append(next_node)
        required.remove(next_node)
        current = next_node

    return path

def two_opt(path, grid):
    improved = True
    while improved:
        improved = False
        for i in range(1, len(path) - 2):
            for j in range(i + 1, len(path) - 1):
                d1 = grid.manhattan(path[i - 1], path[i]) + grid.manhattan(path[j], path[j + 1])
                d2 = grid.manhattan(path[i - 1], path[j]) + grid.manhattan(path[i], path[j + 1])

                if d2 < d1:
                    path[i:j + 1] = reversed(path[i:j + 1])
                    improved = True
    return path

def optsnake(grid):
    path = snake_algorithm(grid)
    return two_opt(path, grid)

def optnearest(grid):
    path = nearest_neighbor(grid)
    return two_opt(path, grid)

def optrandom(grid):
    path = random_algorithm(grid)
    return two_opt(path, grid)

def costly_relocation_full(path, grid, top_k=5, max_iters=50):
    """
    Full relocation-based local search using:
    - worst-node prioritization (top-k)
    - full insertion search
    - greedy best-improvement
    - iterative refinement
    """

    if len(path) <= 3:
        return path

    def node_cost(i):
        prev = path[i - 1]
        node = path[i]
        nxt = path[i + 1]

        return (
            grid.manhattan(prev, node)
            + grid.manhattan(node, nxt)
            - grid.manhattan(prev, nxt)
        )

    for _ in range(max_iters):

        best_gain = 0
        best_move = None

        # -----------------------------------
        # Step 1: compute all node costs
        # -----------------------------------
        costs = []

        for i in range(1, len(path) - 1):  # don't move start
            costs.append((node_cost(i), i))

        # take top-k worst nodes
        costs.sort(reverse=True)
        candidates = [i for _, i in costs[:top_k]]

        # -----------------------------------
        # Step 2: evaluate relocations
        # -----------------------------------
        for i in candidates:
            node = path[i]

            prev = path[i - 1]
            nxt = path[i + 1]

            # cost of removing node from current position
            removed_cost = (
                grid.manhattan(prev, node)
                + grid.manhattan(node, nxt)
                - grid.manhattan(prev, nxt)
            )

            reduced = path[:i] + path[i + 1:]

            # try inserting everywhere
            for j in range(1, len(reduced)):
                a = reduced[j - 1]
                b = reduced[j]

                insert_cost = (
                    grid.manhattan(a, node)
                    + grid.manhattan(node, b)
                    - grid.manhattan(a, b)
                )

                gain = removed_cost - insert_cost

                if gain > best_gain:
                    best_gain = gain
                    best_move = (i, j)

        # -----------------------------------
        # Step 3: apply best move or stop
        # -----------------------------------
        if best_move is None:
            break

        i, j = best_move
        node = path[i]

        reduced = path[:i] + path[i + 1:]
        path = reduced[:j] + [node] + reduced[j:]

    return path

def finalopt(path, grid):
    improvement = True
    len_path = grid.path_length(path)
    while improvement:
        improvement = False
        path=two_opt(path, grid)
        path=costly_relocation_full(path, grid, top_k=len(grid.required_nodes)-1, max_iters=50)
        new_len = grid.path_length(path)
        if new_len < len_path:
            improvement = True
            len_path = new_len
    return path