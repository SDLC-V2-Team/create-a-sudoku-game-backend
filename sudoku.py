#!/usr/bin/env python3
"""Sudoku Game - Single script implementation for console-based puzzle."""

import random
import sys


def generate_solved_board():
    """Generate a fully solved 9x9 Sudoku board using backtracking."""
    board = [[0] * 9 for _ in range(9)]
    _solve(board)
    return board


def _solve(board):
    """Solve the board in-place using backtracking. Returns True if solved."""
    find = _find_empty(board)
    if not find:
        return True
    row, col = find
    for num in random.sample(range(1, 10), 9):  # random order for variety
        if _is_safe(board, row, col, num):
            board[row][col] = num
            if _solve(board):
                return True
            board[row][col] = 0
    return False


def _find_empty(board):
    """Return (row, col) of an empty cell (value 0) or None."""
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return (r, c)
    return None


def _is_safe(board, row, col, num):
    """Check if placing num at (row, col) is valid per Sudoku rules."""
    # Row check
    if num in board[row]:
        return False
    # Column check
    for r in range(9):
        if board[r][col] == num:
            return False
    # 3x3 box check
    box_r = (row // 3) * 3
    box_c = (col // 3) * 3
    for r in range(box_r, box_r + 3):
        for c in range(box_c, box_c + 3):
            if board[r][c] == num:
                return False
    return True


def create_puzzle(board, blanks=40):
    """Remove cells from a solved board to create a puzzle."""
    puzzle = [row[:] for row in board]
    cells = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(cells)
    for i in range(min(blanks, len(cells))):
        r, c = cells[i]
        puzzle[r][c] = 0
    return puzzle


def print_board(board):
    """Pretty-print the Sudoku board."""
    print("+" + "---+" * 9)
    for i, row in enumerate(board):
        print("|", end="")
        for j, val in enumerate(row):
            if val == 0:
                print(" . ", end="")
            else:
                print(f" {val} ", end="")
            if (j + 1) % 3 == 0:
                print("|", end="")
        print()
        if (i + 1) % 3 == 0:
            print("+" + "---+" * 9)


def is_board_valid(board):
    """Check if the current board has no conflicts (even if incomplete)."""
    for r in range(9):
        for c in range(9):
            num = board[r][c]
            if num != 0:
                # temporarily set to 0 to check with _is_safe
                board[r][c] = 0
                if not _is_safe(board, r, c, num):
                    board[r][c] = num
                    return False
                board[r][c] = num
    return True


def is_puzzle_solved(board):
    """Check if the board is completely filled and valid."""
    for row in board:
        if 0 in row:
            return False
    return is_board_valid(board)


def main():
    """Main game loop."""
    print("Welcome to Sudoku!")
    print("Generating a new puzzle...")
    solved = generate_solved_board()
    puzzle = create_puzzle(solved, blanks=40)  # easy difficulty
    board = [row[:] for row in puzzle]
    print_board(board)

    while True:
        print("\nCommands: 'row col num' to place a number, 'check' to validate, 'quit' to exit.")
        inp = input("> ").strip().lower()
        if inp == "quit":
            print("Goodbye!")
            sys.exit(0)
        elif inp == "check":
            if is_puzzle_solved(board):
                print("Congratulations! You solved it!")
                sys.exit(0)
            elif is_board_valid(board):
                print("Board is valid but not yet solved.")
            else:
                print("There is a conflict in the board.")
        else:
            parts = inp.split()
            if len(parts) != 3:
                print("Invalid input. Use format: row col num (1-9)")
                continue
            try:
                r = int(parts[0]) - 1
                c = int(parts[1]) - 1
                n = int(parts[2])
            except ValueError:
                print("Please enter numbers.")
                continue
            if r not in range(9) or c not in range(9) or n not in range(1, 10):
                print("Row/col must be 1-9, num must be 1-9.")
                continue
            if puzzle[r][c] != 0:
                print("That cell is a given clue and cannot be changed.")
                continue
            board[r][c] = n
            print_board(board)


if __name__ == "__main__":
    main()
