# Sudoku Game

A simple console-based Sudoku game implemented in a single Python script.

## Features
- Generates a random, fully-solved Sudoku board.
- Creates a puzzle by removing cells (default ~40 blanks, easy difficulty).
- Interactive command-line interface to place numbers.
- Validates user input and checks for conflicts.
- Win detection when board is solved.

## Requirements
- Python 3.6+
- No external packages (only standard library).

## How to Run

```bash
python sudoku.py
```

## Commands
- `row col num` – Place number `num` (1-9) at row and column (1-9).
- `check` – Validate current board and check if solved.
- `quit` – Exit the game.

## Testing

```bash
python -m pytest tests/
```

## Project Structure

- `sudoku.py` – Main game script.
- `tests/` – Unit tests.
- `requirements.txt` – Dependency file (empty).
- `README.md` – This file.
