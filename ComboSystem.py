class ComboSystem:

    def __init__(self):

        self.combo = ["JAB", "HOOK", "UPPERCUT"]
        self.step = 0

    def check(self, punch):

        if punch == self.combo[self.step]:

            self.step += 1

            if self.step == len(self.combo):

                self.step = 0
                return "COMBO"

            return "GOOD"

        self.step = 0
        return "WRONG"