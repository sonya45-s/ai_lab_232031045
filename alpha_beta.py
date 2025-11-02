from typing import List, Tuple, Optional
import copy


# Board setup
Board = List[List[str]]
EMPTY = '.'

def print_board(board: Board):
    for row in board:
        print(' '.join(row))
    print()


# Check if someone won
def is_winner(board: Board, player: str) -> bool:
    for i in range(3):
        if all(board[i][j] == player for j in range(3)): return True
        if all(board[j][i] == player for j in range(3)): return True
    if all(board[i][i] == player for i in range(3)): return True
    if all(board[i][2-i] == player for i in range(3)): return True
    return False


# Game over?
def is_terminal(board: Board) -> bool:
    return is_winner(board, 'X') or is_winner(board, 'O') or all(cell != EMPTY for row in board for cell in row)


# Score: +1 (X wins), -1 (O wins), 0 (draw)
def utility(board: Board) -> int:
    if is_winner(board, 'X'): return 1
    if is_winner(board, 'O'): return -1
    return 0


# Get all empty positions
def get_moves(board: Board) -> List[Tuple[int, int]]:
    return [(i, j) for i in range(3) for j in range(3) if board[i][j] == EMPTY]



# ALPHA-BETA PRUNING ONLY

def alpha_beta(board: Board, alpha: int, beta: int, is_max: bool) -> int:
    """Return best score with Alpha-Beta pruning."""
    if is_terminal(board):
        return utility(board)

    if is_max:  # X's turn (maximizing)
        for r, c in get_moves(board):
            board[r][c] = 'X'
            alpha = max(alpha, alpha_beta(board, alpha, beta, False))
            board[r][c] = EMPTY
            if beta <= alpha:
                break  # Prune!
        return alpha
    else:  # O's turn (minimizing)
        for r, c in get_moves(board):
            board[r][c] = 'O'
            beta = min(beta, alpha_beta(board, alpha, beta, True))
            board[r][c] = EMPTY
            if beta <= alpha:
                break  # Prune!
        return beta


def alpha_beta_best_move(board: Board, player: str) -> Optional[Tuple[int, int]]:
    """Return the best move using Alpha-Beta pruning."""
    if is_terminal(board):
        return None

    best_move = None
    alpha = -float('inf')
    beta = float('inf')

    if player == 'X':
        best_val = -float('inf')
        for r, c in get_moves(board):
            board[r][c] = 'X'
            val = alpha_beta(board, alpha, beta, False)
            board[r][c] = EMPTY
            if val > best_val:
                best_val = val
                best_move = (r, c)
            alpha = max(alpha, val)
    else:
        best_val = float('inf')
        for r, c in get_moves(board):
            board[r][c] = 'O'
            val = alpha_beta(board, alpha, beta, True)
            board[r][c] = EMPTY
            if val < best_val:
                best_val = val
                best_move = (r, c)
            beta = min(beta, val)

    return best_move



# Demo

if __name__ == "__main__":
    board = [
        ['X', 'O', 'X'],
        ['.', '.', '.'],
        ['O', '.', '.']
    ]

    print("Current Board:")
    print_board(board)

    move = alpha_beta_best_move(copy.deepcopy(board), 'X')
    print(f"Alpha-Beta says best move for X: {move}")