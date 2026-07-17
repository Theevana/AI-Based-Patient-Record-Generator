import cv2
import os

face_cascade = cv2.CascadeClassifier(
    "haarcascade_frontalface_default.xml"
)

patient_id = input("Enter Patient ID: ")

save_path = f"dataset/patients/{patient_id}"
os.makedirs(save_path, exist_ok=True)

cap = cv2.VideoCapture(0)
count = 0

print("📸 Capturing images... Press Q to stop")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        face_img = gray[y:y+h, x:x+w]
        count += 1

        file_name = f"{save_path}/img_{count}.jpg"
        cv2.imwrite(file_name, face_img)

        cv2.rectangle(frame, (x, y),
                      (x+w, y+h), (0, 255, 0), 2)

    cv2.imshow("Register Patient Face", frame)

    if cv2.waitKey(1) & 0xFF == ord('q') or count >= 30:
        break

cap.release()
cv2.destroyAllWindows()

print(f"✅ {count} images saved for Patient ID: {patient_id}")
