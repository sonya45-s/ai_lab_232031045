import heapq
from typing import Dict, List, Tuple, Optional


# Graph & Heuristic (Change to test)

GRAPH: Dict[str, List[Tuple[str, int]]] = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('D', 3)],
    'D': [('F', 1)],
    'E': [('F', 2)],
    'F': []
}

# Heuristic: estimated cost to goal 'F' (must be admissible for A*)
HEURISTIC: Dict[str, int] = {
    'A': 6,
    'B': 4,
    'C': 3,
    'D': 1,
    'E': 2,
    'F': 0
}

START = 'A'
GOAL  = 'F'



# 1. Greedy Best-First Search

def greedy_bfs() -> Tuple[Optional[List[str]], int]:
    """
    Expands node with lowest h(n) only.
    May not find optimal path.
    """
    pq = [(HEURISTIC[START], 0, START, [START])]  # (h, cost, node, path)
    visited = set()

    while pq:
        _, cost, node, path = heapq.heappop(pq)
        if node in visited:
            continue
        visited.add(node)

        if node == GOAL:
            return path, cost

        for neighbor, edge_cost in GRAPH.get(node, []):
            if neighbor not in visited:
                h = HEURISTIC[neighbor]
                new_cost = cost + edge_cost
                heapq.heappush(pq, (h, new_cost, neighbor, path + [neighbor]))

    return None, -1



# 2. A* Search

def a_star() -> Tuple[Optional[List[str]], int]:
    """
    Uses f(n) = g(n) + h(n) → guaranteed optimal if h is admissible.
    """
    pq = [(HEURISTIC[START], 0, START, [START])]  # (f, g, node, path)
    visited = set()
    g_score = {START: 0}

    while pq:
        f, g, node, path = heapq.heappop(pq)
        if node in visited:
            continue
        visited.add(node)

        if node == GOAL:
            return path, g

        for neighbor, edge_cost in GRAPH.get(node, []):
            tentative_g = g + edge_cost
            if neighbor in visited and tentative_g >= g_score.get(neighbor, float('inf')):
                continue
            if tentative_g < g_score.get(neighbor, float('inf')):
                g_score[neighbor] = tentative_g
                f_new = tentative_g + HEURISTIC[neighbor]
                heapq.heappush(pq, (f_new, tentative_g, neighbor, path + [neighbor]))

    return None, -1



# 3. Hill Climbing (Steepest Ascent)

def hill_climbing() -> Tuple[Optional[List[str]], int]:
    """
    Local search: always move to neighbor with lowest h(n).
    Can get stuck in local minima.
    """
    current = START
    path = [current]
    cost = 0
    visited = set()

    while current != GOAL:
        visited.add(current)
        neighbors = [(n, c, HEURISTIC[n]) for n, c in GRAPH.get(current, []) if n not in visited]
        if not neighbors:
            return None, -1  # stuck

        # Choose neighbor with lowest heuristic
        next_node, edge_cost, _ = min(neighbors, key=lambda x: x[2])
        cost += edge_cost
        current = next_node
        path.append(current)

        # If heuristic didn't improve → local minimum
        if HEURISTIC[current] >= HEURISTIC[path[-2]]:
            return None, -1

    return path, cost



# Main Demo

if __name__ == "__main__":
    print(f"Start: {START} → Goal: {GOAL}")
    print(f"Heuristic: {HEURISTIC}\n")

    results = [
        ("Greedy BFS", greedy_bfs()),
        ("A* Search ", a_star()),
        ("Hill Climb", hill_climbing()),
    ]

    for name, (path, cost) in results:
        if path:
            print(f"{name}: {' → '.join(path)} (cost: {cost})")
        else:
            print(f"{name}: No path found (or stuck)")
