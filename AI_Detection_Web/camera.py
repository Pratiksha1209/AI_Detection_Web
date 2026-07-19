import cv2
import numpy as np

camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

def generate_frames():
    while True:
        success, frame = camera.read()

        if not success:
            break

        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n' +
            frame +
            b'\r\n'
        )

def color_frames():

    while True:

        success, frame = camera.read()

        if not success:
            break

        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        lower_red = np.array([0,120,70])
        upper_red = np.array([10,255,255])

        mask = cv2.inRange(hsv, lower_red, upper_red)

        result = cv2.bitwise_and(frame, frame, mask=mask)

        cv2.putText(
            result,
            "RED DETECTED",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        ret, buffer = cv2.imencode('.jpg', result)

        frame_bytes = buffer.tobytes()

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n' +
            frame_bytes +
            b'\r\n'
        )
        cv2.putText(frame,
    "RED DETECTED",
    (20,50),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (0,255,0),
    2
)