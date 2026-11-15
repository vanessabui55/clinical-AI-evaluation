# Lesson 3: Loops in Python

cases =[
    {
        "patient_id": "CASE001",
        "expected_diagnosis": "Hypertension",
        "ai_diagnosis": "Diabetes"
    },
    {
        "patient_id": "CASE002",
        "expected_diagnosis": "Pneumonia",
        "ai_diagnosis": "Pneumonia"
    },
    {
        "patient_id": "CASE003",
        "expected_diagnosis": "Asthma",
        "ai_diagnosis": "Asthma"
    },
    {
        "patient_id": "CASE004",
        "expected_diagnosis": "Diabetes",
        "ai_diagnosis": "Hypertension"
    },
    {
        "patient_id": "CASE005",
        "expected_diagnosis": "CVD",
        "ai_diagnosis": "CVD"
    }

]

# simple result demonstration style

for case in cases:
    if case["expected_diagnosis"] == case["ai_diagnosis"]:
        print(case['patient_id'], "Correct")
    else:
        print(case['patient_id'], "Incorrect")

# formatted result demonstration style

for case in cases:
    if case["expected_diagnosis"] == case["ai_diagnosis"]:
        print(f"Patient {case['patient_id']}: Correct diagnosis")
    else:
        print(f"Patient {case['patient_id']}: Incorrect diagnosis")