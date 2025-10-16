import math
import numpy as np
from collections import deque
import random
import time

class Configuration:
    def cost(self):
        pass

    def possible_new_configurations(self):
        pass

    def log(self):
        pass

class SlidingPuzzle(Configuration):
    GRIDSIZE = 3
    EMPTY = 0

    def __init__(self, game):
        self.game = np.array(game)
        self.goal = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 0]])
        # self.actions = self.possible_new_configurations() # worden allemaal gespawned, geeft een probleem

    def cost(self):
        total_cost = 0
        for row in range(self.GRIDSIZE):
            for col in range(self.GRIDSIZE):
                curr_number = self.game[row][col]
                if curr_number != 0:
                    goal_row = (curr_number - 1) // self.GRIDSIZE
                    goal_col = (curr_number - 1) % self.GRIDSIZE
                    total_cost += self.tile_cost(goal_row, goal_col, row, col)
        return total_cost

    def tile_cost(self, goal_row, goal_col, row, col):
        return abs(goal_row - row) + abs(goal_col - col)

    def possible_new_configurations(self):
        possible_new_game_states = []
        for row in range(self.GRIDSIZE):
            for col in range(self.GRIDSIZE):
                if self.can_move_to(row - 1, col) or self.can_move_to(row + 1, col) or \
                   self.can_move_to(row, col - 1) or self.can_move_to(row, col + 1):
                    empty_coord = self.locate_empty()
                    new_game = self.duplicate()
                    new_game[empty_coord[0]][empty_coord[1]] = self.game[row][col]
                    new_game[row][col] = self.EMPTY
                    possible_new_game_states.append(SlidingPuzzle(new_game))
        # possible_new_game_states.sort(key=lambda puzzle: puzzle.cost()) # om de puzzel sneller te maken!
        return possible_new_game_states

    def can_move_to(self, row, col):
        return 0 <= row < self.GRIDSIZE and 0 <= col < self.GRIDSIZE and self.game[row][col] == self.EMPTY
    
    def is_valid_move(self, move) -> bool: # om te implementeren dat we een board met een board kunnen vergelijken
        zeroRow = -1
        zeroCol = -1
        for row in range(self.GRIDSIZE):
            for col in range(self.GRIDSIZE):
                if move.game[row][col] == self.EMPTY:
                    zeroRow, zeroCol = row, col

        if ((zeroRow > -1) and (zeroCol > -1)) :
            self.can_move_to(zeroRow, zeroCol)
        else:
            return False

    def locate_empty(self):
        for row in range(self.GRIDSIZE):
            for col in range(self.GRIDSIZE):
                if self.game[row][col] == self.EMPTY:
                    return [row, col]
        raise Exception("Something went wrong!")

    def duplicate(self):
        new_game = [[self.game[row][col] for col in range(self.GRIDSIZE)] for row in range(self.GRIDSIZE)]
        return new_game

    def log(self):
        print("---")
        for row in range(self.GRIDSIZE):
            for col in range(self.GRIDSIZE):
                print(self.game[row][col], end=", ")
            print()
        print("---")
    
    def is_solved(self):
        return np.array_equal(self.game, self.goal)

def breadth_first_search(initial_board):
    visited = set()
    queue = deque([(initial_board, [])])

    while queue:
        current_board, current_path = queue.popleft() # je moet nu ook de weg expliciet bijhouden!

        if current_board.is_solved():
            return current_path

        visited.add(tuple(current_board.game.flatten())) # cost 0 
            
        for move in current_board.possible_new_configurations():
           
            if move and (tuple(move.game.flatten()) not in visited):
                next_path = current_path + [move]
                queue.append((move, next_path))
               

    return None



if __name__ == "__main__":
    initial_board = np.array([[1, 0, 3], [4, 2, 6], [7, 5, 8]])
    puzzle = SlidingPuzzle(initial_board)
    solution_path = breadth_first_search(puzzle)

    if solution_path:
        print("Original board:")
        puzzle.log()
        print("Solution found! Steps to solve:")

        for step, move in enumerate(solution_path, start=1):
            print(f"Step {step}: Move:")
            move.log()
    else:
        print("Solution not found.")



    
