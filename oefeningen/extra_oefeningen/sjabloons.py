class Game():
    def __init__(self) -> None:
        self.board = [[" " for _ in range(8)] for _ in range(8)]
        self.initialize_board()
        self.player = 'X'


#evalueer methode
    def evaluate(self):
        pass
    #vind beste beweging
    def find_best_move(self):
        pass
    def minimax(self, depth, is_maximizing, alpha=float('-inf'), beta=float('inf')):
        # dit implementeert het minimax algoritme
        score = self.evaluate()

        #einde van het spel checken


        #max
        if is_maximizing:
            best = float('-inf') # laag genoeg beginnen
            for i in range(8):
                for j in range(8):
                    if self.board[i][j] == ' ' and self.is_valid_move((i,j)):
                        new_move = self.copy()
                        new_move.make_move(i,j, 'Move 1 bv X')
                        best = max(best, new_move.minimax(depth - 1, not is_maximizing, alpha, beta)) #tegengestelde positie
                        alpha = max(alpha,best)
                        if beta <= alpha:
                            break #alpha pruning
            return best
        #min
        else:
            best = float('inf') # hoog genoeg beginnen
            for i in range(8):
                for j in range(8):
                    if self.board[i][j] == ' ' and self.is_valid_move((i,j)):
                        new_move = self.copy()
                        new_move.make_move(i,j, 'Move 1 bv O')
                        best = max(best, new_move.minimax(depth - 1, not is_maximizing, alpha, beta))
                        alpha = max(alpha, best)
                        if beta < alpha:
                            break #alpha pruning
            return best 