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
| GitHub account/repository/upload | ✅ Done (repo `clinical-AI-evaluation`, Week 1 files + ongoing Week 2 work pushed) |
| Week 2 (Pandas, CSV, JSON, SQL) | ✅ Done (Pandas ✅, CSV expanded to 50 cases ✅, JSON ✅, accuracy/category/incorrect-case/case-insensitive analysis ✅, Step E reflection ✅ in `analyze_cases.py` + `notes.md` Q13, SQL filtering ✅ in `sql_queries.py`) |
| Week 3 (metrics, error analysis) | ✅ Done (`classification_metrics.py` — precision/recall/F1/accuracy ✅; `evaluation_metrics.py` — `exact_match()` + `completeness()` with documented negation limitation ✅; error analysis report ✅ in `analyze_cases.py` — `error_report.csv`/`error_summary.csv`, with each of the 25 errors categorized as a false negative (near-miss) or true negative (genuinely wrong) rather than just one generic label) |
| Week 4 (pytest, model comparison, README) | ❌ Not started (explored concepts ahead — model-version comparison and GitHub setup discussed, not yet implemented) |
| Week 5 (semantic/embedding evaluation — optional extension) | ❌ Not started (added to roadmap as a planned next step) |

**Tonight's focus:** Week 3 fully complete ✅ (metrics, error analysis, and false-negative/true-negative review all done) — ready to move on to Week 4 (pytest, model comparison, README).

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

## Task 2b. Add 20 "near-miss" cases to increase difficulty

Recommended time: 30–45 minutes

Once your 30-case dataset works with `analyze_cases.py`, expand it further to 50 rows by adding 20 more cases (CASE031–CASE050) designed to be harder to evaluate. Instead of simply correct vs. clearly wrong, include **near-miss responses** — cases where the `ai_response` means basically the same thing as `expected`, but isn't an identical string match. For example:

| Type of near-miss | Expected | AI response |
|---|---|---|
| Capitalization | Hypertension | hypertension |
| Abbreviation vs. full term | No known allergies | NKDA |
| Missing/extra detail | Metformin 500mg | Metformin |
| Synonym, same meaning | Myocardial Infarction | Heart attack |
| Unit/format difference | 2 weeks | 14 days |

Keep a few fully correct and fully incorrect rows mixed in too, so your dataset isn't *only* near-misses.

Rerun `analyze_cases.py` after adding these. You should see your overall accuracy drop compared to your 30-case version, since exact-match comparison marks every near-miss as incorrect — even though a human reviewer might consider many of them "basically right." This is intentional: it previews a key idea from Week 3, where you'll learn evaluation approaches that handle near-misses more gracefully than plain exact-match.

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

## Task 3. Analyze all 50 cases

Recommended time: 90–120 minutes

Your dataset now has two layers of difficulty: the original 30 cases (clear correct/incorrect answers) and 20 near-miss cases (CASE031–CASE050) where the AI's answer means the same thing as expected but isn't an identical string. Work through the following steps in order, adding each piece to `analyze_cases.py`.

### Step A — Confirm overall exact-match accuracy on all 50 cases

You already wrote this logic in Week 2, Step 4. Just confirm it still runs correctly now that your CSV has grown to 50 rows:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>df["correct"] = (</p>
<p>df["expected"] == df["ai_response"]</p>
<p>)</p>
<p>accuracy = df["correct"].mean() * 100</p>
<p>print("Overall accuracy:", round(accuracy, 2), "%")</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Compare this number to the accuracy you got with just 30 cases. It should be noticeably lower now — that drop is coming almost entirely from the 20 near-miss cases, since exact string matching treats "basically right" answers the same as fully wrong ones.

### Step B — Calculate accuracy by category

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

This answers: does the AI perform worse on certain clinical information extraction tasks than others? Since the near-miss cases are spread across categories, you should see accuracy drop in more than one category, not just one.

### Step C — Inspect the incorrect cases side by side

Rather than just seeing a percentage, look directly at *which* rows failed and *why*. Add:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>incorrect_cases = df[df["correct"] == False][</p>
<p>["case_id", "category", "expected", "ai_response"]</p>
<p>]</p>
<p>print(incorrect_cases.to_string(index=False))</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Read through the printed list. You should notice the incorrect rows fall into two different kinds of failure:

1. **Genuinely wrong answers** — e.g. expected `Diabetes`, AI said `Asthma`. The AI extracted the wrong information entirely.
2. **Near-misses** — e.g. expected `Hypertension`, AI said `hypertension`, or expected `2 weeks`, AI said `14 days`. The AI's answer is arguably correct, but doesn't match the exact text.

This distinction matters: lumping both failure types into one accuracy number hides what's actually going wrong.

### Step D — Test a looser, case-insensitive match

As a first, small improvement, try comparing the text after normalizing case and whitespace, instead of requiring an exact character-for-character match:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>df["correct_normalized"] = (</p>
<p>df["expected"].str.strip().str.lower()</p>
<p>== df["ai_response"].str.strip().str.lower()</p>
<p>)</p>
<p>normalized_accuracy = df["correct_normalized"].mean() * 100</p>
<p>print("Case-insensitive accuracy:", round(normalized_accuracy, 2), "%")</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Compare this to your Step A result. It should recover a couple of points of accuracy — enough to fix the pure capitalization near-miss (CASE031), but **not** the abbreviation, synonym, missing-detail, or unit-format near-misses, since those involve genuinely different text, not just different casing.

### Step E — Recognize the limits of text-matching metrics

After Step D, you should still see several near-miss cases marked incorrect even under the looser comparison. This is intentional, and it's the key lesson of this exercise: **no purely text-based matching rule can fully capture "did the AI get the right answer," because meaning and exact text aren't the same thing.**

Write 2–3 sentences in a comment at the top of `analyze_cases.py` (or in `notes.md`) describing which near-miss cases the case-insensitive match fixed, and which it couldn't. You'll build on this directly in Week 3, where `exact_match()` (Task 1) already normalizes case the same way you just tried, and a separate `completeness()` metric (Task 2) checks whether required terms appear anywhere in the response rather than requiring an exact match — both designed to address exactly the gaps you just identified.

**Week 2 completion criteria**

☑ Created a project-specific Python environment _(done — `.venv` created with Python 3.13 after Smart App Control blocked Pandas under Python 3.15)_

☑ Installed Pandas successfully _(done — pandas 3.1.1 confirmed via `python -c "import pandas; print(pandas.__version__)"`)_

☑ Created a CSV file and expanded it to 30 fictional cases _(done — `clinical_cases.csv`, CASE001–CASE030)_

☑ Added 20 near-miss cases to increase evaluation difficulty (50 cases total) _(done — `clinical_cases.csv`, CASE031–CASE050, includes capitalization, abbreviation, synonym, unit-format, and missing-detail near-misses)_

☑ Created and read a simple JSON file _(done — `example-case.json` + `read_json_example.py`, confirmed working with the `script_dir` pattern)_

☑ Completed introductory SQL filtering exercises _(done — `sql_queries.py` loads `clinical_cases.csv` into an in-memory SQLite table via `df.to_sql()` and runs `SELECT`/`WHERE`/`GROUP BY` filtering queries against it, mirroring the pandas filtering already done in `analyze_cases.py`; SQLBolt — https://sqlbolt.com/ — optional for extra practice)_

☑ Calculated overall exact-match accuracy on all 50 cases _(done — `analyze_cases.py`, Step A: `is_correct` column + `.mean()*100`)_

☑ Calculated accuracy by evaluation category _(done — `analyze_cases.py`, Step B: `groupby("category")["is_correct"].mean()`)_

☑ Inspected incorrect cases side by side and distinguished genuine errors from near-misses _(done — `analyze_cases.py`, Step C: `incorrect_cases` filter + printed)_

☑ Tested a case-insensitive comparison and documented what it did/didn't fix _(done — `analyze_cases.py`, Step D: `correct_normalized` column)_

☑ Wrote a short reflection (Step E) on the limits of text-matching metrics, based on which near-miss cases the case-insensitive match could and couldn't fix _(done — short version as a comment at the top of `analyze_cases.py`, full version with a case-by-case table in `notes.md` Q13)_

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

☑ Understand accuracy, precision, recall and F1 _(done — `classification_metrics.py` worked example; `notes.md` Q14 covers the naming/formulas, Q15 covers the precision/recall tradeoff)_

☑ Write Python code to calculate classification metrics _(done — `classification_metrics.py`)_

☑ Implement exact-match evaluation _(done — `exact_match()` in `evaluation_metrics.py`, also imported into `analyze_cases.py` as the shared source of truth for correctness)_

☑ Implement required-term completeness evaluation _(done — `completeness()` in `evaluation_metrics.py`, including a documented negation limitation: it can't tell "has hypertension" from "denies any history of hypertension")_

☑ Generate a list of failed cases _(done — `analyze_cases.py` filters `correct_normalized == False`, exported to `error_report.csv`, gitignored since it contains case data)_

☑ Review and categorize failure patterns _(done — went further than a single "incorrect extraction" label: each of the 25 errors is classified as a false negative (near-miss, metric wrongly penalized) or true negative (genuinely incorrect), 15 FN / 10 TN)_

☑ Export an error analysis report _(done — `error_report.csv` + `error_summary.csv`, both gitignored for the same data-privacy reason as `clinical_cases.csv`)_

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
<p>## Project Journey</p>
<p>A running log of how the evaluation approach evolved,</p>
<p>so reviewers can see the progression, not just the final result.</p>
<p>- Week 2: built exact-match accuracy scoring on a 50-case</p>
<p>fictional dataset, including deliberate "near-miss" cases</p>
<p>(capitalization, abbreviations, synonyms, unit formats).</p>
<p>- Week 3: added required-term completeness scoring and an</p>
<p>error-analysis report; documented where exact-match and</p>
<p>completeness both fail on near-miss cases.</p>
<p>- Week 4: added automated tests (pytest) and model-version</p>
<p>comparison, to make the evaluation reproducible and</p>
<p>regression-safe.</p>
<p>- Week 5 (optional extension): added embedding-based semantic</p>
<p>similarity scoring to catch near-misses that exact-match and</p>
<p>completeness couldn't, e.g. "2 weeks" vs. "14 days".</p>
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

Make sure you update the README to reflect what your project actually contains, including the commands necessary to run it. Treat the **Project Journey** section as a living log: each time you finish a new technique (a new metric, a new week), add one bullet describing what changed and why — and move the matching item out of **Future Improvements** and into **Evaluation Methodology** once it's actually implemented. Together with your commit history, this turns the README into visible evidence of how your evaluation approach grew more sophisticated over time, not just a snapshot of the final state.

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

# Week 5 — Learn semantic/embedding-based evaluation (optional extension)

This week is **not part of the core 30-day plan** — it's an optional next step once Weeks 1–4 are finished, for when exact-match and completeness scoring start to feel limiting (as seen with near-miss cases like CASE037: expected `"2 weeks"`, AI said `"14 days"` — semantically identical, but marked incorrect by exact-match).

Weekly objective: measure whether two pieces of text *mean* the same thing, not just whether the characters match.

## Task 1. Understand what an embedding is (no code yet)

Recommended time: 30 minutes

An embedding is a list of numbers that represents the *meaning* of a piece of text, produced by a pre-trained language model. Texts with similar meaning produce similar lists of numbers, even if the words themselves are completely different (e.g., `"2 weeks"` and `"14 days"`).

You are not training this model yourself — you're using one that's already been trained, the same way `pd.read_csv()` uses code someone else already wrote.

## Task 2. Install a model and generate your first embeddings

Recommended time: 45 minutes

Install the library:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>pip install sentence-transformers scikit-learn</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Create `semantic_demo.py`:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>from sentence_transformers import SentenceTransformer</p>
<p>model = SentenceTransformer("all-MiniLM-L6-v2")</p>
<p>vector = model.encode("2 weeks")</p>
<p>print(vector)</p>
<p>print("Length of the vector:", len(vector))</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

You should see a long list of numbers printed. That list is the model's numeric representation of the meaning of `"2 weeks"`. Don't worry about interpreting the individual numbers — what matters is that similar meanings produce similar lists.

## Task 3. Measure similarity between two pieces of text

Recommended time: 45 minutes

Add cosine similarity, a standard way to measure how close two vectors are (1.0 = identical meaning, 0.0 = unrelated):

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>from sklearn.metrics.pairwise import cosine_similarity</p>
<p>expected_vec = model.encode("2 weeks")</p>
<p>actual_vec = model.encode("14 days")</p>
<p>similarity = cosine_similarity([expected_vec], [actual_vec])[0][0]</p>
<p>print("Similarity:", round(similarity, 3))</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Try this with a few pairs you expect to be similar (`"2 weeks"` / `"14 days"`) and a few you expect to be unrelated (`"2 weeks"` / `"Hypertension"`). Note the similarity scores for each, to build intuition for what "high" vs. "low" similarity looks like before setting a threshold.

## Task 4. Build a semantic_match() function and test it on your near-miss cases

Recommended time: 90 minutes

Add to `evaluation_metrics.py`:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>def semantic_match(expected, actual, model, threshold=0.8):</p>
<p>expected_vec = model.encode(expected)</p>
<p>actual_vec = model.encode(actual)</p>
<p>similarity = cosine_similarity(</p>
<p>[expected_vec], [actual_vec]</p>
<p>)[0][0]</p>
<p>return similarity >= threshold, similarity</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Run this against your near-miss cases (CASE031–CASE050) from `clinical_cases.csv`, alongside your existing `exact_match()` results. For each near-miss case, record: exact-match result, completeness result (where applicable), and semantic-match result side by side.

Expect some disagreement between the metrics — that disagreement is the point. Also expect semantic_match() to occasionally be *wrong* in the other direction (marking something similar when it shouldn't be) — picking a good threshold always involves a tradeoff, the same false-positive/false-negative tradeoff from Week 3's precision/recall discussion.

## Task 5. Write a comparison reflection

Recommended time: 30 minutes

In `notes.md` or a comment at the top of your semantic evaluation script, write 3–5 sentences comparing exact-match, completeness, and semantic-match on your near-miss cases: which near-misses did semantic-match fix that exact-match couldn't? Did it introduce any new mistakes? What threshold did you settle on, and why?

## Task 6 (optional, advanced). Evaluate your metrics themselves with TP/FP/FN/TN

Recommended time: 60 minutes

Precision, recall, and F1 (Week 3, Task 1) only make sense for a true binary Yes/No condition. Your clinical cases aren't naturally binary — so you don't compute TP/FP/FN/TN directly on the 50 cases. Instead, you can apply that framework to a more advanced question: **how good is each of your evaluation metrics at correctly judging "is this response right"?**

To do this, you need a ground truth that isn't just "is the text identical" — your own human judgment:

1. For each of CASE031–CASE050, manually decide: is the AI response *actually* correct in real life, regardless of exact wording? Record this as a new `human_judged_correct` column (True/False).
2. For each metric (`exact_match`, `completeness` where applicable, `semantic_match`), compare its True/False prediction against your `human_judged_correct` column:
   - **TP** — metric says correct, you agree it's correct
   - **FP** — metric says correct, but you judged it incorrect
   - **FN** — metric says incorrect, but you judged it correct (e.g., CASE037: `"2 weeks"` vs. `"14 days"` — `exact_match()` wrongly rejects a response that's actually right)
   - **TN** — metric says incorrect, you agree it's incorrect
3. Calculate precision, recall, and F1 for each metric using the same formulas from Week 3, Task 1.

Compare the three metrics' FN counts specifically. You should see `semantic_match()` have noticeably fewer false negatives than `exact_match()`, since that's exactly the failure mode it was designed to fix. This is a legitimate, portfolio-worthy way to demonstrate "I didn't just build an evaluation metric, I evaluated how good my evaluation metric is" — a step beyond what most beginner projects attempt.

**Week 5 completion criteria**

☐ Explained what an embedding is, in your own words

☐ Installed `sentence-transformers` and generated an embedding for a sample piece of text

☐ Computed cosine similarity for at least one similar pair and one unrelated pair

☐ Implemented `semantic_match()` and ran it against the near-miss cases

☐ Compared exact-match, completeness, and semantic-match results side by side

☐ Documented the comparison and chosen similarity threshold

☐ (Optional) Manually judged correctness for the near-miss cases and calculated precision/recall/F1 for each metric

## Your next action today

Since you already have VS Code, I recommend doing only the first setup and learning tasks today: verify Python, install the Python extension if needed, create your project folder, and complete Lesson 1 on variables.

You do not need to create the GitHub repository before learning Python. You can create it during your fourth study session, after you’ve written some code worth saving.

Once those steps work, move through the lessons in sequence and use the checklists above to track what you’ve completed.
