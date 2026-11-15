# Example of list in python
diagnoses = [
    "Hypertension",
    "Diabetes",
    "Asthma",
    "Cancer",
    "Heart Disease",
    "Stroke"
]

print(diagnoses)
print("Number of diagnoses:", len(diagnoses))
print("First diagnosis:", diagnoses[0])
print("Last diagnosis:", diagnoses[-1])
print("All diagnoses except the first:", diagnoses[1:])
print("All diagnoses except the last:", diagnoses[:-1])
print("Middle diagnoses:", diagnoses[1:-1])

# example of dictionary in python
diagnosis_counts = {
    "Hypertension": 5,
    "Diabetes": 3,
    "Asthma": 2,
    "Cancer": 1,
    "Heart Disease": 4,
    "Stroke": 2
}

print(diagnosis_counts)
print("Number of different diagnoses:", len(diagnosis_counts))
print("Count of Hypertension:", diagnosis_counts["Hypertension"])

# 2nd example of dictionary



case = {
    "patient_id": "CASE001",
    "expected_diagnosis": "Hypertension",
    "ai_diagnosis": "Diabetes",
    "response_time": [2.5, 3, 3.5],
    "is_correct": False
}

print(case)
print(case["patient_id"])
print(case["response_time"][1])


# 3rd example of dictionary

cases = [
    {
        "patient_id": "CASE001",
        "expected_diagnosis": "Hypertension",
        "ai_diagnosis": "Diabetes",
        "response_time": [2.5, 3, 3.5],
        "is_correct": False
    },
    {
        "patient_id": "CASE002",
        "expected_diagnosis": "Pneumonia",
        "ai_diagnosis": "Pneumonia",
        "response_time": [2, 2.5, 3],
        "is_correct": True
    }
]

print(cases[0]["ai_diagnosis"])
print(cases[1]["ai_diagnosis"])