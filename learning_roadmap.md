**STEP-BY-STEP BEGINNER’S GUIDE TO AI EVALUATION ENGINEERING**

Since you already have VS Code installed, you’re ready to start learning Python and building your first AI evaluation project.

I’m going to explain this assuming you have very limited programming experience, even though you already have some exposure to Python and SQL.

My goal is for you to understand what you’re doing, not simply copy code without knowing how it works.

By the end of the first month, you should have a small project that you can show to potential employers.

## 📍 Progress tracker (updated by comparing roadmap to actual project files)

| Area | Status |
|------|--------|
| Setup (Python, VS Code, extension, hello.py) | ✅ Done |
| Lesson 1 — Variables & data types | ✅ Done (exceeded — extra self-directed practice) |
| Lesson 2 — Lists & dictionaries | ✅ Core concepts done |
| "Cases" list-of-dictionaries exercise (fictional cases incl. "Pneumonia") | ✅ Done (5-case list in `lesson3_loop.py` and `lesson4_functions.py`) |
| Lesson 3 — Loops & conditionals | ✅ Done (`lesson3_loop.py`: for + if/else, plain and f-string output) |
| Lesson 4 — Functions | ✅ Done (`lesson4_functions.py`: `def`, `return`, function used inside a loop, correct-count) |
| Accuracy calculation across 5 cases | ✅ Done (`lesson4_functions.py` prints accuracy as a rounded percentage) |
| GitHub account/repository/upload | ✅ Done (private repo `clinical-AI-eval`, Week 1 files uploaded) |
| Week 2 (Pandas, CSV, JSON, SQL) | 🟡 In progress (Pandas installed; CSV/JSON/SQL not started) |
| Week 3 (metrics, error analysis) | ❌ Not started |
| Week 4 (pytest, model comparison, README) | ❌ Not started |

See the **Week 1 checklist** below for detailed, item-by-item notes.

## First, what exactly are you building?

Your first project will be called:

**Clinical AI Evaluation Toolkit**

Imagine you are testing an AI system that summarizes clinical documentation. You want to determine whether its responses are accurate, complete, and consistent with the information provided.

You will create a small Python program that can:

1.  Read a dataset containing clinical AI responses.

2.  Compare those responses with expected information.

3.  Calculate basic performance metrics.

4.  Identify and categorize errors.

5.  Compare two versions of an AI system.

6.  Generate an evaluation report automatically.

This is a beginner-level simulation of the work performed by AI Evaluation Engineers. You won’t need a real clinical AI system, patient information, or paid AI APIs.

## Your first month at a glance

| Week 1 — Python | Week 2 — Data    | Week 3 — Metrics | Week 4 — Testing   |
|-----------------|------------------|------------------|--------------------|
| Write code      | Read and analyze | Evaluate quality | Automate and share |

Recommended commitment: 6–8 hours each week, divided into four study sessions.

# Week 1 — Set up your tools and understand Python

**START HERE**

Weekly objective: You can write and run small Python programs in VS Code, understand core Python structures, and create your first GitHub repository.

## Task 1. Set up Python, VS Code, and GitHub

### Step 1 — Understand the tools

You will use four tools throughout your learning.

| Tool    | What it does                               | Cost                |
|---------|--------------------------------------------|---------------------|
| Python  | Programming language you will learn        | Free                |
| VS Code | Application where you write and run code   | Free                |
| Git     | Tracks changes to your code                | Free                |
| GitHub  | Stores and shares code repositories online | Free plan available |

**Do you need to pay for GitHub? No.**

GitHub offers a free account with unlimited public and private repositories. You do not need GitHub Pro, Copilot Pro, or any paid subscription for this roadmap. I recommend using the free plan for the entire first month.

### Step 2 — Check whether Python is installed

You have VS Code, but VS Code and Python are two different things. Installing VS Code does not automatically install the Python interpreter.

7.  Open VS Code.

8.  At the top menu, click Terminal → New Terminal.

9.  A panel will appear at the bottom.

10. Type the following command:

| py --version |
|--------------|

Press Enter. If Python is installed, you should see something similar to:

| Python 3.14.0 |
|---------------|

Your version number might be different, which is fine. If Python is not recognized or cannot be found, visit the official download page and install a supported Python version. Follow the installer’s instructions, restart VS Code, and try again.

Python download — https://www.python.org/downloads/

### Step 3 — Install the Python extension in VS Code

11. Open VS Code.

12. Click the Extensions icon on the left sidebar (or press Ctrl + Shift + X).

13. Search for Python.

14. Find the extension published by Microsoft.

15. Click Install.

The extension helps VS Code understand Python code, provides suggestions, highlights errors, and lets you run Python programs.

Now press Ctrl + Shift + P, type Python: Select Interpreter, and select your installed Python version.

### Step 4 — Create your first project folder

16. Open File Explorer on Windows.

17. Go to Documents.

18. Create a folder named AI-Evaluation-Learning.

19. Inside it, create another folder named clinical-ai-evaluation.

20. Open VS Code.

21. Click File → Open Folder.

22. Select clinical-ai-evaluation.

Your folder structure should now look like this:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>Documents/</p>
<p>└── AI-Evaluation-Learning/</p>
<p>└── clinical-ai-evaluation/</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

This is your project workspace. All your code and evaluation datasets will go here.

### Step 5 — Write and run your first Python program

23. Inside VS Code, click the New File icon in the Explorer panel.

24. Name your file hello.py.

25. Copy the following code into the file:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>print("Hello, AI Evaluation Engineer!")</p>
<p>name = "Vanessa"</p>
<p>print("Welcome to Python,", name)</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

26. Save the file by pressing Ctrl + S.

27. Click the triangular Run Python File button at the top-right of the editor.

You should see:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>Hello, AI Evaluation Engineer!</p>
<p>Welcome to Python, Vanessa</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

If you see those messages, congratulations — you’ve successfully run your first Python program.

**Mini-checkpoint**

☑ Python is installed and its version is displayed

☑ The Microsoft Python extension is installed

☑ My project folder is open in VS Code

☑ I successfully ran hello.py

## Task 2. Learn Python functions, loops, dictionaries and data structures

This is where I want you to spend most of Week 1. You do not need to learn every Python concept immediately. Focus on the concepts that will allow you to build your evaluation tool.

| Order | Topic                    | Why                              |
|-------|--------------------------|----------------------------------|
| 1     | Variables and data types | Store information                |
| 2     | Lists and dictionaries   | Organize evaluation datasets     |
| 3     | Loops and conditionals   | Process multiple AI responses    |
| 4     | Functions                | Create reusable evaluation logic |

### Lesson 1 — Variables and data types (45 minutes)

A variable stores information that you can use later. For example, imagine you’re evaluating an AI-generated clinical summary. Create a new file named lesson1_variables.py. Copy this code:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>patient_id = "CASE001"</p>
<p>expected_diagnosis = "Hypertension"</p>
<p>ai_diagnosis = "Hypertension"</p>
<p>response_time = 2.5</p>
<p>is_correct = True</p>
<p>print(patient_id)</p>
<p>print(expected_diagnosis)</p>
<p>print(ai_diagnosis)</p>
<p>print(response_time)</p>
<p>print(is_correct)</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Run the code. What does each line mean?

| Code           | Explanation                                       |
|----------------|---------------------------------------------------|
| patient_id     | A variable containing a fictional case identifier |
| "Hypertension" | A string — text surrounded by quotation marks     |
| 2.5            | A float — a number with a decimal                 |
| True           | A Boolean — a true/false value                    |
| print()        | Displays something in the terminal                |

**Practice exercise:**

Change ai_diagnosis to "Diabetes", run the program again, and observe the output. Then add:

| print(expected_diagnosis == ai_diagnosis) |
|-------------------------------------------|

You should see False, because the two diagnosis strings are different. The == operator compares whether two values are equal. This is your first example of checking an AI response against an expected answer.

### Lesson 2 — Lists and dictionaries (60 minutes)

A list stores multiple items in one variable. Create lesson2_data_structures.py.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>diagnoses = [</p>
<p>"Hypertension",</p>
<p>"Diabetes",</p>
<p>"Asthma"</p>
<p>]</p>
<p>print(diagnoses)</p>
<p>print(diagnoses[0])</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

The output of diagnoses\[0\] is:

| Hypertension |
|--------------|

Python counts list positions starting from zero. A dictionary stores information using keys and values. For example:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>case = {</p>
<p>"id": "CASE001",</p>
<p>"expected": "Hypertension",</p>
<p>"ai_response": "Diabetes",</p>
<p>"is_correct": False</p>
<p>}</p>
<p>print(case["id"])</p>
<p>print(case["ai_response"])</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

You can think of a dictionary as a single row of information in a clinical dataset.

| Key         | Value        |
|-------------|--------------|
| id          | CASE001      |
| expected    | Hypertension |
| ai_response | Diabetes     |
| is_correct  | False        |

Now let’s combine a list and dictionaries.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>cases = [</p>
<p>{</p>
<p>"id": "CASE001",</p>
<p>"expected": "Hypertension",</p>
<p>"ai_response": "Hypertension"</p>
<p>},</p>
<p>{</p>
<p>"id": "CASE002",</p>
<p>"expected": "Diabetes",</p>
<p>"ai_response": "Asthma"</p>
<p>}</p>
<p>]</p>
<p>print(cases[0]["ai_response"])</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

This is a very important structure to understand. Later, your evaluation datasets will contain many records in this format.

**Your exercise:**

Add a third case with the diagnosis "Pneumonia" and print its AI response.

### Lesson 3 — Loops and conditional statements (60 minutes)

A loop tells Python to repeat an action. For example, rather than manually reviewing every AI response, you can instruct Python to check them automatically. Create lesson3_loops.py.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>cases = [</p>
<p>{</p>
<p>"id": "CASE001",</p>
<p>"expected": "Hypertension",</p>
<p>"ai_response": "Hypertension"</p>
<p>},</p>
<p>{</p>
<p>"id": "CASE002",</p>
<p>"expected": "Diabetes",</p>
<p>"ai_response": "Asthma"</p>
<p>},</p>
<p>{</p>
<p>"id": "CASE003",</p>
<p>"expected": "Pneumonia",</p>
<p>"ai_response": "Pneumonia"</p>
<p>}</p>
<p>]</p>
<p>for case in cases:</p>
<p>if case["expected"] == case["ai_response"]:</p>
<p>print(case["id"], "Correct")</p>
<p>else:</p>
<p>print(case["id"], "Incorrect")</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Expected output:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>CASE001 Correct</p>
<p>CASE002 Incorrect</p>
<p>CASE003 Correct</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Let’s break down the logic:

- for case in cases: means go through each case, one at a time.

- if checks whether a condition is true.

- else describes what happens if the condition is false.

- print() displays the evaluation result.

Notice how the code is indented. In Python, indentation identifies which instructions belong to the loop or conditional statement.

**Practice exercise:**

Add two more fictional cases. Make one correct and one incorrect. Run the program and check whether it correctly identifies all five cases.

### Lesson 4 — Functions (60 minutes)

Functions are one of the most important programming concepts for AI evaluation engineering. A function is a reusable piece of code that performs a specific task. Instead of rewriting your evaluation logic every time, you can create a function and call it whenever you need it. Create lesson4_functions.py.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>def evaluate_response(expected, actual):</p>
<p>if expected == actual:</p>
<p>return "Correct"</p>
<p>else:</p>
<p>return "Incorrect"</p>
<p>result1 = evaluate_response(</p>
<p>"Hypertension",</p>
<p>"Hypertension"</p>
<p>)</p>
<p>result2 = evaluate_response(</p>
<p>"Diabetes",</p>
<p>"Asthma"</p>
<p>)</p>
<p>print(result1)</p>
<p>print(result2)</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Expected output:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>Correct</p>
<p>Incorrect</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

What does this mean?

- def tells Python you’re creating a function.

- evaluate_response is the function name.

- expected and actual are inputs called parameters.

- return gives back the result.

This is a basic rule-based evaluator. Now you can use this same function to evaluate multiple responses.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>def evaluate_response(expected, actual):</p>
<p>return expected == actual</p>
<p>cases = [</p>
<p>{"expected": "Hypertension", "actual": "Hypertension"},</p>
<p>{"expected": "Diabetes", "actual": "Asthma"},</p>
<p>{"expected": "Pneumonia", "actual": "Pneumonia"}</p>
<p>]</p>
<p>correct_count = 0</p>
<p>for case in cases:</p>
<p>if evaluate_response(case["expected"], case["actual"]):</p>
<p>correct_count += 1</p>
<p>accuracy = correct_count / len(cases) * 100</p>
<p>print("Accuracy:", round(accuracy, 2), "%")</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Expected output:

| Accuracy: 66.67 % |
|-------------------|

**You’ve now written a basic automated evaluation program.**

It checks three responses, counts correct predictions, and calculates accuracy. This evaluates exact string matches only. It cannot yet assess whether a clinically equivalent answer uses different wording, which is one of the reasons more advanced LLM evaluation methods are needed.

## Task 3. Create your GitHub repository

Estimated time: 30–45 minutes

### Step 1 — Create a free account

Go to GitHub sign-up and follow the registration process using your preferred email address. Select the Free plan. You do not need to enter payment information for a standard free repository.

GitHub sign-up — https://github.com/signup

### Step 2 — Create a repository

A repository is essentially an online folder that stores your programming project and its revision history.

28. Log into GitHub.

29. Click the + menu in the top-right corner.

30. Select New repository.

31. Enter these details:

| Setting         | Recommended value                                                                                 |
|-----------------|---------------------------------------------------------------------------------------------------|
| Repository name | clinical-ai-evaluation                                                                            |
| Description     | Python-based clinical AI evaluation toolkit for testing accuracy, quality, and model performance. |
| Visibility      | Private — recommended while learning                                                              |
| Add README      | Yes                                                                                               |
| Add .gitignore  | Python                                                                                            |

Click Create repository. Now you have your first GitHub repository.

### Step 3 — Upload your Python files

For your first week, you can upload files directly through the GitHub website without using Git commands.

32. Open the repository you created.

33. Click Add file → Upload files (the location of this option may vary slightly).

34. Select your four lesson files and hello.py from your computer.

35. Add a commit message such as Add first Python lessons.

36. Click Commit changes.

A commit is a saved version of your project. Later, you’ll learn to synchronize your local VS Code project with GitHub using Git. You don’t need to master that during your first week.

Official repository creation instructions — https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository

Keep the repository private for now, and don’t upload real patient data, internal workplace documents, passwords, or API keys.

## Your Week 1 learning schedule

| Session   | Time        | Tasks                                                                                                           |
|-----------|-------------|-----------------------------------------------------------------------------------------------------------------|
| Session 1 | 90 minutes  | Verify or install Python; install Microsoft Python extension; create folder and run hello.py; complete Lesson 1 |
| Session 2 | 90 minutes  | Complete Lesson 2; add fictional clinical cases; retrieve dictionary values                                     |
| Session 3 | 120 minutes | Complete Lessons 3 and 4; calculate accuracy across five fictional cases                                        |
| Session 4 | 90 minutes  | Create free GitHub account and private repository; upload exercises; review without copying                     |

**Week 1 checklist (13 tasks)**

_Last reviewed against actual project files — see status notes below._

☑ Verify or install Python

☑ Install the Microsoft Python extension

☑ Create the project folder and run hello.py

☑ Complete Lesson 1 — Variables _(done and exceeded — `lesson1_variables.py` also adds self-directed practice with lists, loops, `input()`, and `while True` / `break` ahead of schedule)_

☑ Complete Lesson 2 — Lists and dictionaries _(core list/dictionary concepts done in `lesson2_data_structures.py`, including extra slicing practice not required by the lesson)_

☑ Add fictional clinical cases _(done — `cases = [{...}]` list of dictionaries with 5 cases, including Pneumonia, in `lesson3_loop.py` and `lesson4_functions.py`; `lesson2_data_structures.py` has a 2-case version)_

☑ Practice retrieving dictionary values _(done — e.g. `diagnosis_counts["Hypertension"]`, `case["response_time"][1]`, `cases[0]["ai_diagnosis"]`)_

☑ Complete Lesson 3 — Loops and conditionals _(done — `lesson3_loop.py` loops over 5 cases with if/else, in simple and f-string output styles; `while` loop with `break` practiced in `lesson1_variables.py`)_

☑ Complete Lesson 4 — Functions _(done — `lesson4_functions.py` defines `evaluate_response` and `evaluate_case`, uses `return`, calls functions inside loops, and counts correct answers; includes your own notes on `return` and `for` vs `while`)_

☑ Calculate accuracy across five fictional cases _(done — `lesson4_functions.py` computes `accuracy = correct_count / len(cases) * 100` and prints it rounded; 3 of 5 correct = 60.0 %)_

☑ Create a free GitHub account _(done — account `vanessabui55`)_

☑ Create the private repository _(done — `clinical-AI-eval`, private)_

☑ Upload the completed Python exercises and review each exercise without copying the solution _(done — `lesson1_variables.py` through `lesson4_functions.py`, plus `.gitignore` and `README.md` uploaded)_

You are ready for Week 2 when you can independently create a dictionary, write a loop to check five responses, create a function, and run a Python file in VS Code.

**Week 1 readiness (from file review):** ☑ dictionary ☑ loop over five responses ☑ function ☑ run a Python file. All Week 1 tasks are complete, including the GitHub steps.

# Week 2 — Learn to work with evaluation datasets

Weekly objective: Learn to read and analyze clinical AI evaluation data using Python and Pandas. Week 1 involved typing data directly into your Python code. In Week 2, you’ll start working with data stored in separate files, which is much closer to how real evaluation projects operate.

## Task 1. Learn Pandas, CSV, JSON and basic SQL

Recommended time: 2 hours

### Step 1 — Learn what each tool does

| Tool or format | Purpose                                  | Example                                 |
|----------------|------------------------------------------|-----------------------------------------|
| CSV            | Stores data in a table                   | 30 clinical test cases                  |
| JSON           | Stores structured information            | AI responses and evaluation metadata    |
| Pandas         | Python library for manipulating datasets | Calculate performance by scenario       |
| SQL            | Language for querying databases          | Retrieve cases with incorrect responses |

Start with CSV and Pandas. JSON and SQL can be introduced later in the week.

### Step 2 — Install Pandas

Open your project folder in VS Code. Press Ctrl + Shift + P, search for Python: Create Environment, choose Venv, and select your Python interpreter.

This creates a project-specific environment named .venv, which keeps the libraries for this project separate from other Python projects. Open a new terminal in VS Code and enter:

| python -m pip install pandas |
|------------------------------|

If python isn’t recognized, use:

| py -m pip install pandas |
|--------------------------|

When using a virtual environment, check that VS Code is using that environment’s Python interpreter.

Official VS Code Python tutorial — https://code.visualstudio.com/docs/python/python-tutorial

### Step 3 — Create your first CSV dataset

In VS Code, create a file named clinical_cases.csv. Paste this content:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>case_id,category,expected,ai_response</p>
<p>CASE001,Diagnosis,Hypertension,Hypertension</p>
<p>CASE002,Diagnosis,Diabetes,Asthma</p>
<p>CASE003,Diagnosis,Pneumonia,Pneumonia</p>
<p>CASE004,Diagnosis,Asthma,Asthma</p>
<p>CASE005,Diagnosis,Diabetes,Hypertension</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Save the file. You’ve now created a simple evaluation dataset with five fictional cases.

### Step 4 — Read your dataset using Pandas

Create a Python file named analyze_cases.py.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>import pandas as pd</p>
<p># Load the CSV file</p>
<p>df = pd.read_csv("clinical_cases.csv")</p>
<p># Display the first five rows</p>
<p>print(df.head())</p>
<p># Count the number of cases</p>
<p>print("Total cases:", len(df))</p>
<p># Compare AI responses with expected answers</p>
<p>df["correct"] = (</p>
<p>df["expected"] == df["ai_response"]</p>
<p>)</p>
<p># Calculate exact-match accuracy</p>
<p>accuracy = df["correct"].mean() * 100</p>
<p>print("Accuracy:", round(accuracy, 2), "%")</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Run it. Expected final output:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>Total cases: 5</p>
<p>Accuracy: 60.0 %</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

You have now used Pandas to evaluate a dataset. For extra practice, change one of the incorrect AI responses to match its expected answer. Run the program again and observe what happens to accuracy.

## Task 2. Expand your dataset to 30 fictional clinical cases

Recommended time: 60–90 minutes

Open clinical_cases.csv and expand it from five to 30 rows. Use several categories, such as:

- Diagnosis extraction

- Medication name extraction

- Allergy identification

- Follow-up instruction identification

For example:

| Case ID | Category   | Expected   | AI response |
|---------|------------|------------|-------------|
| CASE006 | Medication | Metformin  | Metformin   |
| CASE007 | Allergy    | Penicillin | No allergy  |
| CASE008 | Follow-up  | 2 weeks    | 2 weeks     |

Include a mix of correct and incorrect responses. For now, make the expected answers short and unambiguous so that exact-match comparison is meaningful. These are fictional classification and extraction examples, not clinical decision-making or treatment recommendations.

To practice JSON, create example_case.json:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>{</p>
<p>"case_id": "CASE001",</p>
<p>"category": "Diagnosis",</p>
<p>"expected": "Hypertension",</p>
<p>"ai_response": "Hypertension"</p>
<p>}</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

And read it using Python:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>import json</p>
<p>with open("example_case.json", encoding="utf-8") as file:</p>
<p>case = json.load(file)</p>
<p>print(case["expected"])</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

### Step 3 — Learn one basic SQL query

Since your focus is Python, you don’t need to set up a full database server yet. You can learn SQL using the free SQLBolt interactive exercises. Practice selecting rows, filtering with WHERE, and grouping results.

SQLBolt interactive exercises — https://sqlbolt.com/

A later SQL query against an evaluation table might look like this:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>SELECT *</p>
<p>FROM evaluation_results</p>
<p>WHERE correct = 0;</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

This asks a database to return the cases marked incorrect. The example assumes you have a table named evaluation_results containing a correct field.

## Task 3. Analyze your 30 cases

Recommended time: 90 minutes

Update analyze_cases.py to calculate accuracy for each category. Add:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>category_accuracy = (</p>
<p>df.groupby("category")["correct"].mean() * 100</p>
<p>)</p>
<p>print(category_accuracy)</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

You should now see the percentage of correct responses for each category. This begins to answer a more meaningful evaluation question: Does the AI perform worse on certain clinical information extraction tasks than others?

**Week 2 completion criteria**

☑ Created a project-specific Python environment _(done — `.venv` created with Python 3.13 after Smart App Control blocked Pandas under Python 3.15)_

☑ Installed Pandas successfully _(done — pandas 3.1.1 confirmed via `python -c "import pandas; print(pandas.__version__)"`)_

☐ Created a CSV file and expanded it to 30 fictional cases

☐ Created and read a simple JSON file

☐ Completed introductory SQL filtering exercises

☐ Calculated overall exact-match accuracy

☐ Calculated accuracy by evaluation category

# Week 3 — Learn evaluation metrics and analyze errors

Weekly objective: Go beyond a single accuracy score and produce a useful evaluation report.

## Task 1. Learn precision, recall and F1

Recommended time: 90 minutes

These metrics are especially useful when evaluating classification tasks. For example, imagine an AI system that identifies whether a clinical note contains an allergy mention. The reference label is determined in advance, and the AI predicts either Yes or No.

**Example: Allergy mention detection**

| Actual / Predicted | AI says Yes | AI says No |
|--------------------|-------------|------------|
| Actually Yes       | TP = 8      | FN = 2     |
| Actually No        | FP = 3      | TN = 7     |

TP = true positive; FP = false positive; FN = false negative; TN = true negative.

Precision = TP / (TP + FP) = 8 / 11 = 72.7%

Recall = TP / (TP + FN) = 8 / 10 = 80%

F1 = 2 × Precision × Recall / (Precision + Recall) ≈ 76.2%

Precision tells you how often a positive AI prediction is correct. Recall tells you how many actual positive cases the AI identifies. F1 combines both measurements.

Create a file named classification_metrics.py:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>tp = 8</p>
<p>fp = 3</p>
<p>fn = 2</p>
<p>tn = 7</p>
<p>precision = tp / (tp + fp)</p>
<p>recall = tp / (tp + fn)</p>
<p>f1 = 2 * precision * recall / (precision + recall)</p>
<p>accuracy = (tp + tn) / (tp + fp + fn + tn)</p>
<p>print("Precision:", round(precision, 3))</p>
<p>print("Recall:", round(recall, 3))</p>
<p>print("F1:", round(f1, 3))</p>
<p>print("Accuracy:", round(accuracy, 3))</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Practice changing the numbers and observing how the metrics change. Keep this binary classification example separate from your multi-category exact-match exercise until you’re comfortable with both.

## Task 2. Build two rule-based evaluation metrics

Recommended time: 90 minutes

For your first toolkit, I recommend:

**Metric 1: Exact-match correctness.**

Does the AI response exactly match the expected answer?

**Metric 2: Response completeness.**

Does the response contain all required information elements?

Create evaluation_metrics.py:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>def exact_match(expected, actual):</p>
<p>return expected.strip().lower() == actual.strip().lower()</p>
<p>def completeness(required_terms, actual):</p>
<p>if not required_terms:</p>
<p>raise ValueError("Required terms cannot be empty")</p>
<p>actual = actual.lower()</p>
<p>matched = sum(</p>
<p>1 for term in required_terms</p>
<p>if term.lower() in actual</p>
<p>)</p>
<p>return matched / len(required_terms)</p>
<p>response = "The patient has hypertension and diabetes."</p>
<p>print("Exact match:", exact_match(</p>
<p>"Hypertension", response</p>
<p>))</p>
<p>print("Completeness:", completeness(</p>
<p>["hypertension", "diabetes"],</p>
<p>response</p>
<p>))</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

The completeness result should be 1.0, because both required terms appear in the response. This simple completeness metric relies on text matching. It can produce misleading results when a response negates a term or uses a different expression. Document that limitation in your project.

## Task 3. Generate an error analysis report

Recommended time: 90 minutes

Use your 30-case CSV file and identify cases in which the AI output is incorrect. Add this to analyze_cases.py, after the code you wrote in Week 2:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p># Identify cases with incorrect responses</p>
<p>errors = df[df["correct"] == False].copy()</p>
<p># Categorize errors</p>
<p>errors["error_type"] = "Incorrect extraction"</p>
<p># Count errors by category</p>
<p>error_summary = errors.groupby(</p>
<p>"category"</p>
<p>).size()</p>
<p>print("Errors by category:")</p>
<p>print(error_summary)</p>
<p># Export detailed errors</p>
<p>errors.to_csv("error_report.csv", index=False)</p>
<p># Export summary</p>
<p>error_summary.to_csv("error_summary.csv")</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

This labels all detected exact-match errors as incorrect extraction. It does not yet distinguish omissions, substitutions, or unsupported additions. Your next learning exercise should be to manually review the errors and add meaningful error categories.

**Week 3 completion criteria**

☐ Understand accuracy, precision, recall and F1

☐ Write Python code to calculate classification metrics

☐ Implement exact-match evaluation

☐ Implement required-term completeness evaluation

☐ Generate a list of failed cases

☐ Review and categorize failure patterns

☐ Export an error analysis report

# Week 4 — Automate testing and publish your project

Weekly objective: Make your evaluation toolkit reproducible, compare results across model versions, and document your findings.

## Task 1. Write automated tests using pytest

Recommended time: 90 minutes

So far, you’ve manually run Python scripts to see whether they work. Automated tests help you check whether your evaluation code behaves as expected whenever you make changes.

First, install pytest in your project environment:

| python -m pip install pytest |
|------------------------------|

Create a file named test_evaluation.py:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>from evaluation_metrics import exact_match, completeness</p>
<p>def test_exact_match_correct():</p>
<p>assert exact_match(</p>
<p>"Hypertension",</p>
<p>"hypertension"</p>
<p>) is True</p>
<p>def test_exact_match_incorrect():</p>
<p>assert exact_match(</p>
<p>"Hypertension",</p>
<p>"Diabetes"</p>
<p>) is False</p>
<p>def test_completeness():</p>
<p>score = completeness(</p>
<p>["hypertension", "diabetes"],</p>
<p>"Patient has hypertension and diabetes"</p>
<p>)</p>
<p>assert score == 1.0</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Now open the terminal and enter:

| python -m pytest |
|------------------|

If everything is configured correctly, pytest should report that the three tests passed. What you just accomplished: You wrote automated tests to validate that your evaluation functions work as intended. This is a small but important step toward evaluation engineering.

## Task 2. Compare two simulated AI model versions

Recommended time: 90 minutes

Now you’ll evaluate whether an updated AI model performs better than an earlier version. In your CSV file, add a new column called ai_response_v2. Your dataset might look like this:

| Case ID | Expected     | AI version 1 | AI version 2 |
|---------|--------------|--------------|--------------|
| CASE001 | Hypertension | Hypertension | Hypertension |
| CASE002 | Diabetes     | Asthma       | Diabetes     |
| CASE003 | Pneumonia    | Pneumonia    | Pneumonia    |
| CASE004 | Asthma       | Asthma       | Asthma       |
| CASE005 | Diabetes     | Hypertension | Diabetes     |

For consistency, rename your existing ai_response column to ai_response_v1. Save the updated dataset. Then create compare_models.py:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>import pandas as pd</p>
<p>df = pd.read_csv("clinical_cases.csv")</p>
<p># Evaluate version 1</p>
<p>df["v1_correct"] = (</p>
<p>df["expected"] == df["ai_response_v1"]</p>
<p>)</p>
<p># Evaluate version 2</p>
<p>df["v2_correct"] = (</p>
<p>df["expected"] == df["ai_response_v2"]</p>
<p>)</p>
<p>v1_accuracy = df["v1_correct"].mean() * 100</p>
<p>v2_accuracy = df["v2_correct"].mean() * 100</p>
<p>print("Version 1 accuracy:", round(v1_accuracy, 2))</p>
<p>print("Version 2 accuracy:", round(v2_accuracy, 2))</p>
<p>improvement = v2_accuracy - v1_accuracy</p>
<p>print("Change in percentage points:", round(improvement, 2))</p>
<p>df.to_csv("model_comparison_results.csv", index=False)</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Now you can see whether version 2 performs better on your test dataset. Remember that you’re comparing simulated responses. The result is a demonstration of evaluation logic, not evidence that a real clinical AI system improved. For a future project, you can replace the simulated versions with outputs from two real, appropriately authorized AI system configurations.

## Task 3. Create your README file

Recommended time: 60 minutes

A README is the document that explains what your GitHub project does. It is often the first thing a potential employer sees when reviewing your repository. Open README.md and use this starting template:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p># Clinical AI Evaluation Toolkit</p>
<p>## Project Overview</p>
<p>This is a beginner Python project designed to evaluate</p>
<p>simulated clinical AI responses using reproducible methods.</p>
<p>## Objectives</p>
<p>- Assess AI output correctness</p>
<p>- Evaluate response completeness</p>
<p>- Identify and categorize errors</p>
<p>- Compare simulated model versions</p>
<p>- Generate performance reports</p>
<p>## Technologies</p>
<p>- Python</p>
<p>- Pandas</p>
<p>- pytest</p>
<p>- CSV and JSON</p>
<p>## Evaluation Methodology</p>
<p>The toolkit uses:</p>
<p>1. Exact-match comparison</p>
<p>2. Required-term completeness</p>
<p>3. Basic classification metrics</p>
<p>4. Model-version comparison</p>
<p>## Dataset</p>
<p>The project uses 30 fictional clinical information</p>
<p>extraction examples.</p>
<p>No real patient information is included.</p>
<p>## Results</p>
<p>Add your actual evaluation results here.</p>
<p>## Limitations</p>
<p>- Small synthetic dataset</p>
<p>- Simplified evaluation metrics</p>
<p>- No real model deployment</p>
<p>- No clinical validation</p>
<p>## How to Run</p>
<p>Install dependencies and run the Python scripts.</p>
<p>## Future Improvements</p>
<p>- LLM-as-judge evaluation</p>
<p>- Retrieval evaluation</p>
<p>- Automated regression checks</p>
<p>- Human reviewer calibration</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Make sure you update the README to reflect what your project actually contains, including the commands necessary to run it.

## Task 4. Organize your project and upload it to GitHub

By the end of Week 4, your project should look approximately like this:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>clinical-ai-evaluation/</p>
<p>├── README.md # Project overview and methodology</p>
<p>├── evaluation_metrics.py # Your evaluation functions</p>
<p>├── analyze_cases.py # Dataset analysis</p>
<p>├── compare_models.py # Model comparisons</p>
<p>├── test_evaluation.py # Automated tests</p>
<p>├── clinical_cases.csv # 30 fictional evaluation cases</p>
<p>├── error_report.csv # Detected errors</p>
<p>└── model_comparison_results.csv # Comparison output</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Your folder may also contain the practice files from Week 1, your virtual environment and other learning exercises. When uploading to GitHub, upload your code, README and synthetic datasets. Don’t upload .venv, credentials, personal information, or confidential workplace material. If you want a public portfolio, you can make your repository public once you’ve checked all its contents and are comfortable sharing them.

**Week 4 completion criteria**

☐ Installed pytest and wrote three automated tests

☐ Ran pytest successfully

☐ Created simulated AI version 2 responses

☐ Calculated and compared accuracy for both versions

☐ Exported model comparison results

☐ Documented the evaluation method and limitations

☐ Updated the project README

☐ Uploaded the completed project files to GitHub

# What success looks like after 30 days

At the end of this month, you should be able to explain and demonstrate the following:

| Capability              | Evidence you can show                                     |
|-------------------------|-----------------------------------------------------------|
| Python fundamentals     | You independently wrote functions, loops and dictionaries |
| Data preparation        | You created and analyzed a 30-case CSV dataset            |
| AI evaluation metrics   | You implemented exact-match and completeness scoring      |
| Error analysis          | You produced a report identifying incorrect responses     |
| Automated testing       | You wrote and executed pytest tests                       |
| Model comparison        | You compared two simulated AI response versions           |
| Technical documentation | You documented your methodology and limitations on GitHub |

You will not yet be ready for a typical AI Evaluation Engineer job after one month. But you will have completed the foundation needed for the next phase: RAG evaluation, LLM-as-judge methods, statistical validation and more advanced automated evaluation pipelines.

## Your next action today

Since you already have VS Code, I recommend doing only the first setup and learning tasks today: verify Python, install the Python extension if needed, create your project folder, and complete Lesson 1 on variables.

You do not need to create the GitHub repository before learning Python. You can create it during your fourth study session, after you’ve written some code worth saving.

Once those steps work, move through the lessons in sequence and use the checklists above to track what you’ve completed.
