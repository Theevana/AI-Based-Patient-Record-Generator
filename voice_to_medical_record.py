import speech_recognition as sr
import json
from datetime import datetime

r = sr.Recognizer()

with sr.Microphone() as source:
    print("🎤 Speak patient details now...")
    audio = r.listen(source)

try:
    text = r.recognize_google(audio)
    print("📝 Voice Input:", text)

    record = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "raw_text": text,
        "symptoms": [],
        "duration": ""
    }

    text_lower = text.lower()

    if "fever" in text_lower:
        record["symptoms"].append("fever")
    if "cough" in text_lower:
        record["symptoms"].append("cough")
    if "days" in text_lower:
        record["duration"] = "mentioned"

    with open("patient_record.json", "w") as f:
        json.dump(record, f, indent=4)

    print("✅ Medical record saved as patient_record.json")

except:
    print("❌ Could not understand audio")
