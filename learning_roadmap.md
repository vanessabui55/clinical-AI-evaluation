**STEP-BY-STEP BEGINNER’S GUIDE TO AI EVALUATION ENGINEERING**

**Project name: Clinical-AI-Evaluation 1.0**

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
| Week 4 (SME clinical verdict, pytest, README) | 🔶 Partially done (SME clinical verdict confusion matrix ✅ done — `analyze_cases.py` now scores all 50 cases as True positive/False positive/False negative/True negative judged by me as SME, not just the text metric; `metric_confusion_report.csv` + `error_summary.csv` export the results, `confusion_matrix_definitions.md` documents exactly how each outcome is defined; README ✅ rewritten; pytest ✅ installed, 9 tests in `tests/test_evaluation.py` passing; project reorganized into `src/`/`tests/`/`data/`/`docs/`/`learning_exercises/` ✅; GitHub upload ❌ not done — Week 4's work is still only local, not yet pushed) |
| Week 5 (semantic/embedding evaluation) | ➡️ Moved out of this roadmap — deferred to the next project, **Clinical-AI-Evaluation 2.0** (automating evaluation at scale). See `docs/clinical-ai-evaluation-2.0-backlog.md`. |

**Tonight's focus:** Week 3 fully complete ✅ (metrics, error analysis, and false-negative/true-negative review all done); Week 4's SME clinical verdict confusion matrix, README, pytest, and project reorganization are also done ✅ — ready to push everything to GitHub.

See the **Week 1 checklist** below for detailed, item-by-item notes.

## First, what exactly are you building?

Your first project will be called:

**Clinical-AI-Evaluation 1.0**

Imagine you are testing an AI system that summarizes clinical documentation. You want to determine whether its responses are accurate, complete, and consistent with the information provided.

You will create a small Python program that can:

1.  Read a dataset containing clinical AI responses.

2.  Compare those responses with expected information.

3.  Calculate basic performance metrics.

4.  Identify and categorize errors.

5.  Score the AI's accuracy and completeness against the expected clinical note, weighing in your own judgment as the subject-matter expert (SME) — producing a true positive/false positive/false negative/true negative verdict for each case.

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

☑ Generate a list of failed cases _(done — `analyze_cases.py` filters `correct_normalized == False`, exported to `error_report.csv`)_

☑ Review and categorize failure patterns _(done — went further than a single "incorrect extraction" label: each of the 25 errors is classified as a false negative (near-miss, metric wrongly penalized) or true negative (genuinely incorrect), 15 FN / 10 TN)_

☑ Export an error analysis report _(done — `error_report.csv` + `error_summary.csv`; since all 50 cases are fictional, these are tracked in the repo rather than gitignored)_

# Week 4 — Automate testing and publish your project

Weekly objective: Make your evaluation toolkit reproducible, build a full confusion matrix (True/False Positive/Negative) that captures your own SME judgment of a single AI model's accuracy and completeness, and document your findings.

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

## Task 2. Build a full SME clinical verdict confusion matrix (TP/FP/FN/TN)

Recommended time: 90 minutes

So far (Week 3), you've only had two outcomes for an error: false negative (a near-miss the metric wrongly rejected) or true negative (a genuinely wrong response). That's not a full confusion matrix yet, because it only looks at cases the text metric already flagged as wrong — it can't catch a case where the metric says "correct" but you, as the clinical SME, would disagree.

This task builds the real four-outcome confusion matrix — **judged by you, not by `exact_match()`** — for a single AI model's responses:

1.  **Decide what "accurate and complete" means for your use case.** You're evaluating whether the AI correctly identified a real clinical finding from the EMR (not whether its wording matches character-for-character). Define, in your own words, what counts as each outcome:
    - **True positive (TP)** — a real finding exists, and the AI correctly identified it (even if reworded, abbreviated, or missing a minor detail — your call as SME).
    - **True negative (TN)** — no finding exists (e.g., "No known allergies"), and the AI correctly said so.
    - **False positive (FP)** — the AI asserted something false or unconfirmed (invented an extra detail, or substituted the wrong value).
    - **False negative (FN)** — the AI failed to surface a real finding (denied it outright, or substituted the wrong value).

2.  **Handle the hard edge case: wrong-value substitution.** When the AI swaps one wrong value in for the correct one (e.g., expected "Diabetes", AI says "Asthma"), that's not a clean FN *or* FP — it's **both at once**: the true finding is missing (FN) *and* a false one is asserted (FP). Decide, as the SME, whether your project needs to support this kind of compound outcome, and if so, how your totals should be counted (hint: accuracy is still `(TP+TN) / total cases`, but `TP+FP+FN+TN` may no longer equal the total case count).

3.  **Categorize *why* each case is right or wrong** (not just whether it is) — e.g. Omission, Inaccuracy, Hallucination, Terminology variation, Unit of measurement variation. A single case can belong to more than one category (e.g. a substitution is both a missing finding *and* a stated inaccuracy).

4.  **Calculate precision, recall, F1, and accuracy** for the AI model as a whole, using your own TP/FP/FN/TN counts — the same formulas from Week 3, Task 1, but now applied to every case, not just a toy example.

5.  **Export your results** to a confusion-matrix CSV (all cases, one row each, with your verdict and error-type columns) and a summary CSV (the aggregate metrics, plus a breakdown of how common each error type is).

6.  **Write a short reference document** explaining exactly how you define each outcome, with real case examples — so another reviewer could check your work without having to read your code. This is what makes your evaluation **auditable**, not just asserted.

Remember: this is a judgment call exercise as much as a coding exercise. There's no single "correct" definition of TP/FP/FN/TN here — what matters is that you pick a consistent, clinically-reasoned rule and apply it the same way to every case.

## Task 3. Create your README file

Recommended time: 60 minutes

A README is the document that explains what your GitHub project does. It is often the first thing a potential employer sees when reviewing your repository. Open README.md and use this starting template:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p># Clinical-AI-Evaluation 1.0</p>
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
<p>- Week 4: added automated tests (pytest) and a full SME clinical</p>
<p>verdict confusion matrix (True/False Positive/Negative, judged</p>
<p>by me against the expected clinical finding, not just exact</p>
<p>text match), with precision/recall/F1/accuracy for the model.</p>
<p>- Next (Clinical-AI-Evaluation 2.0, future project): automate this</p>
<p>evaluation process to work across much larger datasets, including</p>
<p>embedding-based semantic similarity scoring to catch near-misses</p>
<p>that exact-match and completeness couldn't, e.g. "2 weeks" vs.</p>
<p>"14 days".</p>
<p>## Objectives</p>
<p>- Assess AI output correctness</p>
<p>- Evaluate response completeness</p>
<p>- Identify and categorize errors</p>
<p>- Score accuracy and completeness via my own SME judgment</p>
<p>(TP/FP/FN/TN), not just exact-text matching</p>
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
<p>4. SME clinical verdict confusion matrix (TP/FP/FN/TN)</p>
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

By the end of Week 4, your project should look approximately like this. (Note: the project was later reorganized into subfolders for clarity — see the actual, current structure in [README.md](./README.md)'s "Project Structure" section.)

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>clinical-ai-evaluation/</p>
<p>├── README.md # Project overview and methodology</p>
<p>├── src/evaluation_metrics.py # Your evaluation functions</p>
<p>├── src/analyze_cases.py # Dataset analysis + SME clinical verdict</p>
<p>├── tests/test_evaluation.py # Automated tests</p>
<p>├── data/clinical_cases.csv # 50 fictional evaluation cases</p>
<p>├── data/error_report.csv # Detected errors</p>
<p>├── data/metric_confusion_report.csv # Per-case TP/FP/FN/TN verdict + error types</p>
<p>├── data/error_summary.csv # Aggregate precision/recall/F1/accuracy + error-type breakdown</p>
<p>└── docs/confusion_matrix_definitions.md # How TP/FP/FN/TN are defined, with examples</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Your folder may also contain the practice files from Week 1, your virtual environment and other learning exercises. When uploading to GitHub, upload your code, README and synthetic datasets. Don’t upload .venv, credentials, personal information, or confidential workplace material. If you want a public portfolio, you can make your repository public once you’ve checked all its contents and are comfortable sharing them.

**Week 4 completion criteria**

☑ Installed pytest and wrote automated tests _(done — `pytest` installed; `tests/test_evaluation.py` has 9 tests covering `exact_match()` and `completeness()`)_

☑ Ran pytest successfully _(done — `py -m pytest -v`: 9 passed)_

☑ Defined, in your own words, what counts as TP/FP/FN/TN for your clinical use case _(done — `label_sme_verdict()` in `analyze_cases.py`, Step 6; documented in `confusion_matrix_definitions.md` §1-5)_

☑ Labeled every case with your SME verdict and an error-type category (e.g. Omission, Inaccuracy, Hallucination) _(done — `metric_verdict` + `AI_error_type` columns for all 50 cases, exported to `metric_confusion_report.csv`)_

☑ Calculated precision, recall, F1, and accuracy from your own TP/FP/FN/TN counts _(done — `error_summary.csv`: Accuracy 78.00%, Precision 82.22%, Recall 78.72%, F1 80.43%)_

☑ Exported the confusion-matrix and summary reports _(done — `metric_confusion_report.csv` + `error_summary.csv`)_

☑ Documented the evaluation method and limitations, including how you define each confusion-matrix outcome _(done — `confusion_matrix_definitions.md`, an 8-section reference doc with real case examples)_

☑ Updated the project README _(done — `README.md` rewritten with Project Overview, Journey, Objectives, Methodology, Dataset, Results with detailed metric/error-type explanations, Limitations, How to Run, Future Improvements)_

☑ Organized the project into a clean folder structure _(done — `src/`, `tests/`, `data/`, `docs/`, `learning_exercises/`)_

☐ Uploaded the completed project files to GitHub _(not done yet — see note below)_

# What success looks like after 30 days

At the end of this month, you should be able to explain and demonstrate the following:

| Capability                    | Evidence you can show                                           |
|--------------------------------|------------------------------------------------------------------|
| Python fundamentals           | You independently wrote functions, loops and dictionaries        |
| Data preparation              | You created and analyzed a 30-case CSV dataset                   |
| AI evaluation metrics         | You implemented exact-match and completeness scoring             |
| Error analysis                | You produced a report identifying incorrect responses            |
| Automated testing             | You wrote and executed pytest tests                               |
| SME clinical verdict scoring  | You judged AI accuracy/completeness yourself and reported TP/FP/FN/TN, precision, recall, F1 for the model |
| Technical documentation       | You documented your methodology and limitations on GitHub        |

You will not yet be ready for a typical AI Evaluation Engineer job after one month. But you will have completed the foundation needed for the next phase: RAG evaluation, LLM-as-judge methods, statistical validation and more advanced automated evaluation pipelines.

# Clinical-AI-Evaluation 2.0 (future project)

The optional "Week 5 — semantic/embedding-based evaluation" extension that used to live here has been moved out of this 30-day roadmap. **Clinical-AI-Evaluation 1.0** (this project) ends at Week 4. Semantic/embedding evaluation, along with the broader goal of automating this evaluation process so it works across much larger datasets, is now the starting point for the next project, **Clinical-AI-Evaluation 2.0** — see [clinical-ai-evaluation-2.0-backlog.md](./docs/clinical-ai-evaluation-2.0-backlog.md).

## Your next action today

Since you already have VS Code, I recommend doing only the first setup and learning tasks today: verify Python, install the Python extension if needed, create your project folder, and complete Lesson 1 on variables.

You do not need to create the GitHub repository before learning Python. You can create it during your fourth study session, after you’ve written some code worth saving.

Once those steps work, move through the lessons in sequence and use the checklists above to track what you’ve completed.
