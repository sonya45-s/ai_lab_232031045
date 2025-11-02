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


# MINIMAX ONLY

def minimax(board: Board, is_max: bool) -> int:
    """Return best score for current player."""
    if is_terminal(board):
        return utility(board)

    if is_max:  # X wants to maximize
        best = -float('inf')
        for r, c in get_moves(board):
            board[r][c] = 'X'
            best = max(best, minimax(board, False))
            board[r][c] = EMPTY
        return best
    else:  # O wants to minimize
        best = float('inf')
        for r, c in get_moves(board):
            board[r][c] = 'O'
            best = min(best, minimax(board, True))
            board[r][c] = EMPTY
        return best


def minimax_best_move(board: Board, player: str) -> Optional[Tuple[int, int]]:
    """Return the best move for the given player."""
    if is_terminal(board):
        return None

    best_score = -float('inf') if player == 'X' else float('inf')
    best_move = None

    for r, c in get_moves(board):
        board[r][c] = player
        score = minimax(board, player == 'O')  # Switch turn
        board[r][c] = EMPTY

        if (player == 'X' and score > best_score) or (player == 'O' and score < best_score):
            best_score = score
            best_move = (r, c)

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

    move = minimax_best_move(copy.deepcopy(board), 'X')
    print(f"MiniMax says best move for X: {move}")