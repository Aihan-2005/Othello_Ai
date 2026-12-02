
from board import Board
from student_ai import StudentAI
import time



board = Board()

ai = StudentAI(1)

legal_moves = board.legal_moves()

start = time.perf_counter()

move = ai.choose_move(board, legal_moves)

elapsed = time.perf_counter() - start

print("BLACK PLAYER")
print("Selected move:", move)
print("Legal move:", move in legal_moves)
print("Time:", round(elapsed, 4), "seconds")
print("------------------------")



board = Board()


board.move(board.legal_moves()[0])

ai = StudentAI(2)

legal_moves = board.legal_moves()

start = time.perf_counter()

move = ai.choose_move(board, legal_moves)

elapsed = time.perf_counter() - start

print("WHITE PLAYER")
print("Selected move:", move)
print("Legal move:", move in legal_moves)
print("Time:", round(elapsed, 4), "seconds")
