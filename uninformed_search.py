from collections import deque
import heapq
from typing import Dict, List, Tuple, Optional
GRAPH: Dict[str, List[Tuple[str, int]]] = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('D', 3)],
    'D': [('F', 1)],
    'E': [('F', 2)],
    'F': []
}

START = 'A'
GOAL  = 'F'
def reconstruct_path(parent: Dict[str, str]) -> List[str]:
    path = []
    node = GOAL
    while node is not None:
        path.append(node)
        node = parent.get(node)
    return path[::-1] if path[-1] == START else []


# 1. BFS (Breadth-First Search)

def bfs() -> Tuple[Optional[List[str]], int]:
    queue = deque([(START, 0, [START])])  # (node, cost, path)
    visited = set()

    while queue:
        node, cost, path = queue.popleft()
        if node in visited:
            continue
        visited.add(node)

        if node == GOAL:
            return path, cost

        for neighbor, edge_cost in GRAPH.get(node, []):
            if neighbor not in visited:
                queue.append((neighbor, cost + edge_cost, path + [neighbor]))

    return None, -1


# 2. DFS (Depth-First Search)

def dfs() -> Tuple[Optional[List[str]], int]:
    stack = [(START, 0, [START])]
    visited = set()

    while stack:
        node, cost, path = stack.pop()
        if node in visited:
            continue
        visited.add(node)

        if node == GOAL:
            return path, cost

        for neighbor, edge_cost in reversed(GRAPH.get(node, [])):  # reverse for consistency
            if neighbor not in visited:
                stack.append((neighbor, cost + edge_cost, path + [neighbor]))

    return None, -1



# 3. DLS (Depth-Limited Search)

def dls(limit: int) -> Tuple[Optional[List[str]], int]:
    def _dls(node: str, depth: int, cost: int, path: List[str]):
        if depth > limit:
            return None, -1
        if node == GOAL:
            return path, cost

        for neighbor, edge_cost in GRAPH.get(node, []):
            result_path, result_cost = _dls(neighbor, depth + 1, cost + edge_cost, path + [neighbor])
            if result_path is not None:
                return result_path, result_cost
        return None, -1

    return _dls(START, 0, 0, [START])



# 4. IDDFS (Iterative Deepening DFS)

def iddfs(max_depth: int = 10) -> Tuple[Optional[List[str]], int]:
    for depth in range(max_depth + 1):
        path, cost = dls(depth)
        if path is not None:
            return path, cost
    return None, -1



# 5. UCS (Uniform Cost Search)

def ucs() -> Tuple[Optional[List[str]], int]:
    pq = [(0, START, [START])]  # (cost, node, path)
    visited = set()
    best_cost = {START: 0}

    while pq:
        cost, node, path = heapq.heappop(pq)
        if node in visited:
            continue
        visited.add(node)

        if node == GOAL:
            return path, cost

        for neighbor, edge_cost in GRAPH.get(node, []):
            new_cost = cost + edge_cost
            if neighbor not in best_cost or new_cost < best_cost[neighbor]:
                best_cost[neighbor] = new_cost
                heapq.heappush(pq, (new_cost, neighbor, path + [neighbor]))

    return None, -1



if __name__ == "__main__":
    print(f"Start: {START} → Goal: {GOAL}\n")

    results = [
        ("BFS", bfs()),
        ("DFS", dfs()),
        ("DLS (limit=3)", dls(3)),
        ("IDDFS", iddfs()),
        ("UCS", ucs()),
    ]

    for name, (path, cost) in results:
        if path:
            print(f"{name:15}: {' → '.join(path)} (cost: {cost})")
        else:
            print(f"{name:15}: No path found")
