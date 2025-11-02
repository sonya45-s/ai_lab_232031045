from typing import List, Dict, Optional, Tuple



# MAP COLORING (Female Students)

def is_safe_map(region: str, color: str, assignment: Dict[str, str], graph: Dict[str, List[str]]) -> bool:
    """Check if color is safe for current region given neighbors."""
    for neighbor in graph[region]:
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True


def map_coloring_util(regions: List[str], colors: List[str], graph: Dict[str, List[str]],
                      assignment: Dict[str, str], index: int) -> Optional[Dict[str, str]]:
    """Recursive backtracking to color regions."""
    if index == len(regions):
        return assignment.copy()  # All regions colored

    region = regions[index]
    for color in colors:
        if is_safe_map(region, color, assignment, graph):
            assignment[region] = color
            result = map_coloring_util(regions, colors, graph, assignment, index + 1)
            if result:
                return result
            del assignment[region]  # backtrack
    return None


def solve_map_coloring() -> Optional[Dict[str, str]]:
    """Solve map coloring for 4 regions with 3 colors."""
    regions = ['WA', 'NT', 'SA', 'Q', 'NSW', 'V', 'T']
    colors = ['Red', 'Green', 'Blue']

    # Adjacency graph (Australia map)
    graph = {
        'WA':  ['NT', 'SA'],
        'NT':  ['WA', 'SA', 'Q'],
        'SA':  ['WA', 'NT', 'Q', 'NSW', 'V'],
        'Q':   ['NT', 'SA', 'NSW'],
        'NSW': ['Q', 'SA', 'V'],
        'V':   ['SA', 'NSW', 'T'],
        'T':   ['V']
    }

    return map_coloring_util(regions, colors, graph, {}, 0)


# N-QUEENS (Male Students)

def is_safe_queen(board: List[List[int]], row: int, col: int, n: int) -> bool:
    """Check if queen can be placed at board[row][col]."""
    # Check column
    for i in range(col):
        if board[row][i] == 1:
            return False

    # Check upper-left diagonal
    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
        if board[i][j] == 1:
            return False

    # Check lower-left diagonal
    for i, j in zip(range(row, n, 1), range(col, -1, -1)):
        if board[i][j] == 1:
            return False

    return True


def solve_n_queens_util(board: List[List[int]], col: int, n: int) -> Optional[List[List[int]]]:
    """Recursive backtracking to place queens."""
    if col >= n:
        return [row[:] for row in board]  # Solution found

    for row in range(n):
        if is_safe_queen(board, row, col, n):
            board[row][col] = 1
            result = solve_n_queens_util(board, col + 1, n)
            if result:
                return result
            board[row][col] = 0  # backtrack

    return None


def solve_n_queens(n: int = 8) -> Optional[List[List[int]]]:
    """Solve N-Queens for given N (default 8)."""
    board = [[0 for _ in range(n)] for _ in range(n)]
    return solve_n_queens_util(board, 0, n)


# Utility: Print Board
def print_board(board: List[List[int]]):
    """Pretty print N-Queens board."""
    n = len(board)
    for row in board:
        print(' '.join('Q' if cell == 1 else '.' for cell in row))
    print()


# Main Demo
if __name__ == "__main__":
    print("=== CSP Problems Demo ===\n")

    # ——— Map Coloring (Female) ———
    print("1. Map Coloring (Australia) – 3 colors")
    coloring = solve_map_coloring()
    if coloring:
        for region, color in coloring.items():
            print(f"   {region}: {color}")
    else:
        print("   No solution found!")
    print()

    # ——— N-Queens (Male) ———
    print("2. N-Queens (8×8)")
    queens_solution = solve_n_queens(8)
    if queens_solution:
        print_board(queens_solution)
    else:
        print("   No solution found!")

    print("All CSP problems in ONE file!")
    print("→ Female: Map Coloring")
    print("→ Male: N-Queens")