import cv2
import mediapipe as mp


class PoseDetector:

    def __init__(self):

        self.pose = mp.solutions.pose.Pose(
            static_image_mode=False,
            model_complexity=0,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )

        self.mpDraw = mp.solutions.drawing_utils

    def findPose(self, img):

        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        self.results = self.pose.process(imgRGB)

        if self.results.pose_landmarks:

            self.mpDraw.draw_landmarks(
                img,
                self.results.pose_landmarks,
                mp.solutions.pose.POSE_CONNECTIONS
            )

        return img

    def findPosition(self, img):

        lmList = []

        if self.results.pose_landmarks:

            h, w, _ = img.shape

            for lm in self.results.pose_landmarks.landmark:

                cx = int(lm.x * w)
                cy = int(lm.y * h)

                lmList.append([cx, cy])

        return lmList