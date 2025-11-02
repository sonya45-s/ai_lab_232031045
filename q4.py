#!/usr/bin/env python3
"""
game_playing.py
---------------
Game Playing AI:
    • MiniMax
    • Alpha-Beta Pruning
Game: Tic-Tac-Toe (3x3)
Player 'X' (Maximizer), 'O' (Minimizer)
"""

from typing import List, Tuple, Optional
import copy


# ==============================
# Board Representation
# ==============================
Board = List[List[str]]
EMPTY = '.'


def print_board(board: Board):
    """Pretty print the board."""
    for row in board:
        print(' '.join(row))
    print()


# ==============================
# Check Game State
# ==============================
def is_winner(board: Board, player: str) -> bool:
    """Check if player has won."""
    # Rows, columns, diagonals
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2-i] == player for i in range(3)):
        return True
    return False


def is_terminal(board: Board) -> bool:
    """Game over? Win or draw."""
    return is_winner(board, 'X') or is_winner(board, 'O') or all(cell != EMPTY for row in board for cell in row)


def utility(board: Board) -> int:
    """Score: +1 if X wins, -1 if O wins, 0 if draw."""
    if is_winner(board, 'X'): return 1
    if is_winner(board, 'O'): return -1
    return 0


# ==============================
# Get Available Moves
# ==============================
def get_moves(board: Board) -> List[Tuple[int, int]]:
    """Return list of (row, col) empty positions."""
    return [(i, j) for i in range(3) for j in range(3) if board[i][j] == EMPTY]


# ==============================
# 1. MiniMax
# ==============================
def minimax(board: Board, is_max: bool) -> int:
    """Return best score using MiniMax."""
    if is_terminal(board):
        return utility(board)

    if is_max:  # X's turn
        best = -float('inf')
        for move in get_moves(board):
            board[move[0]][move[1]] = 'X'
            best = max(best, minimax(board, False))
            board[move[0]][move[1]] = EMPTY
        return best
    else:  # O's turn
        best = float('inf')
        for move in get_moves(board):
            board[move[0]][move[1]] = 'O'
            best = min(best, minimax(board, True))
            board[move[0]][move[1]] = EMPTY
        return best


def minimax_best_move(board: Board, player: str) -> Optional[Tuple[int, int]]:
    """Return best move for player using MiniMax."""
    if is_terminal(board):
        return None

    best_score = -float('inf') if player == 'X' else float('inf')
    best_move = None

    for move in get_moves(board):
        board[move[0]][move[1]] = player
        score = minimax(board, player == 'O')  # Switch player
        board[move[0]][move[1]] = EMPTY

        if (player == 'X' and score > best_score) or (player == 'O' and score < best_score):
            best_score = score
            best_move = move

    return best_move


# ==============================
# 2. Alpha-Beta Pruning
# ==============================
def alpha_beta(board: Board, depth: int, alpha: int, beta: int, is_max: bool) -> int:
    """Return best score with Alpha-Beta pruning."""
    if is_terminal(board):
        return utility(board)

    if is_max:
        for move in get_moves(board):
            board[move[0]][move[1]] = 'X'
            alpha = max(alpha, alpha_beta(board, depth + 1, alpha, beta, False))
            board[move[0]][move[1]] = EMPTY
            if beta <= alpha:
                break
        return alpha
    else:
        for move in get_moves(board):
            board[move[0]][move[1]] = 'O'
            beta = min(beta, alpha_beta(board, depth + 1, alpha, beta, True))
            board[move[0]][move[1]] = EMPTY
            if beta <= alpha:
                break
        return beta


def alpha_beta_best_move(board: Board, player: str) -> Optional[Tuple[int, int]]:
    """Return best move using Alpha-Beta."""
    if is_terminal(board):
        return None

    best_move = None
    alpha = -float('inf')
    beta = float('inf')

    if player == 'X':
        best_val = -float('inf')
        for move in get_moves(board):
            board[move[0]][move[1]] = 'X'
            val = alpha_beta(board, 0, alpha, beta, False)
            board[move[0]][move[1]] = EMPTY
            if val > best_val:
                best_val = val
                best_move = move
            alpha = max(alpha, val)
    else:
        best_val = float('inf')
        for move in get_moves(board):
            board[move[0]][move[1]] = 'O'
            val = alpha_beta(board, 0, alpha, beta, True)
            board[move[0]][move[1]] = EMPTY
            if val < best_val:
                best_val = val
                best_move = move
            beta = min(beta, val)

    return best_move


# ==============================
# Demo Game (AI vs AI)
# ==============================
def play_game():
    """Simulate MiniMax vs Alpha-Beta."""
    board = [[EMPTY for _ in range(3)] for _ in range(3)]
    current_player = 'X'

    print("Tic-Tac-Toe: MiniMax (X) vs Alpha-Beta (O)\n")
    print_board(board)

    while not is_terminal(board):
        if current_player == 'X':
            move = minimax_best_move(board, 'X')
            algo = "MiniMax"
        else:
            move = alpha_beta_best_move(board, 'O')
            algo = "Alpha-Beta"

        if move:
            board[move[0]][move[1]] = current_player
            print(f"{algo} ({current_player}) plays {move}")
            print_board(board)
        current_player = 'O' if current_player == 'X' else 'X'

    # Result
    if is_winner(board, 'X'):
        print("X wins! (MiniMax)")
    elif is_winner(board, 'O'):
        print("O wins! (Alpha-Beta)")
    else:
        print("Draw!")


# ==============================
# Main
# ==============================
if __name__ == "__main__":
    print("=== Game Playing: MiniMax & Alpha-Beta Pruning ===\n")

    # Demo 1: Find best move
    test_board = [
        ['X', 'O', 'X'],
        ['.', '.', '.'],
        ['O', '.', '.']
    ]
    print("Test Board:")
    print_board(test_board)

    mm_move = minimax_best_move(copy.deepcopy(test_board), 'X')
    ab_move = alpha_beta_best_move(copy.deepcopy(test_board), 'X')

    print(f"MiniMax best move for X: {mm_move}")
    print(f"Alpha-Beta best move for X: {ab_move}\n")

    # Demo 2: Full Game
    play_game()

    print("\nAll game-playing algorithms in ONE file!")