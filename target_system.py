import random

class TargetSystem:

    def __init__(self):
        self.x = 400
        self.y = 200
        self.size = 80

    def move_target(self):
        self.x = random.randint(300, 1000)
        self.y = random.randint(100, 500)

    def check_hit(self, px, py):

        return (
            self.x < px < self.x + self.size
            and
            self.y < py < self.y + self.size
        )