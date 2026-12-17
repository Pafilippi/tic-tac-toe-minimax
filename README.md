# Tic-Tac-Toe vs AI
Play tic-tac-toe against an unbeatable AI, or against a friend. Built with Python and Pygame.

## Demo
![Gameplay demo: playing against the AI](docs/demo.gif)

## Features
- **2-player mode:** play a 1v1 game against a friend on the same computer.
- **vs AI mode:** play against an unbeatable AI based on the minimax algorithm.
- **Play again or go back to the menu** after each game.
- **Scoreboard:** see the score between you and your opponent at the end of each game.

## Project structure
```
main.py              # Entry: launches the game
tictactoe/
    board.py         # Game rules: winner detection, available moves, end of game
    ai.py            # Minimax AI: finds the best move for a given board
    game.py          # Pygame interface: drawing, clicks, menus
tests/
    test_board.py    # Tests for the game rules
    test_ai.py       # Tests for the AI, including every possible game
assets/              # Background and piece images
```

`game.py` is the only file that uses Pygame. I kept `board.py` and `ai.py` independent from Pygame on purpose (separation of concerns). First, the minimax AI can easily be reused in another project, for example a terminal or web version of the game. Second, the tests do not need to open a window: they run directly in the terminal.

## Getting started
Requires Python 3.10 or newer.

```bash
git clone https://github.com/Pafilippi/tic-tac-toe-minimax.git
cd tic-tac-toe-minimax 
python -m pip install -r requirements.txt
python main.py
```

## Running the tests
```bash
python -m pytest -v
```

The test suite covers the game rules (`tests/test_board.py`) and the AI (`tests/test_ai.py`).
The key test plays **every possible game** against the AI, both when the AI starts and when the opponent starts, and checks that the opponent never wins.

## How the AI works
On each turn, the AI simulates every possible continuation of the game until the end. Each finished game gets a score: +10 if the AI wins, -10 if it loses, and 0 for a draw.

The AI assumes that its opponent always plays perfectly. On its own turn, it picks the move with the highest score (max). On the opponent's turn, it expects the move with the lowest score for itself (min). That is why it is unbeatable: it is always prepared for the worst case.

The score also takes into account `depth`, the number of moves needed to reach the end of the game. A win scores `10 - depth` and a loss scores `depth - 10`. As a result, the AI wins as fast as it can, and when it cannot avoid losing, it delays the loss as long as possible.

## Why this would not work for chess
A game of tic-tac-toe has at most 9 moves, with fewer choices at each turn, so there are only about 255,000 possible games. A computer can explore all of them in less than a second.

In chess, the number of possible games is estimated at around 10^120, which is more than the number of atoms in the universe. Chess engines therefore only look a few moves ahead, and use a function that estimates which player is in the better position.
