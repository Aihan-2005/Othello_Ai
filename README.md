# Othello AI · Minimax arena

A Python Othello assignment with a board engine, a student agent and a Tkinter arena for playing two agents against each other. The included agent searches four plies with minimax and alpha–beta pruning, evaluating copied board positions from its own player's perspective.

## Check the agent without a display

From the repository root:

```sh
python code/test_minimax.py
```

The script asks the agent to choose a move for Black on the opening board and for White after Black's first move. It prints each move, whether it was legal and the elapsed time. This check uses only the Python standard library.

## Run an arena match

The [player loader](code/players.py) expects `code/students/player1.py` and `code/students/player2.py`. To try the supplied agent against itself, create the two files in a fresh checkout:

```sh
mkdir -p code/students
cp code/student_ai.py code/students/player1.py
cp code/student_ai.py code/students/player2.py
python code/main.py
```

The arena requires Tkinter and a graphical display. Replace either local player module with a different `BaseAI` implementation to compare strategies. The GUI gives each agent four seconds per move.

[Board rules](code/board.py) · [Student agent](code/student_ai.py) · [Assignment](HOMEWORK.pdf)
