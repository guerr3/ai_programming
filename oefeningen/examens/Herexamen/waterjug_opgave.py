
from collections import deque
class WaterJugState:
    def __init__(self, jug8, jug5, jug3):
        self.jug8 = jug8
        self.jug5 = jug5
        self.jug3 = jug3
        self.parent = None

    def __eq__(self, other):
        #deze krijg je cadeau, zodat python kan checken of twee states hetzelfde zijn
        return self.jug8 == other.jug8 and self.jug5 == other.jug5 and self.jug3 == other.jug3

    def __hash__(self):
        return hash((self.jug8, self.jug5, self.jug3))
    
    def is_valid_state(self):
        if self.jug8 == 8:
            return "Vol"
        if self.jug5 == 5:
            return "Vol"
        if self.jug3 == 3:
            return "Vol"
        
    def kraanwater_bijvullen(self,jug_nummer):
        if jug_nummer== 8:
            self.jug8 == 8
        elif jug_nummer == 5:
            self.jug5 == 5
        else:
            self.jug3 == 3
    
    def get_next_states(self):
        next_states = []

        # Mogelijke acties: vul jug8, vul jug5, vul jug3,  leeg jug8, leeg jug5, leeg jug3, elke mogelijk combinatie van giet van pot x naar pot y
        
    def find_solution(self):
        possible_new_states = []
        
        for i in self.parent:
            print(i)


    def breadth_first_search(self):
        visited = set()
        queue = deque([(self.parent, [])])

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



if __name__ == '__main__':
    initial_state = WaterJugState(8, 5, 0)
    solution = initial_state.find_solution()
    if solution:
        print("Oplossing gevonden found:")
        # print opeenvolgende stappen van de oplossing
    else:
        print("Geen oplossing gevonden.")
