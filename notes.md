# 📓 Learning Notes

A running log of concepts I've learned, organized by topic so I can scan back
quickly instead of re-reading full chat conversations.

**How to use this file:** each entry is numbered (`Q1`, `Q2`, ...) and has the
same shape — **Question** → **Short answer** → **Why it matters** →
**Code (if any)**. A horizontal rule separates each entry so they're easy to
scan. Add new entries at the bottom of the relevant week's section.

---

## Week 2 & 3

### 🗂️ Q1: Should my script and data file live in the same folder?

**Short answer:** For a small project like this one, yes — same folder is fine.
As a project grows, it becomes common to split code and data into separate
subfolders.

**Why it matters:**
- Small/learning projects: one folder is simpler, nothing to overthink.
- Larger/real projects: separating `data/` from code keeps things organized,
  especially once there are many datasets, or when you want to `.gitignore`
  an entire data folder instead of listing files one by one.

**Current recommendation for my project:** keep everything in one folder —
no change needed right now.

**Update (Week 4):** the project did eventually grow enough to justify this —
it's now split into `src/`, `tests/`, `data/`, `docs/`, and `learning_exercises/`
subfolders. `analyze_cases.py` (in `src/`) uses exactly this `script_dir` +
relative-subfolder pattern to find `data/clinical_cases.csv` one level up.

**If I ever split them into a `data/` subfolder, the code would change like this:**

```
clinical-AI-evaluation/
├── data/
│   └── clinical_cases.csv
├── analyze_cases.py
└── ...
```

```python
import os
import pandas as pd

script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, "data", "clinical_cases.csv")
df = pd.read_csv(csv_path)
```

`os.path.join(...)` chains together as many folder names as needed before the
filename, and handles `\` vs `/` automatically.

**If the data lived somewhere totally unrelated** (not inside my project folder
at all), I'd skip `script_dir` and hardcode the full path instead:
```python
df = pd.read_csv(r"C:\Users\buitr\Documents\some-other-folder\clinical_cases.csv")
```
⚠️ Downside: this breaks if I move the project to another computer — which is
why the `script_dir` + relative-subfolder pattern is preferred *within* a project.

---

### 📂 Q2: Why did `python read_json_example.py` say "No such file or directory"?

**Short answer:** My terminal was sitting in the wrong folder. I ran the
command from `#1 AI-Evaluation-Learning` (the parent folder), but
`read_json_example.py` actually lives one level down, inside
`clinical-AI-evaluation`. Python couldn't even find the **script itself**, so
it failed before any of my code ran.

**Why it matters:** This is a different problem than the `script_dir` one —
and `script_dir` can't fix it. `script_dir` only helps a script find *other
files* (like a CSV or JSON) relative to *itself*, once Python has already
found and started running the script. But if the terminal can't even locate
the script file to start with, there's nothing for `script_dir` to run yet.

In other words:
- "Python can't find `read_json_example.py`" → terminal is in the wrong
  folder → fix by `cd`-ing to the right folder (or giving the full path to
  the script in the command).
- "Python found the script, but can't find `example-case.json`" → that's the
  `script_dir` problem, already solved inside the script.

**This is the 3rd time this exact "wrong working directory" issue has shown
up** (first with the CSV, then with the JSON file path, now with the script
file itself) — so the lesson to really lock in is:

> ⚠️ **Always check which folder your terminal is in before running a
> script.** The prompt text itself shows this, e.g.:
> `PS C:\...\clinical-AI-evaluation>` ✅ correct folder
> `PS C:\...\#1 AI-Evaluation-Learning>` ❌ one level too high

**Fix (what worked):**
```powershell
cd "clinical-AI-evaluation"
python read_json_example.py
```

**Quick way to double check before running anything:**
```powershell
Get-Location
```
This prints the full path of the folder the terminal is currently "standing
in" — if it doesn't end in `clinical-AI-evaluation`, `cd` into it first.

---

### 🧭 Q3: When do I actually need `script_dir`?

**Short answer:** Use `script_dir` whenever your script needs to open
*another file* (a CSV, JSON, etc.) that lives in the same project folder,
and you want that to work **no matter which folder the terminal is in** when
you run the script.

**Why it matters:** There are two completely separate "wrong folder"
problems, and `script_dir` only fixes one of them:

| Problem | What's actually wrong | Does `script_dir` help? |
|---|---|---|
| `python myscript.py` → "can't open file myscript.py" | Terminal can't find the **script itself** | ❌ No — `cd` to the right folder first |
| Script runs, but `open("data.csv")` → `FileNotFoundError` | Script can't find a file it tries to open **inside its own code** | ✅ Yes — this is exactly what `script_dir` solves |

So the rule of thumb:
- **Finding the script** = a `cd` / terminal-location problem → fixed outside
  the script, by navigating to the right folder before running `python ...`.
- **Finding a file the script opens** = a code problem → fixed inside the
  script, with `script_dir`, so it works regardless of where the terminal
  happens to be.

**The pattern itself:**
```python
import os
import pandas as pd

# 1. Find the folder this script lives in (not the terminal's folder)
script_dir = os.path.dirname(os.path.abspath(__file__))

# 2. Build a full, reliable path to the file next to the script
csv_path = os.path.join(script_dir, "clinical_cases.csv")

# 3. Use that full path instead of a plain relative path
df = pd.read_csv(csv_path)
```

**Without `script_dir`** (`pd.read_csv("clinical_cases.csv")`), this line only
works if the terminal happens to be sitting in the same folder as the CSV —
which is exactly the kind of bug I kept running into above.

**Rule of thumb going forward:** any time a script opens another project file
by name, reach for `script_dir` + `os.path.join(...)` by default — it makes
the script "location-proof" so it works the same way no matter where it's
run from.

---

### 📖 Q4: When I open a file in Python, how do I tell it "just let me look, don't touch"?

**Short answer:** That's what the `"r"` in `open(file, "r")` does — it's the
**mode**, and `"r"` stands for **read-only**. It's like checking a book out
of the library in "reference only" mode: you can open it and read every
page, but you're not allowed to scribble in it or tear pages out.

**Why it matters:** `open()` always needs to know *what I'm allowed to do*
once the file is open, because the modes behave very differently — and
picking the wrong one can be destructive:

| Mode | Think of it like... | What happens |
|---|---|---|
| `"r"` | 📖 Library book, reference-only | Read it, can't change it. Errors if the file doesn't exist. |
| `"w"` | 🧹 A whiteboard you just erased | ⚠️ **Wipes out** everything already written, then lets you write fresh. Creates the file if missing. |
| `"a"` | 📝 Adding a new entry to a journal | Adds to the *end*, keeps everything that was already there. |
| `"r+"` | 📖✏️ Book you're allowed to edit | Can read *and* write, without erasing on open. |

**Code:**
```python
with open(os.path.join(script_dir, "example-case.json"), "r") as file:
    case_data = json.load(file)
```
Here I'm just *loading* the JSON into Python (`json.load(file)`) — not
modifying the file — so `"r"` (reference-only mode) is exactly right.

⚠️ **Watch out:** if I'd typed `"w"` instead of `"r"` by mistake, Python
would have **wiped `example-case.json` blank** the instant the file opened —
before any of my reading code even ran. That's a classic, easy-to-make
beginner mistake.

**Memorable rule:** before writing `open(...)`, picture it as asking for a
library book — am I just *reading* it (`"r"`), or do I actually need to
*write in it* (`"w"`/`"a"`)? `"r"` is the safe default whenever I only want
to look at existing data.

#### 🔁 Q4 follow-up: do these modes only work on JSON files?

**Short answer:** No! `"r"`/`"w"`/`"a"`/`"r+"` belong to Python's `open()`
function itself, which works on **any file at all** — `.txt`, `.csv`, `.log`,
even `.py` files. JSON is just the file type I happened to practice with.

**Why it matters:** It's easy to mentally bundle "file modes" together with
"JSON," since that's the only place I've used them so far — but they're two
separate layers:

| Layer | What it does | JSON-specific? |
|---|---|---|
| `open(file, "r")` | Opens the file, decides read vs. write access | ❌ No — works for any file type |
| `json.load(file)` | Parses the file's raw text into a Python dict/list | ✅ Yes — this part is JSON-only |

**Code — same mode, plain text file instead of JSON:**
```python
with open("notes.txt", "r") as file:
    content = file.read()       # plain string, no JSON parsing
```

**Rule of thumb:** think of `open(..., "r")` as *unlocking the book*, and
`json.load(file)` as *translating* what's written inside it into a language
Python understands (a dict/list). The unlocking step is universal; the
translating step only applies to JSON.

---

### 🧮 Q5: What does `df` mean, and when do I actually use it?

**Short answer:** `df` is just a **variable name**, short for **DataFrame**
— pandas' main data structure for holding tabular data (rows and columns,
like a spreadsheet in memory). It's not a Python keyword; it's a naming
*convention* almost every pandas user follows.

**Why it matters:** Knowing `df` is "just a variable" (not special syntax)
helps me recognize **when it shows up and when it doesn't**:

**✅ `df` is used whenever I'm working with pandas tables** — e.g. in
[analyze_cases.py](</Users/buitr/OneDrive/Documents/#1 AI-Evaluation-Learning/clinical-AI-evaluation/analyze_cases.py>):
```python
import pandas as pd

df = pd.read_csv(csv_path)   # df now holds the whole CSV as a table
df.head()                     # first 5 rows
df.info()                     # column names, types, missing values
```
`pd.read_csv(...)` returns a DataFrame object, and I stored it in a variable
I chose to call `df`.

**❌ `df` is NOT used (and doesn't apply) when I'm not using pandas** — e.g.
in [read_json_example.py](</Users/buitr/OneDrive/Documents/#1 AI-Evaluation-Learning/clinical-AI-evaluation/read_json_example.py>):
```python
import json

with open(os.path.join(script_dir, "example-case.json"), "r") as file:
    case_data = json.load(file)   # NOT a DataFrame — it's a plain dict/list
```
Here `case_data` is a regular Python dictionary (or list), not a table, so
there's no `df` involved at all — `json.load()` has nothing to do with
pandas.

**Rule of thumb:**
| If I'm working with... | Do I need `df`? |
|---|---|
| A CSV loaded via `pd.read_csv(...)` | ✅ Yes — it's a pandas DataFrame |
| A JSON file loaded via `json.load(...)` | ❌ No — it's a plain dict/list |
| A plain text file read via `file.read()` | ❌ No — it's just a string |

**Important:** `df` is only a *convention*, not a requirement. This would
work identically:
```python
clinical_data = pd.read_csv(csv_path)
clinical_data.head()
```
I use `df` simply because it's short and instantly recognizable to anyone
else reading pandas code — including future me.

---

### 🧩 Q6: When do I use JSON vs. Pandas vs. SQL?

**Short answer:** They solve different problems and are often used
*together* in the same project, not as competitors.

| Tool | Use when... | Shape of data |
|---|---|---|
| **JSON** | Storing/sending a single record, or nested/irregular data | Flexible — dicts/lists can nest inside each other |
| **Pandas** | Analyzing many rows of similar data at once (filter, sort, stats, compare) | Rigid — every row has the same columns, like a spreadsheet |
| **SQL** | Data lives in (or should live in) an actual database — large data, multiple related tables, shared access | Tables with defined relationships between them |

**In my project specifically:**
- `example-case.json` → one case, nested fields → **JSON**
- `clinical_cases.csv` → 50 similar rows, calculating accuracy → **Pandas**
- SQLBolt practice → querying a database, not yet connected to my project → **SQL**

**How they connect in real projects — more examples:**

1. **Hospital record system (closest to my own project's theme):**
   patient records live in a **SQL** database (e.g., PostgreSQL) because
   there are millions of rows, and many apps/doctors need reliable,
   simultaneous access. A data analyst runs a SQL query to pull out just
   "last month's clinical cases," loads the result into **Pandas** to
   calculate accuracy/error rates, then exports a single case or summary as
   **JSON** to send to a dashboard or another web service.

2. **Weather app:**
   a weather API responds with **JSON** (one city's current forecast,
   nested hourly/daily data). The app reads that JSON directly — no SQL or
   Pandas needed for a single lookup. But if the company wanted to analyze
   "average temperature per city over the last year," they'd store each
   day's JSON response as a row in a **SQL** database, then later pull years
   of rows into **Pandas** to compute trends and averages.

3. **E-commerce order analysis:**
   every order is stored as a row in a **SQL** `orders` table (with related
   `customers` and `products` tables joined together). An analyst runs a
   SQL query to extract "all orders from this month," loads that into
   **Pandas** as a DataFrame to compute total revenue per category, then
   emails a single JSON summary (`{"total_revenue": 48213.50, "top_category":
   "electronics"}`) to a reporting tool.

4. **Config files (a simpler, very common case):**
   an app's settings (API keys, feature toggles) are stored in a small
   **JSON** file, read once at startup — no Pandas or SQL involved at all,
   because it's not tabular data and not large enough to need a database.

**Pattern I keep seeing:** SQL = *where large/shared data lives and how it's
queried* → Pandas = *analyzing data once it's loaded into Python* → JSON =
*the simple format used to store a single record, a config, or to send a
summarized result somewhere else*. A single project often uses all three,
each at a different stage of the data's journey.

---

### 🧵 Q7: What does `[case["expected"] for case in case_data]` mean?

**Short answer:** That's a **list comprehension** — a compact, one-line way
of writing a loop that builds a brand-new list by pulling one piece of
information out of each item in an existing list.

**Why it matters:** This pattern shows up constantly once I start working
with lists of dictionaries (exactly what `json.load()` gives me from a JSON
file like [example-case.json](</Users/buitr/OneDrive/Documents/#1 AI-Evaluation-Learning/clinical-AI-evaluation/example-case.json>)), so it's worth understanding both the
short version and the "long way" it secretly means.

**My data, for context** — `case_data` is a list of 3 dictionaries:
```python
case_data = [
    {"case_id": "CASE001", "expected": "Hypertension", "ai_response": "Hypertension"},
    {"case_id": "CASE002", "expected": "Diabetes",     "ai_response": "Asthma"},
    {"case_id": "CASE003", "expected": "Pneumonia",    "ai_response": "Pneumonia"},
]
```

**The short version (list comprehension):**
```python
[case["expected"] for case in case_data]
```

**The exact same thing, written the "long way" with a regular loop:**
```python
results = []
for case in case_data:
    results.append(case["expected"])
```

Both produce: `["Hypertension", "Diabetes", "Pneumonia"]`

**How to read a list comprehension, piece by piece (read it left to right,
but think of the loop part first):**

| Part | Means |
|---|---|
| `for case in case_data` | "go through each dictionary in the list, calling it `case`" |
| `case["expected"]` | "from that dictionary, grab the value stored under the key `"expected"`" |
| `[ ... ]` around the whole thing | "collect every result into a brand-new list" |

**Memorable rule:** a list comprehension is just `for` loop + `.append(...)`
**squished into one line**. Whenever I see `[something for item in list]`,
I mentally "unsquish" it back into a regular loop to understand it.

**Bonus — why `print()` had 3 things separated by commas:**
```python
print(case_data, "expected", [case["expected"] for case in case_data])
```
`print()` can take several arguments separated by commas, and just prints
them one after another with a space in between:
1. `case_data` → the whole raw list of dictionaries
2. `"expected"` → a plain text label, just so the output makes sense to read
3. `[case["expected"] for case in case_data]` → the shortened list of just
   the `expected` values, for quick side-by-side comparison

This is a common debugging habit: print the raw data *and* a cleaned-up
version of it, labeled, all in one line.

---

### ✂️ Q8: Why does `print(df)` sometimes hide part of my data, and how do I see all of it?

**Short answer:** Pandas automatically **truncates** (shortens/hides) wide or
long output so it doesn't flood the terminal — it's a *display* choice, not
a change to the actual data. There are **three separate settings** that each
control a different kind of truncation, and I need to know which one I'm
hitting before I can fix it.

**Why it matters:** When I'm debugging/analyzing all 50 clinical cases, I
often need to see the **entire** table — every column, every row, every full
piece of text — not a shortened preview. Using the wrong `set_option` won't
fix the truncation I'm actually seeing, so it's worth knowing the difference.

**The 3 kinds of truncation, and the fix for each:**

| What I see in the output | What's actually happening | Fix |
|---|---|---|
| Columns missing entirely, or `...` between columns | Too many **columns** to fit the terminal width | `pd.set_option('display.max_columns', None)` and `pd.set_option('display.width', None)` |
| `...` in the middle of the rows, plus a `[50 rows x 5 columns]` footer | Too many **rows** to fit the default display limit | `pd.set_option('display.max_rows', None)` |
| A single cell's text cut short with `...` (e.g., `"Patient reports persistent chest pain radiati..."`) | A **cell's text** is longer than ~50 characters | `pd.set_option('display.max_colwidth', None)` |

**Example — a long cell, before and after:**
```
❌ Default print(df):
  case_id  ai_response
  CASE010  Patient reports persistent chest pain radiati...

✅ After pd.set_option('display.max_colwidth', None):
  case_id  ai_response
  CASE010  Patient reports persistent chest pain radiating to the left arm, consistent with angina
```
Important: the full sentence was **always** stored correctly inside `df` —
`...` only ever hides it from the *printed* output. The underlying data was
never cut short.

**When bypassing truncation is actually useful:**
- Double-checking that a CSV loaded correctly, with no hidden/missing
  columns.
- Reading full AI responses/expected answers side-by-side when they're long
  sentences, not just single words.
- Verifying all 50 rows of `clinical_cases.csv` are present and correct
  during Task 3's analysis, instead of only seeing a 60-row default preview.

**How to bypass all three at once (safe default while debugging):**
```python
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.max_colwidth', None)
pd.set_option('display.width', None)
print(df)
```

**Memorable rule:** truncation is pandas being polite to my terminal, not
pandas losing my data. If something looks cut off, check *which* of the
3 settings matches what I'm seeing (columns vs. rows vs. cell text) before
assuming the data itself is wrong.

---

### 🎯 Q9: What does `.mean()` have to do with calculating accuracy?

**Short answer:** My instinct was right — accuracy = (count of correct) ÷
(total cases) × 100. The surprising part is that `.mean()` secretly does
*that exact calculation* in one step, because Python treats `True` as `1`
and `False` as `0`.

**Important clarification:** `.mean()` itself is **not** a boolean-only
function — it's a general-purpose "average" tool that works on **any
numeric column** (ages, prices, scores, etc.). What's special isn't
`.mean()` itself; it's that a boolean column *happens* to be numeric under
the hood (`True`=1, `False`=0), so averaging it *happens* to produce a
percentage. Nothing extra is needed for that to work — it's a side effect of
how Python represents `True`/`False`.

**Why it matters:** This trick (`True`/`False` acting like `1`/`0`) shows up
constantly in pandas, so understanding *why* `.mean()` works here — instead
of just memorizing it — means I'll recognize the same pattern elsewhere.

**My code:**
```python
df['is_correct'] = df['expected'] == df['ai_response']   # a column of True/False
accuracy = df['is_correct'].mean() * 100
```

**Step by step, what `.mean()` is secretly doing:**

Say `is_correct` looks like this for 5 cases:
```
0     True
1    False
2     True
3     True
4    False
```
Since `True` = `1` and `False` = `0`, the *average* of these values is:
```
mean = (1 + 0 + 1 + 1 + 0) / 5
     = 3 / 5
     = 0.6
```
`0.6` **is** "3 correct out of 5" — just written as a decimal proportion
instead of a percentage. Multiplying by 100 turns it into the familiar
`60.0%`.

**Side-by-side: my formula vs. pandas' shortcut — same math, different words**

| My way | Pandas' way | Same thing? |
|---|---|---|
| count of `True` values | `.sum()` on a boolean column (True counts as 1) | ✅ |
| ÷ total number of cases | ÷ count of all rows (`len(df)`) | ✅ |
| `.mean()` on a boolean column | does *both* steps above in one call | ✅ exactly equivalent |

**Proof I can run myself — both give the same number:**
```python
correct_count = df['is_correct'].sum()   # counts True as 1 → total correct
total_count = len(df)                     # total number of rows/cases
accuracy_manual = (correct_count / total_count) * 100

accuracy_mean = df['is_correct'].mean() * 100

print(accuracy_manual, accuracy_mean)     # identical result
```

**What `.mean()` gives me, depending on column type:**

| Column type | What `.mean()` computes | How I interpret the result |
|---|---|---|
| Numeric (ages, prices, scores) | The plain arithmetic average | Just "the average value" |
| Boolean (`True`/`False`) | Technically still "the average," but since `True`=1/`False`=0 | **A proportion/percentage of `True` values** |
| Text/string (e.g., `category`) | ❌ Not supported — raises an error | There's no mathematical "average" of words; use `.value_counts()` instead to find the most common value |

**Example of the numeric case (no boolean trick involved):**
```python
ages = pd.Series([20, 30, 40, 50])
ages.mean()   # → 35.0, just a plain average — nothing special here
```

**Memorable rule:** `.mean()` always computes the same thing (sum ÷ count) —
it just happens to double as "percentage of `True`" specifically when the
column is boolean, because of the `True`=1/`False`=0 trick. On any other
numeric column, it's a perfectly ordinary average.

---

### 🏷️ Q10: Why did my `"%"` print in a weird spot, way below all the numbers?

**What happened (the bug I ran into):**
```python
category_accuracy = df.groupby('category')['is_correct'].mean() * 100
print("Category-wise accuracy:", round(category_accuracy, 2), "%")
```
I expected something like `Allergy: 30.00%` per line, but instead got:
```
Category-wise accuracy:
category
Allergy       30.00
Diagnosis     50.00
Follow-up     50.00
Medication    58.33
Name: is_correct, dtype: float64 %
```
The `%` ended up stuck after `dtype: float64` — nowhere near the actual
numbers!

**Short answer:** `category_accuracy` isn't a single number — it's a whole
**pandas Series** (one row per category, plus a footer line pandas always
adds). `print()` just glues its arguments together with spaces, **in one
block**, not "per line" — so the `"%"` got stuck after the *entire* Series
output, including its footer, instead of next to each percentage.

**Why it matters — the core misunderstanding to avoid:**
- `df['is_correct'].mean()` (from Q9) → produces **one single number** → a
  trailing `"%"` in `print()` lands right next to it, no surprises.
- `df.groupby('category')['is_correct'].mean()` → produces **a Series of
  multiple numbers** (one per category) → `print()` treats that whole,
  multi-line Series as **one single argument**, so anything I add after it
  (like `"%"`) gets tacked onto the very end of the whole block — after the
  last line, not after each value.

**How `print()` actually behaves with multiple arguments (the root cause):**
`print(a, b, c)` prints `a`, then a space, then `b`, then a space, then `c` —
treating each argument as one unit, whatever that unit happens to look like
(a short string, a number, or — in this case — an entire multi-line table).
Python has no idea a Series "ends" before its `Name:`/`dtype:` footer; it
just prints the whole thing as-is, then appends whatever comes next.

**Fix #1 — loop through each category and build a clean string per row:**
```python
for category, acc in category_accuracy.items():
    print(f"{category}: {round(acc, 2)}%")
```
Output:
```
Allergy: 30.0%
Diagnosis: 50.0%
Follow-up: 50.0%
Medication: 58.33%
```

**Fix #2 — if I just want a label above the whole block (simpler, less precise):**
```python
print("Category-wise accuracy (%):")
print(round(category_accuracy, 2))
```

**When should I reach for Fix #1 vs. Fix #2?**

| Use... | When... |
|---|---|
| **Fix #1** (loop) | I want **clean, unambiguous, presentable output** — e.g., for Task 3's category-accuracy step, or anything I might copy into a written reflection/error-analysis report. Each `%` is clearly attached to its own category, no guessing needed. |
| **Fix #1** (loop) | I plan to **reuse the formatted values later** — e.g., save them to a list, write them to a file, or build a chart from them. |
| **Fix #2** (label + plain print) | I'm just **quickly checking/debugging** during analysis and don't need perfect formatting — I just want to glance at the numbers fast. |
| **Fix #2** (label + plain print) | I want to **keep pandas' aligned table layout** (category names and numbers lined up in neat columns) — looping loses that visual alignment since each line prints on its own. |

**My rule of thumb for this project:** since Task 3 is about *inspecting and
later writing up findings*, Fix #1's cleaner per-category labels make
results easier to reference later (e.g., in an error-analysis write-up or
comparing against Week 3's metrics). I'll save Fix #2 for quick, throwaway
checks while still exploring the data.

**Memorable rule:** before adding a trailing label like `"%"` after a pandas
result, ask: *"is this a single number, or a whole Series/table?"* — a
single number: trailing text is safe. A Series/table: loop through it first
(`.items()`), or print the label on its own separate line instead.

---

### 🪞 Q13: Step E reflection — what did the case-insensitive match actually fix, and what does that tell me?

**Short answer:** The case-insensitive comparison from Step D only fixes
near-misses caused by **capitalization** — e.g. `CASE031`
("Hypertension" vs. "hypertension"). Every other near-miss category still
gets marked incorrect, even though several of those answers aren't
genuinely wrong — they're just **incomplete**, **reworded**,
**abbreviated**, or phrased with **different units/terms**:

| Case | Expected | AI response | What's really going on |
|---|---|---|---|
| CASE032 | Type 2 Diabetes | Diabetes | Incomplete — missing "Type 2" |
| CASE034 | Albuterol | Albuterol inhaler | Extra word, same meaning |
| CASE035 | Penicillin | Penicillin allergy | Extra word, same meaning |
| CASE036 | No known allergies | NKDA | Abbreviation of the same fact |
| CASE040 | Upper Respiratory Infection | URI | Abbreviation of the same fact |
| CASE037 | 2 weeks | 14 days | Same duration, different unit |
| CASE038 | 1 month | 4 weeks | Same duration, different unit |
| CASE039 | Myocardial Infarction | Heart attack | Same condition, different term |

**Why it matters:** all eight of these get flagged as *incorrect* purely
because exact/case-insensitive text matching can't recognize equivalent
*meaning* — not because the AI was actually wrong. In classifier terms,
these are **false negatives on "is this correct?"**: the metric says no,
but a human reviewer would often say yes (or "close enough"). This is the
core limitation Task 3 is designed to surface: **no purely text-based
matching rule can fully capture correctness, because meaning and exact
text aren't the same thing.**

**Why one metric isn't enough — three complementary layers:** this is
exactly why the roadmap builds up multiple metrics instead of just one:
1. **Exact match** (`exact_match()`, Week 3) — strict, catches only
   identical (or case-normalized) answers. Good for flagging anything
   that needs a second look, but produces false negatives like the table
   above.
2. **Completeness** (`completeness()`, Week 3) — checks whether the
   required key terms appear *anywhere* in the response, so it can catch
   cases like CASE032 (missing "Type 2") or reworded answers like
   CASE034/035, without needing an exact match.
3. **Semantic/root similarity** (`semantic_match()`, Week 5) — compares
   *meaning* using embeddings, so it can catch cases like CASE037/038/039
   where the words are completely different but the meaning is the same,
   which no amount of normalization or keyword-checking can fix.

**Memorable rule:** when a near-miss case fails exact match, ask *"is this
wrong, incomplete, reworded, or just a different unit/term for the same
thing?"* — the answer tells you which metric (exact match, completeness,
or semantic similarity) is actually the right tool to catch it.

---

### 🎯 Q14: Why are precision, recall, F1, and accuracy named/calculated the way they are?

**Short answer:** each one answers a different question about a classifier's
mistakes, using my `classification_metrics.py` allergy example
(TP=8, FN=2, FP=3, TN=7):

| Metric | Formula | Question it answers | My result |
|---|---|---|---|
| **Accuracy** | `(TP+TN) / (TP+TN+FP+FN)` | "How often was I right, overall?" | 0.75 |
| **Precision** | `TP / (TP+FP)` | "When I said *yes*, how often was I actually right?" | 0.73 |
| **Recall** | `TP / (TP+FN)` | "Of everything *actually* positive, how many did I catch?" | 0.80 |
| **F1** | `2·(precision·recall)/(precision+recall)` | "A single balanced score — punishes a model that's great at one but bad at the other" | 0.76 |

**Why the names make sense:**
- **Precision** = only looking at the things I *labeled* positive
  (`TP + FP`) and asking how "precise"/trustworthy that label was — few
  false alarms = high precision.
- **Recall** comes from search/information-retrieval: "did I *recall*
  (retrieve) all the relevant items?" It only looks at the things that were
  *actually* positive (`TP + FN`) and asks how many I found.
- **F1** is short for the **F-measure** (1970s info-retrieval research) —
  the "1" means precision and recall are weighted equally. It's a
  **harmonic mean**, not a plain average, because the harmonic mean
  punishes imbalance harshly: precision=1.0 and recall=0.01 averages to
  ~0.5 (looks fine!) but harmonic-means to ~0.02 (correctly flags a
  terrible model).

**Memorable rule:** precision = "can I trust my yeses?", recall = "did I
find all the real ones?", F1 = "don't let a great score on one hide a
terrible score on the other."

---

### 🎣 Q15: Why does recall = 1 usually mean precision is low, and vice versa?

**Short answer — the fishing net analogy:** imagine fishing for one species
in a lake full of mixed fish (the "actual positives" are the target
species).

- **To get recall = 1** (catch every target fish, miss none): cast the
  *widest possible net* — scoop up almost everything in the lake. I'll
  definitely catch all my target fish, but the net now also has lots of
  other species in it (false positives) → **precision drops**, because a
  smaller share of my catch is actually what I wanted.
- **To get precision = 1** (everything I caught is genuinely correct, zero
  mistakes): only scoop up fish I'm *100% sure* are the right species —
  very selective. Zero wrong catches, but I also leave behind several real
  target fish I wasn't confident about → **recall drops**, because I
  didn't catch all of them.

**Why it matters — it's one dial, not two:** both metrics are controlled by
the *same dial* — how willing my model is to say "Yes." Turning the dial
toward "say yes more often" always raises recall (catches more real
positives) but also raises false positives (drags precision down).
Turning it toward "only say yes when very confident" does the opposite.
I can't max out both with the same dial — I'm always sliding along one
tradeoff curve. This is exactly why F1 exists: it's a single number that
keeps me honest about *both* sides of that dial at once.

**Memorable rule:** a wider net always helps recall and hurts precision; a
more selective net always helps precision and hurts recall — the fix isn't
"maximize both," it's "pick the right spot on the dial for the problem,"
and use F1 to check you haven't gone too far either way.

---

### 🔁 Q16: In `sum(1 for term in required_terms if ...)`, is `term` a special Python word?

**Short answer:** No — `term` is just an ordinary variable name *I* chose,
the same way `category` or `case` are variable names in my other loops. It
has no special meaning to Python; I could rename it to `word` or `x` and
the code would behave identically.

**Why it matters — this is a generator expression, not new syntax:** the
line from `evaluation_metrics.py`'s `completeness()` function —

```python
matched = sum(
    1 for term in required_terms
    if term.lower() in actual
)
```

— is a compact, one-line version of a normal `for` loop. Unrolled, it's
exactly this:

```python
count = 0
for term in required_terms:    # "term" = one item from the list, each pass
    if term.lower() in actual:
        count += 1
matched = count
```

`required_terms` is a *list* (e.g. `["hypertension", "diabetes"]`), so each
single item inside it is naturally "one term" — that's why I named the
loop variable `term`, purely for readability. This is the same pattern as
Q7's `[case["expected"] for case in case_data]`, just used inside `sum()`
instead of building a list.

**The real Python keywords here are `for`, `in`, and `if`** — those *are*
reserved words and can't be reused as variable names (`for = 5` is a
`SyntaxError`). `term`, like `category`, `case`, and `acc` elsewhere in my
code, is just a name I invented.

**Memorable rule:** in `for X in Y`, `X` is always a name *I* invent to mean
"one item from Y" — Python attaches no meaning to the word itself; it's
there purely so the code reads clearly to a human.

---

## Week 4 & 5 (exploring ahead)

### 🔀 Q11: How do I compare two AI model versions, and does that touch TP/FP/FN again?

**Short answer:** Comparing v1 vs. v2 just means running the **same accuracy
calculation I already know** twice — once per version — then subtracting
the two results. It does **not** mean recomputing TP/FP/FN/TN on the raw
cases, because that framework only applies to a true binary (Yes/No)
condition, and my diagnosis-matching task isn't naturally binary.

**Why it matters:** It's tempting to assume "classification metrics" (TP/FP/
FN/TN) apply everywhere once I've learned them (Week 3, Task 1's allergy-
mention example), but they only make sense when there's a clear positive/
negative condition. My clinical cases dataset is open-text matching across
many categories — there's no single "positive class," so TP/FP/FN/TN doesn't
directly map onto it.

**Setting up the comparison (what actually changes):**
1. Rename the existing `ai_response` column to `ai_response_v1`.
2. Add a new `ai_response_v2` column — simulated answers representing a
   hypothetically "improved" model (I make these up myself, deliberately
   fixing some of v1's wrong answers).
3. Run the *same* accuracy formula from `analyze_cases.py` twice:
```python
df["v1_correct"] = (df["expected"] == df["ai_response_v1"])
df["v2_correct"] = (df["expected"] == df["ai_response_v2"])

v1_accuracy = df["v1_correct"].mean() * 100   # same .mean() trick as Q9
v2_accuracy = df["v2_correct"].mean() * 100

improvement = v2_accuracy - v1_accuracy
```

**⚠️ Important side effect — this breaks existing code.** Renaming
`ai_response` → `ai_response_v1` means any script still referencing
`df['ai_response']` (like `analyze_cases.py`) will crash with a `KeyError`
the moment the column no longer exists under that name. **Fix:** update
every script that references the old column name in the *same* step as the
rename — treat the rename + script update as one atomic change, not two
separate steps.

**A genuinely useful advanced idea — evaluating the metrics themselves with
TP/FP/FN/TN:** even though TP/FP/FN/TN don't apply to the raw cases, they
*do* apply if I reframe the question as **"how good is each evaluation
metric at judging correctness?"**
- I manually judge each near-miss case myself: "is this response *actually*
  correct in real life?" → this becomes my ground truth.
- Each metric (`exact_match`, `completeness`, `semantic_match`) makes its own
  True/False prediction.
- Comparing metric vs. my judgment:
  - **TP** = metric says correct, I agree
  - **FP** = metric says correct, but I think it's actually wrong
  - **FN** = metric says incorrect, but I think it's actually correct — e.g.
    CASE037 (`"2 weeks"` vs. `"14 days"`): `exact_match()` is a false
    negative *of itself as a classifier*, since it wrongly rejects something
    I'd call correct
  - **TN** = metric says incorrect, I agree

Doing this for all three metrics lets me show `semantic_match()` has fewer
false negatives than `exact_match()` — a precise, portfolio-worthy way to
demonstrate that my newer metric genuinely fixed a real weakness, not just
"felt" better.

**Memorable rule:** TP/FP/FN/TN need a real Yes/No condition to mean
anything. If my data doesn't have one, I either (a) leave classification
metrics out and just compare accuracy, or (b) create a Yes/No condition on
purpose — like judging "is my evaluation metric's answer actually correct?"

### 📁 Q12: New files for v1/v2, or edit `clinical_cases.csv` directly — and what about GitHub?

**Short answer:** Edit the same `clinical_cases.csv` in place (rename the
column, add the new one) rather than creating separate files — one evolving
dataset matches the "single growing project" approach from Q6's JSON/
Pandas/SQL comparison and from the README "Project Journey" idea.

**Why it matters — the GitHub catch:** my `.gitignore` currently excludes
`clinical_cases.csv` entirely (added earlier when I flagged the data as
potentially sensitive). That means **the dataset itself — including the new
v1/v2 comparison columns — won't be visible on GitHub at all**, only my
code will be. Worth deciding on purpose whether that's still what I want,
since the data is fictional/synthetic.

**Checklist for setting this up as one clean push:**
1. Do the rename + new column + script updates + `compare_models.py` as
   **one coherent commit** (or a tight sequence), not scattered changes.
2. Write a commit message that says what changed and why, e.g.:
   `"Week 4: compare AI v1 vs v2 (rename ai_response→ai_response_v1, add v2 column, add compare_models.py)"`
3. Decide whether `clinical_cases.csv` (and `model_comparison_results.csv`,
   the output file `compare_models.py` generates) should stay gitignored or
   become visible, now that there's an actual portfolio reason to show the
   dataset.

**Memorable rule:** a rename of a shared column (or file) is never "just a
rename" — always check what else in the project depends on the old name
before changing it, and update everything in the same step.

### 🪄 Q17: What's the actual line between "Inaccuracy" and "Hallucination" in `AI_error_type`?

**Short answer:** it comes down to one question — **is the correct/expected
value still present in the AI's answer, with something extra added on top,
or is it gone entirely, replaced by something else?**

| | Inaccuracy | Hallucination |
|---|---|---|
| Is the true answer still there? | **No** — it's gone, replaced | **Yes** — fully intact |
| What happened? | A wrong value stands **in place of** the correct one | An unconfirmed extra fact is **added on top of** the correct one |
| Example | CASE018: expected "Ibuprofen," AI said "Acetaminophen" — Ibuprofen is nowhere in the response, a different drug took its place | CASE046: expected "Shellfish," AI said "Shellfish **and peanuts**" — Shellfish survived intact, "peanuts" is pure addition |

- **Inaccuracy = substitution or denial.** The truth is *missing*, and a
  wrong value (or an outright "no") occupies its place. This is why
  Inaccuracy is always paired with `Omission (finding)` in my
  `AI_error_type` tags — losing the truth and stating a falsehood are the
  same event, happening together.
- **Hallucination = pure addition.** The truth is *preserved*, nothing is
  missing, but something unverified got tacked on. That's why CASE046 has
  no `Omission` tag at all — nothing was dropped.

**Why the line matters clinically:** a substitution/denial is a
**completeness + correctness failure** (the real information is lost *and*
a wrong one is asserted instead), while a hallucination is a
**correctness-only failure caused by excess** — the AI gave everything it
needed to, plus something invented that didn't belong. Arguably the riskier
failure mode, since a clinician might act on the fabricated addition
without ever noticing the core answer was actually fine.

**Edge case to remember if I add more cases later:** the discriminator is
"was it added vs. substituted," not "was it wrong." If the AI ever adds an
extra fact that is itself also definitively false (not just unconfirmed),
that's still Hallucination in this scheme, not Inaccuracy — because
something new was *added*, nothing true was *replaced*.

**Memorable rule:** Inaccuracy = the truth is gone and something wrong took
its seat. Hallucination = the truth is still sitting there, something
uninvited just pulled up a chair next to it.

