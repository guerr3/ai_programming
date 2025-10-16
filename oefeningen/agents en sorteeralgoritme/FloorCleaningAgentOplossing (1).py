import random

class FloorCleaningAgent:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.floor = [[False for _ in range(width)] for _ in range(height)]  # De vloer is initieel helemaal vuil. In een moeilijkere setting zou je ook per tegel random kunnen beslissen of deze al vuil is.
        self.current_x = 0
        self.current_y = 0
        self.number_of_steps = 0

    def clean(self, x, y):
        """
        Kuis de tegel op coordinaat (x,y)
        """
        if 0 <= x < self.width and 0 <= y < self.height:
            if self.floor[y][x] == False: 
                self.floor[y][x] = True
                print(f"Vloer gekuist op ({x}, {y})")
            else:
                print(f"De vloer op ({x}, {y}) was al proper")
        else:
            print(f"Ongeldige coordinaten: ({x}, {y})")

    def is_clean(self):
        """
        Controleer of de vloer proper is
        """
        return all(all(row) for row in self.floor)

    def clean_floor(self):
        """
        Kuis heel de vloer.
        """
        while not self.is_clean():
            self.clean(self.current_x, self.current_y)
            #self.move_randomly()
            self.move_to_next_spot()
            self.number_of_steps += 1
        print("Vloer gekuist in %d stappen." % self.number_of_steps)

    def display_floor(self):
        """
        Geef de huidige staat van de vloer weer.
        """
        for row in self.floor:
            print(" ".join(["C" if cell else "D" for cell in row]))

    def move_left(self):
        """
        Ga 1 stap naar links
        """
        if self.current_x > 0:
            self.current_x -= 1

    def move_right(self):
        """
        Ga 1 stap naar rechts
        """
        if self.current_x < self.width - 1:
            self.current_x += 1

    def move_up(self):
        """
        Ga 1 stap naar boven
        """
        if self.current_y > 0:
            self.current_y -= 1

    def move_down(self):
        """
        Ga 1 stap naar beneden
        """
        if self.current_y < self.height - 1:
            self.current_y += 1

    def move_randomly(self):
        """
        Maak een random beweging
        """
        random_state = random.randint(0,3)
        print(random_state)
        if random_state == 0:
            self.move_down()
        elif random_state == 1:
            self.move_up()
        elif random_state == 2:
            self.move_left()
        else :
            self.move_right()

    def move_to_next_spot(self):
        """
        Ga op een systematische manier door de lijst van tegels
        """
        if self.current_y == self.height - 1 and self.current_x == self.width - 1:
            print("Dit is de laatste tegel, we kunnen niet meer verder.")
        elif self.current_y % 2 == 0:  # Move right on even rows
            if self.current_x < self.width - 1:
                self.move_right()
            else:
                self.move_down()
        else:  # Move left on odd rows
            if self.current_x > 0:
                self.move_left()
            else:
                self.move_down()
        

# Example usage:
agent = FloorCleaningAgent(5, 5)
agent.display_floor()
agent.clean_floor()
agent.display_floor()
