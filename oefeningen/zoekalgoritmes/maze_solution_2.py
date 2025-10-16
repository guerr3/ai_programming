import numpy as np

class Maze:
    def __init__(self, size, start, end, walls):
        self.size = size
        self.start = start
        self.end = end
        self.maze = np.zeros(size, dtype=str)
        self.maze[:, :] = '.'
        self.maze[start] = 'S'
        self.maze[end] = 'E'
        for wall in walls:
            self.maze[wall] = '#'

    def valid_moves(self, current):
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]  # Right, Left, Down, Up
        moves = []
        for dx, dy in directions:
            new_pos = (current[0] + dx, current[1] + dy)
            if self.is_valid(new_pos) and self.maze[new_pos] != '#':
                moves.append(new_pos)
        return moves

    def is_valid(self, pos):
        x, y = pos
        return 0 <= x < self.size[0] and 0 <= y < self.size[1]

    def extract_path(self, stack):
        path = ''
        for i in range(1, len(stack)):
            dx = stack[i][0] - stack[i - 1][0]  # Verschil in de x-coordinate
            dy = stack[i][1] - stack[i - 1][1]  # Verschil in de y-coordinate
            if dx == 1:
                path += 'D'
            elif dx == -1:
                path += 'U'
            elif dy == 1:
                path += 'R'
            elif dy == -1:
                path += 'L'
        return path

    def print_maze(self):
        for row in self.maze:
            print(' '.join(row))

def find_path(maze):
    """
    Find a path from start to end using DFS.
    Returns the path and the number of steps.
    """
    stack = [maze.start]  # Stack voor posities in maze
    visited = set()
    visited.add(maze.start)

    steps = 0

    while stack:
        current = stack[-1]  # huidige positie van top van de stack

        if current == maze.end:
            #print(stack)
            path = maze.extract_path(stack)
            #print("Stack length: ", len(stack))
            return path, steps  # Path gevonden

        found = False
        for move in maze.valid_moves(current):
            if move not in visited:
                visited.add(move)
                stack.append(move)
                steps += 1
                found = True
                break

        if not found:
            stack.pop()  # Backtrack als er geen geldige move is gevonden
            steps -= 1

    return None, steps  # geen pad gevonden

if __name__ == "__main__":
    maze_size = (10, 10)
    start_point = (0, 0)
    end_point = (9, 9)
    walls = [(2, 1), (2, 2), (2, 3), (4, 6), (6, 6), (7, 6), (8, 6), (4, 7), (4, 8),
            (2,2), (5,2), (6,2), (4,2), (3,2), (8,0), (9, 6), (1,8), (2,8), (6,9), (7,9),
            (3,6), (3,7), (4,1), (5,1)]

    my_maze = Maze(maze_size, start_point, end_point, walls)
    path, steps = find_path(my_maze)

    my_maze.print_maze()
    print("Pad:", path)
    print("Stappen:", steps)
