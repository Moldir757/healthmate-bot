class Tracker:

    def __init__(self, goal):
        self.goal = goal

class WaterTracker(Tracker):

    def __init__(self, goal):
        super().__init__(goal)
        self.current = 0

    def add_water(self, amount):
        self.current += amount