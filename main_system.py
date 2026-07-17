from medical_record_generator import generate_record

# STEP 1: Get patient name (simulate face recognition)
def get_patient_name():
    # Later connect with your face recognition code
    return "Ravi"

# STEP 2: Get conversation (speech or text)
def get_conversation():
    print("Enter doctor-patient conversation:")
    text = input("> ")
    return text

# STEP 3: Get actions (simulate camera detection)
def detect_actions():
    # Later connect with MediaPipe/OpenCV
    return ["holding head"]

# MAIN SYSTEM
def run_system():
    print("\n🎥 Starting AI Medical System...\n")

    patient_name = get_patient_name()
    text = get_conversation()
    actions = detect_actions()

    record = generate_record(text, patient_name, actions)

    print("\n===== FINAL PATIENT MEDICAL RECORD =====")
    for key, value in record.items():
        print(f"{key}: {value}")

# RUN
if __name__ == "__main__":
    run_system()