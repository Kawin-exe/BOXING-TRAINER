import cv2
import mediapipe as mp
import time
import random
import pyttsx3

# Voice engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()


class HandDetector:
    def __init__(self):
        self.hands = mp.solutions.hands.Hands()
        self.mpDraw = mp.solutions.drawing_utils

    def findHands(self, img):
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(imgRGB)

        if self.results.multi_hand_landmarks:
            for handLms in self.results.multi_hand_landmarks:
                self.mpDraw.draw_landmarks(
                    img, handLms, mp.solutions.hands.HAND_CONNECTIONS)
        return img

    def findPosition(self, img):
        lmList = []
        if self.results.multi_hand_landmarks:
            h, w, _ = img.shape
            for lm in self.results.multi_hand_landmarks[0].landmark:
                cx, cy = int(lm.x * w), int(lm.y * h)
                lmList.append([cx, cy])
        return lmList


def main():
    cap = cv2.VideoCapture(0)
    cap.set(3, 1280)
    cap.set(4, 720)

    detector = HandDetector()

    prev_x, prev_y = 0, 0
    score = 0
    total_attempts = 0

    target_x, target_y = 400, 200
    target_size = 100

    combo = ["JAB", "HOOK", "UPPERCUT"]
    combo_index = 0
    combo_feedback = ""
    feedback = ""
    punch_type = ""

    while True:
        success, img = cap.read()
        if not success:
            break

        img = detector.findHands(img)
        lmList = detector.findPosition(img)

        if lmList:
            x, y = lmList[12]

            dx = x - prev_x
            dy = y - prev_y
            speed = (dx**2 + dy**2) ** 0.5

            punch_type = ""

            # Punch detection
            if abs(dy) > abs(dx):
                if dy < -30:
                    punch_type = "JAB"
                elif dy > 30:
                    punch_type = "UPPERCUT"
            else:
                if abs(dx) > 30:
                    punch_type = "HOOK"

            if punch_type != "":
                total_attempts += 1
                expected = combo[combo_index]

                # Combo logic
                if punch_type == expected:
                    combo_feedback = f"{punch_type} ✅"
                    speak("Good")
                    combo_index += 1

                    if combo_index == len(combo):
                        score += 2
                        combo_feedback = "COMBO COMPLETE 🔥"
                        speak("Excellent")
                        combo_index = 0
                else:
                    combo_feedback = "WRONG MOVE ❌"
                    speak("Wrong")
                    combo_index = 0

                # Target hit
                if (target_x < x < target_x + target_size and
                        target_y < y < target_y + target_size):
                    score += 1
                    feedback = "HIT 🎯"

                    target_x = random.randint(300, 1000)
                    target_y = random.randint(100, 500)
                else:
                    feedback = "MISS ❌"

            prev_x, prev_y = x, y

            cv2.circle(img, (x, y), 10, (255, 0, 255), cv2.FILLED)

        # Accuracy
        accuracy = (score / total_attempts * 100) if total_attempts > 0 else 0

        # ---------- MODERN UI ----------
        h, w, _ = img.shape

        # Dark overlay
        overlay = img.copy()
        cv2.rectangle(overlay, (0, 0), (w, h), (20, 20, 20), -1)
        img = cv2.addWeighted(overlay, 0.4, img, 0.6, 0)

        # Left panel
        cv2.rectangle(img, (0, 0), (300, h), (30, 30, 30), -1)

        cv2.putText(img, "BOXING TRAINER", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)

        cv2.putText(img, f'Score: {score}', (20, 90),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        cv2.putText(img, f'Accuracy: {int(accuracy)}%', (20, 130),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

        cv2.putText(img, f'Attempts: {total_attempts}', (20, 170),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 200), 2)

        cv2.putText(img, "COMBO", (20, 220),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 255), 2)

        cv2.putText(img, " - ".join(combo), (20, 250),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

        cv2.putText(img, f'Step: {combo_index+1}', (20, 280),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

        # Center feedback
        cv2.putText(img, feedback, (w//2 - 100, 80),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)

        cv2.putText(img, combo_feedback, (w//2 - 150, 120),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        # Punch display
        cv2.putText(img, punch_type, (w//2 - 80, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 3)

        # Target
        cx = target_x + target_size // 2
        cy = target_y + target_size // 2

        cv2.circle(img, (cx, cy), target_size, (0, 255, 255), 2)
        cv2.rectangle(img,
                      (target_x, target_y),
                      (target_x + target_size, target_y + target_size),
                      (0, 255, 0), 2)

        cv2.line(img, (cx - 20, cy), (cx + 20, cy), (0, 255, 255), 2)
        cv2.line(img, (cx, cy - 20), (cx, cy + 20), (0, 255, 255), 2)

        cv2.imshow("Boxing Trainer Pro UI", img)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()