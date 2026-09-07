import cv2
import mediapipe as mp

class HandDetector:

    def __init__(self):
        self.hands = mp.solutions.hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )

        self.mpDraw = mp.solutions.drawing_utils

    def findHands(self, img):

        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(imgRGB)

        if self.results.multi_hand_landmarks:

            for handLms in self.results.multi_hand_landmarks:

                self.mpDraw.draw_landmarks(
                    img,
                    handLms,
                    mp.solutions.hands.HAND_CONNECTIONS
                )

        return img

    def findPosition(self, img):

        lmList = []

        if self.results.multi_hand_landmarks:

            h, w, _ = img.shape

            for lm in self.results.multi_hand_landmarks[0].landmark:

                cx = int(lm.x * w)
                cy = int(lm.y * h)

                lmList.append([cx, cy])

        return lmList