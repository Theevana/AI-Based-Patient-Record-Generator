import cv2
import os
import numpy as np

dataset_path = "dataset/patients"
recognizer = cv2.face.LBPHFaceRecognizer_create()

faces = []
labels = []
label_map = {}
current_label = 0

print("🔄 Loading images...")

for patient_id in os.listdir(dataset_path):
    patient_folder = os.path.join(dataset_path, patient_id)

    if not os.path.isdir(patient_folder):
        continue

    label_map[current_label] = patient_id

    for image_name in os.listdir(patient_folder):
        image_path = os.path.join(patient_folder, image_name)

        img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        if img is None:
            continue

        faces.append(img)
        labels.append(current_label)

    current_label += 1

labels = np.array(labels)

print("🧠 Training face recognition model...")
recognizer.train(faces, labels)

recognizer.save("face_model.yml")

# Save label mapping
with open("label_map.txt", "w") as f:
    for label, patient in label_map.items():
        f.write(f"{label}:{patient}\n")

print("✅ Model trained successfully!")
print("📁 face_model.yml saved")
print("📁 label_map.txt saved")
