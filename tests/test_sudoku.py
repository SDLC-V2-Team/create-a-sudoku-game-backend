import pytest
from sudoku import generate_solved_board, create_puzzle, is_board_valid, is_puzzle_solved

# A known valid solved Sudoku board for deterministic testing
SOLVED_BOARD = [
    [5,3,4,6,7,8,9,1,2],
    [6,7,2,1,9,5,3,4,8],
    [1,9,8,3,4,2,5,6,7],
    [8,5,9,7,6,1,4,2,3],
    [4,2,6,8,5,3,7,9,1],
    [7,1,3,9,2,4,8,5,6],
    [9,6,1,5,3,7,2,8,4],
    [2,8,7,4,1,9,6,3,5],
    [3,4,5,2,8,6,1,7,9]
]


class TestGenerateSolvedBoard:
    def test_board_dimensions(self):
        board = generate_solved_board()
        assert len(board) == 9
        for row in board:
            assert len(row) == 9

    def test_rows_contain_all_digits(self):
        board = generate_solved_board()
        for row in board:
            assert sorted(row) == list(range(1, 10))

    def test_columns_contain_all_digits(self):
        board = generate_solved_board()
        for col in range(9):
            column = [board[row][col] for row in range(9)]
            assert sorted(column) == list(range(1, 10))

    def test_boxes_contain_all_digits(self):
        board = generate_solved_board()
        for box_r in range(0, 9, 3):
            for box_c in range(0, 9, 3):
                box = []
                for r in range(box_r, box_r+3):
                    for c in range(box_c, box_c+3):
                        box.append(board[r][c])
                assert sorted(box) == list(range(1, 10))

    def test_board_is_valid_sudoku(self):
        # Sanity: generated board should pass our own validator
        board = generate_solved_board()
        assert is_board_valid(board)


class TestCreatePuzzle:
    def test_creates_correct_blanks_count(self):
        puzzle = create_puzzle(SOLVED_BOARD, blanks=40)
        zero_count = sum(row.count(0) for row in puzzle)
        assert zero_count == min(40, 81)

    def test_non_blank_cells_match_solution(self):
        puzzle = create_puzzle(SOLVED_BOARD, blanks=40)
        for r in range(9):
            for c in range(9):
                if puzzle[r][c] != 0:
                    assert puzzle[r][c] == SOLVED_BOARD[r][c]

    def test_puzzle_is_valid(self):
        puzzle = create_puzzle(SOLVED_BOARD, blanks=40)
        # An incomplete but valid board should return True
        assert is_board_valid(puzzle)


class TestIsBoardValid:
    def test_valid_solved_board(self):
        assert is_board_valid(SOLVED_BOARD)

    def test_incomplete_valid_board(self):
        board = [row[:] for row in SOLVED_BOARD]
        board[0][0] = 0  # remove one number
        assert is_board_valid(board)

    def test_invalid_board_with_duplicate_in_row(self):
        board = [row[:] for row in SOLVED_BOARD]
        # Place duplicate in row 0
        board[0][1] = board[0][0]  # now 5,5
        assert not is_board_valid(board)

    def test_invalid_board_with_duplicate_in_column(self):
        board = [row[:] for row in SOLVED_BOARD]
        # Place duplicate in column 1
        board[1][1] = board[0][1]  # both become 3
        assert not is_board_valid(board)

    def test_invalid_board_with_duplicate_in_box(self):
        board = [row[:] for row in SOLVED_BOARD]
        # box top-left has 5,3,4... duplicate a number inside the box
        board[1][1] = board[0][0]  # (0,0)=5, (1,1)=5 (same box)
        assert not is_board_valid(board)


class TestIsPuzzleSolved:
    def test_solved_board(self):
        assert is_puzzle_solved(SOLVED_BOARD)

    def test_incomplete_board(self):
        board = [row[:] for row in SOLVED_BOARD]
        board[0][0] = 0
        assert not is_puzzle_solved(board)

    def test_invalid_full_board(self):
        board = [row[:] for row in SOLVED_BOARD]
        board[0][1] = board[0][0]  # duplicate row 0
        assert not is_puzzle_solved(board)