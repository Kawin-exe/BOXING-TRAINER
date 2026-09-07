class ComboSystem:

    def __init__(self):

        self.combo = [
            "JAB",
            "HOOK",
            "UPPERCUT"
        ]

        self.index = 0

    def check(self, punch):

        expected = self.combo[self.index]

        if punch == expected:

            self.index += 1

            if self.index == len(self.combo):

                self.index = 0
                return "COMPLETE"

            return "GOOD"

        self.index = 0
        return "WRONG"