import cv2

def detect_emotion():
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    detected_emotion = "Neutral"

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Simple demo-based logic (can be replaced with AI later)
        detected_emotion = "Neutral"

        cv2.putText(frame, f"Emotion: {detected_emotion}", (30, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        cv2.imshow("Emotion Detection", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

    return detected_emotion