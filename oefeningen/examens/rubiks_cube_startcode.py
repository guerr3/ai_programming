"""
Een 2x2 Rubriks Cube bestaat uit 8 'cubelets', dus 8 hoeken waar telkens 3 kleuren op staan.

"""
import random
import rubik_color

class RubiksCube:
    
    goal_state = {
        "Front": [['W', 'W'], ['W', 'W']],
        "Back": [['Y', 'Y'], ['Y', 'Y']],
        "Up": [['R', 'R'], ['R', 'R']],
        "Down": [['O', 'O'], ['O', 'O']],
        "Right": [['G', 'G'], ['G', 'G']],
        "Left": [['B', 'B'], ['B', 'B']]
    }
    
    

    def __init__(self, initial_state=None):
        # Define face labels
        self.face_labels = ["Front", "Back", "Up", "Down", "Right", "Left"]
        #self.moves = ["U", "U'", "R", "R'", "F", "F'"] # geldige acties: draaien in 6 verschillende richtingen

        # Zet een initiële state
        if initial_state is None:
            # in dit geval zetten we de opgeloste kubus
            self.state = {
                "Front": [['W', 'W'], ['W', 'W']],
                "Back": [['Y', 'Y'], ['Y', 'Y']],
                "Up": [['R', 'R'], ['R', 'R']],
                "Down": [['O', 'O'], ['O', 'O']],
                "Right": [['G', 'G'], ['G', 'G']],
                "Left": [['B', 'B'], ['B', 'B']]
            }
        elif isinstance(initial_state, dict):
            self.state = initial_state

        if self.is_valid_state(self.state):
                # alles in orde, niks nodig
            pass
        else:
            raise ValueError("Ongeldige initiële state.")

        self.hashable_state = None
        self.update_hashable_state() # dit zet de state om naar een string van kleuren achter elkaar

    def update_hashable_state(self):
        self.hashable_state = ""
        for label in self.face_labels:
            for row in self.state[label]:
                self.hashable_state = "".join([self.hashable_state, *row])

    def set_hashable_state(self, hash_string):
        # hashable string meegeven
        self.hashable_state = hash_string
        self._hashable_state_to_state()

    def _hashable_state_to_state(self):
        # hashable string terug omzetten naar state methode
        hash_string = self.hashable_state
        for label in self.face_labels:
                for row in range(0,2):
                    self.state[label][row][0] = hash_string[0]
                    self.state[label][row][1] = hash_string[1]
                    if (len(hash_string) > 2):
                        hash_string = hash_string[2:]
    
    def _getCubicleList(self):
        """
        Bereken op basis van de state, de 8 cubicles en hun huidige positie. Dit is nodig om te checken
        om dit een geldige positie is.
        """
        cubicle_list = []
        # corners zijn 3 hoekpunten, die op bepaalde plaatsen liggen

        corners = [
            ("Up", 0, 1, "Left", 0, 1, "Front", 0, 0),    # Top left front corner
            ("Up", 1, 1, "Front", 0, 1, "Right", 0, 0),   # Top right front corner
            ("Up", 0, 0, "Back", 1, 0, "Left", 0, 0),     # Top left back corner
            ("Up", 0, 1, "Right", 0, 1, "Back", 0, 0),    # Top right back corner
            ("Down", 0, 0, "Front", 1, 0, "Left", 1, 1),  # Bottom left front corner
            ("Down", 0, 1, "Right", 1, 0, "Front", 1, 1), # Bottom right front corner
            ("Down", 1, 0, "Left", 1, 0, "Back", 1, 1),   # Bottom left back corner
            ("Down", 1, 1, "Back", 1, 0, "Right", 1, 1)   # Bottom right back corner
        ]

        for corner in corners:
            cubicle = tuple(self.state[corner[i]][corner[i+1]][corner[i+2]] for i in range(0, len(corner), 3))
            cubicle_list.append(cubicle)

        return cubicle_list
    
    def is_valid_state(self, state):
        """
        De state is geldig als:
            - het een dictionary is met exact de 6 juiste labels van de faces  
            - een face exact 2 lijsten bevat van 2 items, waarbij elk item een string is van 1 character
        Verder zijn er nog extra checks nodig. Een hoek-cubicle ligt vast, die 3 kleuren kunnen niet zomaar
        elke vorm aannemen. De code hieronder checkt dit
            
        """


        if not isinstance(state, dict):
            print('state not a dictionary')
            return False
        
        for label in self.face_labels:
            if label not in state:
                print('Label not in state')
                return False

            face = state[label]
            if not isinstance(face, list) or len(face) != 2:
                print('face not in correct listlike format')
                return False

            for row in face:
                if not isinstance(row, list) or len(row) != 2:
                    print('face not in correct listlike format')
                    return False
                for sticker in row:
                    if not isinstance(sticker, str) or len(sticker) != 1:
                        print('sticker is not a string of length 1')
                        return False
                
        # Check hoe vaak een kleur voorkomt, dit moet 4 keer zijn
        color_count = {}
        for face in state.values():
            for row in face:
                for sticker in row:
                    if sticker in color_count:
                        color_count[sticker] += 1
                    else:
                        color_count[sticker] = 1

        for color in color_count:
            if color_count[color] != 4: 
                print('Ongeldig aantal kleuren')
                return False

        return True

####################
### loggers en prints
####################

    def __str__(self):
        # Print de huidige state van de kubus
        return ("Rubik hashable state: " + self.hashable_state)

    def log(self, color=True):
        if not color:
            """
            Print een visuele voorstelling van de huidige state van de kubus met face (zijvlak) labels.
            """
            print("-----")
            for label in self.face_labels:
                print(f"{label}:")
                for row in self.state[label]:
                    print(" ".join(row), end="  \n")
                print()  # Newline voor volgende zijvlak

            print("-----")
        else:
            """
            Deze visualisatie print met kleuren, is iets duidelijker
            """
            rubik_color.log_cube_state_color(self.state)

####################
### helper functies
####################

    def valid_moves(self):
        # Een lijst van geldige moves
        moves = ["U", "U'", "R", "R'", "F", "F'"]
        return moves

    def get_new_states(self):
        # Genereer alle nieuw bereikbare states van de kubus
        #TODO
        pass

    def is_solved(self):
        #aangeven wanneer de kubus is opgelost
        #TODO
        pass

    def reverse_move(self, move):
        # deze functie geeft de tegengestelde move terug
        if (move in self.valid_moves()):
            if (move == "U"):
                return "U'"
            elif (move == "U'"):
                return "U"
            elif (move == "F"):
                return "F'"
            elif (move == "F'"):
                return "F"
            elif (move == "R"):
                return "R'"
            elif (move == "R'"):
                return "R"
        else:
            Warning("Ongeldige move")
            return -1

####################
### moves uitvoeren
####################

    def _rotate_face_clockwise(self,face):
        # deze helper methode gaat in een face de kleurtjes clockwise doorschuiven
        if face in self.face_labels:
            new_up = [
                [self.state[face][1][0], self.state[face][0][0]],  # Column 1 becomes Row 1 (reversed)
                [self.state[face][1][1], self.state[face][0][1]]   # Column 2 becomes Row 2 (reversed)
            ]
            self.state[face] = new_up
        else:
            print("Ongeldig face, kon niet worden gedraaid")

    def _rotate_face_counter_clockwise(self,face):
        # deze helper methode gaat in een face de kleurtjes counter-clockwise doorschuiven
        if face in self.face_labels:
            new_up = [
                [self.state["Up"][0][1], self.state["Up"][1][1]],  # Row 1 becomes Column 1 (reversed)
                [self.state["Up"][0][0], self.state["Up"][1][0]]   # Row 2 becomes Column 2 (reversed)
            ]
            self.state[face] = new_up
        else:
            print("Ongeldig face, kon niet worden gedraaid")

    def apply_move(self, move):
        # Pas een rotatie toe op de kubus
        if move == "U":
            # U move (clockwise)
            temp = self.state["Front"][0][:]
            self.state["Front"][0] = self.state["Right"][0]
            self.state["Right"][0] = self.state["Back"][0]
            self.state["Back"][0] = self.state["Left"][0]
            self.state["Left"][0] = temp
        
            # Rotate Up face clockwise
            self._rotate_face_clockwise(face="Up")

            # update hashable state
            self.update_hashable_state()


        elif move == "U'":
            
            # 1 keer draaien is zelfde als 3 keer andere kant draaien
            for _ in range(0,3):
                self.apply_move("U")

            
        elif move == "R":
            # R move (clockwise)
            temp = [self.state["Up"][0][1], self.state["Up"][1][1]]
            self.state["Up"][0][1], self.state["Up"][1][1] = self.state["Front"][0][1], self.state["Front"][1][1]
            self.state["Front"][0][1], self.state["Front"][1][1] = self.state["Down"][0][1], self.state["Down"][1][1]
            self.state["Down"][0][1], self.state["Down"][1][1] = self.state["Back"][1][0], self.state["Back"][0][0]
            self.state["Back"][0][0], self.state["Back"][1][0] = temp[1], temp[0]

            self._rotate_face_clockwise(face="Right")
            # update hashable state
            self.update_hashable_state()

        elif move == "R'":

            for _ in range(0,3):
                self.apply_move("R")

        elif move == "F":
            # Perform the F move (clockwise)
            temp = self.state["Up"][1][:]
            self.state["Up"][1] = [self.state["Left"][1][1], self.state["Left"][0][1]]
            self.state["Left"][0][1], self.state["Left"][1][1] = self.state["Down"][0][0], self.state["Down"][0][1]
            self.state["Down"][0] = [self.state["Right"][1][0], self.state["Right"][0][0]]
            self.state["Right"][0][0], self.state["Right"][1][0] = temp

            self._rotate_face_clockwise(face="Front")
            # update hashable state
            self.update_hashable_state()

        elif move == "F'":
            
            for _ in range(0,3):
                self.apply_move("F")     

    def scramble(self, number_of_moves=10):
        # gooi de kubus door mekaar door een aantal willekeurige handelingen te doen
        moves = self.valid_moves()
        for _ in range(0,number_of_moves):
            move = moves[random.randint(0, 5)]
            self.apply_move(move)
        pass

####################
### solver
####################

    def solve(self, target_state=None):
        #TODO
        pass

####################
### testing methodes 
####################

def test_one_move(cube, move):
    print("Test move: ", move)
    cube.apply_move(move)
    print("State na deze move:")
    cube.log()

def test_scrambling(cube):
    print("Test random scrambling:")
    cube.scramble(2)
    cube.log()

def test_valid_moves(cube):
    print("Test valid moves:")
    print(cube.valid_moves())

def test_valid_states(cube):
    print("Testing valid states:")
    valid_state = cube.is_valid_state(cube.state)
    print(f"Is de huidige state geldig (valid state)? {valid_state}")

    # Test met een duidelijk ongeldige state
    invalid_state = {
        "Front": [['X', 'W'], ['W', 'W']],  # ongeldige kleur 'X'
        "Back": [['Y', 'Y'], ['Y', 'Y']],
        "Up": [['R', 'R'], ['R', 'R']],
        "Down": [['O', 'O'], ['O', 'O']],
        "Right": [['G', 'G'], ['G', 'G']],
        "Left": [['B', 'B'], ['B', 'B']]
    }
    print(f"Is a state with an invalid color valid? {cube.is_valid_state(invalid_state)}")

def test_cube_initialization_with_state():
    # Maak een kubus, doe aanpassingen, sla een nieuwe kubus op
    original_cube = RubiksCube()
    moves = ["U", "R", "F"]
    for move in moves:
        original_cube.apply_move(move)

    altered_state = original_cube.state
    new_cube = RubiksCube(altered_state)

    # Controle
    if new_cube.state == altered_state:
        print("Test passed: kubus goed geïnitialiseerd.")
    else:
        print("Test failed: state kubus komt niet overeen met verwachte state.")

def test_cube_initialization_with_hashable_state():
    # Maak een kubus, doe aanpassingen, sla een nieuwe kubus op
    cube = RubiksCube()
    print('Start kubus met hashable_state GGWRBBOYRRYYOWOWOYGGWRBB')
    cube.set_hashable_state("GGWRBBOYRRYYOWOWOYGGWRBB")
    cube.log()

####################
### Main method
####################

if __name__ == "__main__":
    cube = RubiksCube()
    print("Initial state van de kubus:")
    cube.log()
    print("Textuele weergave van de waardes van de kubus:")
    cube.log(color=False)
    print("Verkorte notatie van de state: ", str(cube))
    print("\n")
    print('Is de kubus opgelost ?')
    print(cube.is_solved())

    print("Een kubus random laten draaien (in de war brengen):")
    cube.scramble(5)
    cube.log()
    print('Is de kubus opgelost ?')
    print(cube.is_solved())

    print("Hoe kan ik een kubus initialiseren van een hashable state?")
    test_cube_initialization_with_hashable_state()

    # TIP: begin met een scramble van slechts 3 stappen om je algoritme te zoeken (rekentijd < 1 seconde)
    # een grondig gescrambelde kubus duurt langer! (circa 1 minuut voor 8 stappen, verlies hier GEEN tijd mee!)
    cube.scramble(3)
    print('Is de kubus opgelost ?')
    print(cube.is_solved())

    # los de kubus op
    #TODO
    print('Is de kubus opgelost ?')
    print(cube.is_solved())
    print('Stappen om de Rubik op te lossen: ')
    