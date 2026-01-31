import cv2

face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
smile_cascade = cv2.CascadeClassifier("haarcascade_smile.xml")

video = cv2.VideoCapture(0)

if not video.isOpened():
    raise RuntimeError("Camera not found")


def calculate_smile_percent(face_w, face_h, smile_w, smile_h):
    face_area = face_w * face_h
    smile_area = smile_w * smile_h

    ratio = smile_area / face_area
    percent = int(min(ratio * 300, 100))  # scaling for visibility
    return percent


def draw_smile_meter(frame, x, y, percent):
    font = cv2.FONT_HERSHEY_SIMPLEX
    color = (255, 0, 255)

    cv2.putText(
        frame,
        f"Smile: {percent}%",
        (x, y - 10),
        font,
        0.9,
        color,
        2,
        cv2.LINE_AA
    )


while True:
    ret, frame = video.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 5)

    for x, y, w, h in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)

        face_roi_gray = gray[y:y + h, x:x + w]
        face_roi_color = frame[y:y + h, x:x + w]

        smiles = smile_cascade.detectMultiScale(
            face_roi_gray,
            scaleFactor=1.8,
            minNeighbors=20
        )

        for sx, sy, sw, sh in smiles:
            cv2.rectangle(
                face_roi_color,
                (sx, sy),
                (sx + sw, sy + sh),
                (255, 0, 0),
                2
            )

            smile_percent = calculate_smile_percent(w, h, sw, sh)
            draw_smile_meter(frame, x, y, smile_percent)

            break

    cv2.imshow("Smile Meter", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()
