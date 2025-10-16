import random

# ANSI color codes
COLORS = {
    "W": "\033[97m",  # Wit
    "Y": "\033[93m",  # Geel (Yellow)
    "R": "\033[31m",  # Rood
    "O": "\033[33m",  # Oranje is geen ANSI kleur, dus we gebruiken iets anders: 
    "G": "\033[92m",  # Groen
    "B": "\033[94m"   # Blauw
}

# Reset color
RESET_COLOR = "\033[0m"

def colorize_sticker(sticker):
    """ ANSI color op string met letter van de kleur"""
    return f"{COLORS.get(sticker, '')}{sticker}{RESET_COLOR}"

def log_cube_state_color(state):
    # Print met kleurtjes
    # Print 'Up' face
    for row in state["Up"]:
        print("    " + " ".join(colorize_sticker(s) for s in row))

    # Print in volgorde ('Left', 'Front', 'Right', 'Back') side by side
    for row_index in range(2):
        for face in ["Left", "Front", "Right", "Back"]:
            print(" ".join(colorize_sticker(s) for s in state[face][row_index]), end=" ")
        print()

    # Print  'Down' face
    for row in state["Down"]:
        print("    " + " ".join(colorize_sticker(s) for s in row))

def cubeIsSolved(game):
    end = {
        "Front": [['W', 'W'], ['W', 'W']],
        "Back": [['Y', 'Y'], ['Y', 'Y']],
        "Up": [['R', 'R'], ['R', 'R']],
        "Down": [['O', 'O'], ['O', 'O']],
        "Right": [['G', 'G'], ['G', 'G']],
        "Left": [['B', 'B'], ['B', 'B']]}

    if game == end:
        return True
    else:
        return False


def spel_init():
    board = [[" " for _ in range(6)] for _ in range(8)]

def print(state):
    for row1 in state["Up"]:
        print(row1)
        
    for row_index in range(2):
        for face in ["Left", "Front", "Right", "Back"]:
            print(row_index)

    for row2 in state["Down"]:
        print(row2)

if __name__ == "__main__":
    state = {
        "Front": [['W', 'Y'], ['W', 'W']],
        "Back": [['Y', 'W'], ['Y', 'Y']],
        "Up": [['R', 'R'], ['R', 'R']],
        "Down": [['O', 'O'], ['O', 'O']],
        "Right": [['G', 'G'], ['G', 'G']],
        "Left": [['B', 'B'], ['B', 'B']]
    }
    log_cube_state_color(state)

    print(state)