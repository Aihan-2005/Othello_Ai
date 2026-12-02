
from base_ai import BaseAI
from board import Board


class StudentAI(BaseAI):

    def __init__(self, player_id: int):

        super().__init__(player_id)

        self.name = "Wiser"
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


            score = self.minimax(new_board, remaining_depth)


            if score > best_score:

                best_score = score
                best_move = move

        return best_move


    def minimax(self, board: Board, depth: int):


        if board.game_over():

            return board.evaluate(self.player_id)



        if depth <= 0:

            return board.evaluate(self.player_id)



        legal_moves = board.legal_moves()



        if not legal_moves:

            return board.evaluate(self.player_id)




        if board.turn == self.player_id:

            best_score = float('-inf')

            for move in legal_moves:


                new_board = board.copy()


                new_board.move(move)


                score = self.minimax(new_board, depth - 1)


                if score > best_score:

                    best_score = score

            return best_score




        else:

            best_score = float('inf')

            for move in legal_moves:


                new_board = board.copy()


                new_board.move(move)


                score = self.minimax(new_board, depth - 1)



                if score < best_score:

                    best_score = score

            return best_score
