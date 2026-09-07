import cv2
from pose_detector import PoseDetector
from punch_detector import PunchDetector


def main():

    cap = cv2.VideoCapture(0)

    # Full HD Camera
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)

    detector = PoseDetector()
    punch_detector = PunchDetector()

    cv2.namedWindow("PHANTOM BOXING", cv2.WINDOW_NORMAL)
    cv2.setWindowProperty(
        "PHANTOM BOXING",
        cv2.WND_PROP_FULLSCREEN,
        cv2.WINDOW_FULLSCREEN
    )

    while True:

        success, img = cap.read()

        if not success:
            break

        img = cv2.flip(img, 1)

        # Detect Pose
        img = detector.findPose(img)

        # Get Landmarks
        lmList = detector.findPosition(img)

        punch = ""

        if lmList and len(lmList) > 16:

            # Detect Punch
            punch = punch_detector.detect(lmList)

            # Wrist markers
            cv2.circle(img, tuple(lmList[15]), 10, (255, 0, 0), -1)
            cv2.circle(img, tuple(lmList[16]), 10, (0, 0, 255), -1)

        # UI Panel
        cv2.rectangle(img, (0, 0), (350, 150), (30, 30, 30), -1)

        cv2.putText(
            img,
            "PHANTOM BOXING",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 255),
            2
        )

        cv2.putText(
            img,
            f"Punch: {punch}",
            (20, 90),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        cv2.putText(
            img,
            "Press Q to Quit",
            (20, 130),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

        cv2.imshow("PHANTOM BOXING", img)

        key = cv2.waitKey(1)

        if key & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()