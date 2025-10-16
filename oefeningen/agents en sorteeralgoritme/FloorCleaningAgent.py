class FloorCleaningAgent:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.floor = [[False for _ in range(width)] for _ in range(height)]  # Initialize the floor as dirty
        self.current_x = 0
        self.current_y = 0

    def clean(self, x, y):
        """
        Kuis de tegel op coordinaat (x,y)
        """
        pass

    def is_clean(self):
        """
        Controleer of de vloer proper is
        """
        pass

    def clean_floor(self):
        """
        Kuis heel de vloer.
        """
        pass

    def display_floor(self):
        """
        Geef de huidige staat van de vloer weer. C staat voor clean, D voor cirty
        """
        for row in self.floor:
            print(" ".join(["C" if cell else "D" for cell in row]))

    def move_left(self):
        """
        Ga 1 stap naar links
        """
        pass

    def move_right(self):
        """
        Ga 1 stap naar rechts
        """
        pass

    def move_up(self):
        """
        Ga 1 stap naar boven
        """
        pass

    def move_down(self):
        """
        Ga 1 stap naar beneden
        """
        pass

    def move_randomly(self):
        """
        Maak een random beweging (optioneel)
        """
        pass

    def move_to_next_spot(self):
        """
        Ga op een systematische manier door de lijst van tegels
        """
        pass
        

# Example usage:
agent = FloorCleaningAgent(5, 5)
agent.display_floor()
agent.clean_floor()
agent.display_floor()