
from base_ai import BaseAI
from board import Board
import math

class StudentAI(BaseAI):

    def __init__(self, player_id: int):

        super().__init__(player_id)

        self.name = "Nets"
        self.depth = 4

    def choose_move(self, board: Board, legal_moves: list):

        if not legal_moves:
            return None

        best_move = legal_moves[0]
        best_score = float('-inf')

        remaining_depth = self.depth - 1

        for move in legal_moves:

            new_board = board.copy()
            new_board.move(move)

            score = self.minimax(new_board, remaining_depth, -math.inf, math.inf)

            if score > best_score:

                best_score = score
                best_move = move

        return best_move


    def minimax(self, board: Board, depth: int, alpha: int, beta: int):

        # return utility according to the winner
        if board.game_over():
            return board.evaluate(self.player_id)

        # return proper utility according to the winner
        if depth <= 0:
            return board.evaluate(self.player_id)

        legal_moves = board.legal_moves()

        # return proper utility according to the winner
        if not legal_moves:
            return board.evaluate(self.player_id)

        # max
        if board.turn == self.player_id:

            best_score = float('-inf')

            for move in legal_moves:

                new_board = board.copy()
                # updates the turn
                new_board.move(move)

                score = self.minimax(new_board, depth - 1, alpha, beta)

                best_score = max(best_score, score)

                if best_score >= beta:
                    return best_score

                alpha = max(alpha, best_score)

            return best_score

        # min
        else:

            best_score = float('inf')

            for move in legal_moves:

                new_board = board.copy()
                new_board.move(move)

                score = self.minimax(new_board, depth - 1, alpha, beta)

                best_score = min(score, best_score)

                if best_score <= alpha:
                    return best_score

                beta = min(beta, best_score)

            return best_score