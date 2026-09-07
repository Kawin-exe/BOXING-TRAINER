import math


class PunchDetector:

    def __init__(self):

        self.prev_left_distance = 0
        self.prev_right_distance = 0

        self.cooldown = 0

    def distance(self, p1, p2):

        return math.sqrt(
            (p1[0] - p2[0]) ** 2 +
            (p1[1] - p2[1]) ** 2
        )

    def detect(self, lmList):

        if len(lmList) < 17:
            return ""

        if self.cooldown > 0:
            self.cooldown -= 1
            return ""

        # LEFT ARM
        left_shoulder = lmList[11]
        left_wrist = lmList[15]

        # RIGHT ARM
        right_shoulder = lmList[12]
        right_wrist = lmList[16]

        left_distance = self.distance(
            left_shoulder,
            left_wrist
        )

        right_distance = self.distance(
            right_shoulder,
            right_wrist
        )

        left_extension = (
            left_distance -
            self.prev_left_distance
        )

        right_extension = (
            right_distance -
            self.prev_right_distance
        )

        self.prev_left_distance = left_distance
        self.prev_right_distance = right_distance

        # LEFT JAB
        if left_extension > 35:

            self.cooldown = 50
            return "RIGHT JAB"

        # RIGHT JAB
        if right_extension > 35:

            self.cooldown = 50
            return "LEFT JAB"

        return ""