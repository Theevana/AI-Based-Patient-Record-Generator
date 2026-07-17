import re

symptom_keywords = [
    "fever", "cough", "pain", "headache", "dizziness",
    "vomiting", "nausea", "fatigue", "cold", "throat pain"
]

vital_keywords = [
    "bp", "blood pressure", "sugar", "pulse", "heart rate"
]

# ---------------- DURATION ---------------- #
def extract_duration(text):
    match = re.search(r'(\d+\s*(day|days|week|weeks|month|months))', text.lower())
    return match.group(1) if match else "Not mentioned"

# ---------------- SYMPTOMS ---------------- #
def extract_symptoms(text):
    text = text.lower()
    symptoms = []

    for word in symptom_keywords:
        if word in text:
            symptoms.append(word)

    return list(set(symptoms)) if symptoms else ["Not mentioned"]

# ---------------- VITALS ---------------- #
def extract_vitals(text):
    text = text.lower()
    vitals = []

    for word in vital_keywords:
        if word in text:
            vitals.append(word)

    return list(set(vitals)) if vitals else ["Not mentioned"]

# ---------------- MAIN FUNCTION ---------------- #
def generate_record(text, patient_name="Unknown", actions=None):

    symptoms = extract_symptoms(text)
    duration = extract_duration(text)
    vitals = extract_vitals(text)

    record = {
        "Patient Name": patient_name,
        "Symptoms": symptoms,
        "Duration": duration,
        "Vitals": vitals,
        "Observed Actions": actions if actions else ["Not detected"],
        "Diagnosis": "General checkup required",
        "Notes": text
    }

    return record