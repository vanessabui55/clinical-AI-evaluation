# Lesson 4: Functions in Python

#What does this mean?
#def tells Python you’re creating a function.
#evaluate_response is the function name.
#expected and actual are inputs called parameters.
#return gives back the result.
#This is a basic rule-based evaluator. Now you can use this same function to evaluate multiple responses.

# new learning for "return" statement. There are 2 way of writing it
# 1. Directly returning a value
# 2. Storing the value in a variable and then returning the variable

# Approach 1: simple version - I felt like this one is less flexible for complex cases

def evaluate_response (expected,actual):
    if expected == actual:
        return "Correct"
    else:
        return "Incorrect"


result_1 = evaluate_response("Hypertension", "Diabetes")
result_2 = evaluate_response("Pneumonia", "Pneumonia")

print(result_1)
print(result_2)

# Approach 2: more complex version - this one is more flexible for handling structured data like dictionaries. 
# Additional learning: use for...in...when I want to repeat the same steps for each ỉtem in a collection. Use it when I have: (1) list, 
# (2) list of dictionaries, (3) dictionary, (4) string, (5) range(), (6) file lines (for line in file)

def evaluate_case(case):    
    if case["expected_diagnosis"] == case["ai_diagnosis"]:
        return f"Patient {case['patient_id']}: Correct diagnosis"
    else:
        return f"Patient {case['patient_id']}: Incorrect diagnosis"

cases = [
    {"patient_id": "CASE001", "expected_diagnosis": "Hypertension", "ai_diagnosis": "Diabetes"},
    {"patient_id": "CASE002", "expected_diagnosis": "Pneumonia", "ai_diagnosis": "Pneumonia"},
    {"patient_id": "CASE003", "expected_diagnosis": "Stroke", "ai_diagnosis": "Stroke"},
    {"patient_id": "CASE004", "expected_diagnosis": "Asthma", "ai_diagnosis": "Bronchitis"},
    {"patient_id": "CASE005", "expected_diagnosis": "CVD", "ai_diagnosis": "CVD"}
]

for case in cases:
    print(evaluate_case(case))

# new learning for "return" statement. the else part is optional if you use a single line conditional expression (ternary operator). 
# # the value will be returned directly without needing an explicit else block. so it could also be written as below:

def evaluate_case(case):    
    if case["expected_diagnosis"] == case["ai_diagnosis"]:
        return case['patient_id'], "Correct diagnosis"
    return case['patient_id'], "Incorrect diagnosis"

for case in cases: 
    print(evaluate_case(case))

# Count correct answers
correct_count = 0
for case in cases:
    if case["expected_diagnosis"] == case["ai_diagnosis"]:
        correct_count += 1
print(f"Total correct diagnoses: {correct_count}")

accuracy = correct_count / len(cases) * 100
print("Accuracy:", round(accuracy, 2), "%")


#Final additional learning: for or while?

# for when you know what you're looping over: a list, a dataset, "do this 5 times", "Check every item on this grocery list". Choose a for loop when your code needs to repeat a specific, predetermined number of times, or when you are processing a defined batch of data. Example: reading every element in an array, list, dictionary or string; executing a piece of code exactly 10, 100, N times; counting from 1 to 50, or jumping by intervals (e.g., counting by twos)
# while when you don't know how many times, and you loop until a condition changes. Your "keep asking until the answer is wrong", "keep eating until you're full" program is the example, since you can't predict when the user will get it wrong. Example: waiting for user input, reading lines from a file until you hit the end-of-file (EOF), keeping a program/game on until player clicks "quit" button.
#In simple terms: use for when you know the number of iterations, use while loop when the number of iterations depends on a dynamic condition.
# When for isn't the right tool: you only need to do something once, or you need a single decision (if) and not a repeat.
#Later, with Pandas: you'll often avoid for loops over rows, because Pandas can apply an operation to a whole column at once (df["expected"] == df["actual"]). Loops are still the foundation for understanding how that works.


#**You’ve now written a basic automated evaluation program.**
#It checks three responses, counts correct predictions, and calculates accuracy. 
#This evaluates exact string matches only. It cannot yet assess whether a clinically equivalent answer uses different wording, which is one of the reasons more advanced LLM evaluation methods are needed.