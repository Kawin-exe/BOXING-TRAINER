import random

class TargetSystem:

    def __init__(self):

        self.size = 80
        self.respawn()

    def respawn(self):

        self.x = random.randint(300, 1000)
        self.y = random.randint(100, 600)

    def check_hit(self, px, py):

        if (
            self.x < px < self.x + self.size
            and
            self.y < py < self.y + self.size
        ):
            self.respawn()
            return True

        return False