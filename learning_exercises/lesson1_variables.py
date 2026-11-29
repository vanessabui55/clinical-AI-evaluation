# Lesson 1: Variables and data types

patient_id = "CASE001"
expected_diagnosis = "Hypertension"
ai_diagnosis = "Diabetes"
response_time = 2.5
is_correct = True

print(expected_diagnosis == ai_diagnosis)

print("Patient ID:", patient_id)
print("Expected Diagnosis:", expected_diagnosis)
print("AI Diagnosis:", ai_diagnosis)
print("Response Time:", response_time)
print("Is Correct:", is_correct)

# Self-playing with Lesson 1: Create a list of expected diagnoses and check if 
# the current diagnosis (entered through Terminal) matches any of them

# %%
expected_diagnosis = [
    "Hypertension", 
    "Diabetes", 
    "Asthma", 
    "Cancer", 
    "Heart Disease", 
    "Stroke" ]

current_diagnosis = input("Enter the current diagnosis: ")

match_diagnosis = current_diagnosis in expected_diagnosis

if match_diagnosis == True:
    print("Correct! Keep going.")
    while True:
        another_diagnosis = input("Enter another diagnosis (enter exit to quit): ")
        if another_diagnosis == "exit":
            match_diagnosis = False
            print("Bye bye QUITER!")
            break
        else:
            match_diagnosis = another_diagnosis in expected_diagnosis
            if not match_diagnosis:
                print("Uh oh! Try harder!")
            else:
                print("Great job!")
else:
    print("Not correct!Bye bye, LOSER :)")



# %%
