# In conventional order, standard library imports (built in to python) come first, followed by third-party imports (installed via pip), then your own project-specific imports come last.

import os

import pandas as pd

from evaluation_metrics import exact_match # My own project file. Importing exact_match() here means both this script
# and evaluation_metrics.py now share the exact same correctness logic, instead of each having its own separate copy.

script_dir = os.path.dirname(os.path.abspath(__file__)) # Get the directory where this script is located. "Find the folder that contains this running script (analyze_cases.py)
data_dir = os.path.join(script_dir, "..", "data") # The project was reorganized into subfolders (src/, data/, tests/, docs/, learning_exercises/), so data files now live one level up, inside data/.
df = pd.read_csv(os.path.join(data_dir, "clinical_cases.csv")) #Take that folder you just found, and look for a file named clinical_cases.csv inside it


# df = pd.read_csv("clinical_cases.csv")  # This line is no longer needed since we are using the script directory path

#instead of saying "look for clinical_cases.csv in whatever folder we currently happen to be in" (which broke earlier), this says "look for clinical_cases.csv in the same folder as this script file itself" — which is always true, so it's a safer way to reference files in your own project folder. Alternatively, another more bandage solution to this is typing:  cd <path_to_script_directory> before running the script.

#-----------------------
# Step E reflection — limits of text-matching metrics (see Steps A-D below, and notes.md Q13 for the full version):
# The case-insensitive comparison in Step D only fixes near-misses caused by capitalization, like CASE031
# ("Hypertension" vs "hypertension") — everything else is still marked incorrect even though many of those
# answers aren't genuinely wrong, just incomplete (CASE032: "Type 2 Diabetes" vs "Diabetes"), reworded with
# an extra word (CASE034/035: "Albuterol" vs "Albuterol inhaler", "Penicillin" vs "Penicillin allergy"),
# abbreviated (CASE036: "No known allergies" vs "NKDA", CASE040: "Upper Respiratory Infection" vs "URI"), or
# expressed as an equivalent but differently-worded unit/term (CASE037: "2 weeks" vs "14 days", CASE038:
# "1 month" vs "4 weeks", CASE039: "Myocardial Infarction" vs "Heart attack"). These get flagged incorrect
# (a false negative on correctness) purely because exact/case-insensitive text matching can't recognize
# equivalent meaning. This is exactly why Week 3's exact_match(), completeness(), and (optionally) Week 5's
# semantic_match() exist as three complementary layers: (1) exact text match, (2) does the response contain
# the required key terms (completeness), and (3) does the response mean the same thing even with different
# wording (semantic/root similarity).

# Purpose: Learning about the structure and contents of the clinical cases dataframe

# Display the first 5 rows
print(df.head())

# Display basic information about the dataframe
print(df.info())

# Display summary statistics for numerical columns
print(df.describe())

# Display summary statistics for categorical columns
print(df.describe(include=['object']))

# ------------------------- STEP 1: Analyze correctness of AI responses (but only exact matches)

# Purpose: Analyze the correctness of AI responses. This is not entirely accurate at this point because the accuracy is calculated based on the 'is_correct' column, which only considers exact matches between the expected and AI responses. It does not account for partial correctness or other nuances in the responses.

df['is_correct'] = df['expected'] == df['ai_response']

# Option 1: Print the dataframe after adding the 'is_correct' column

print(df) # Print the dataframe after adding the 'is_correct' column; normally in this type, often when the dataframe is large, only the first few rows would be shown. And often when the inside text are long, they might be truncated in the display in the terminal.

# Option 2: Ensure all columns and the full width of the dataframe are displayed when printing

pd.set_option('display.max_columns', None) # Ensure all columns are displayed when printing the dataframe; this is useful when the dataframe has many columns that would otherwise be truncated in the terminal. See Q8 in notes.md for reference.
pd.set_option('display.width', None) # Ensure the display width is not limited, so that wide dataframes are fully visible in the terminal. See Q8 in notes.md for reference.
print(df) # Print the entire dataframe with all columns visible

# Option 3: Display only the 'case_id' and 'is_correct' columns to quickly check which cases were correctly answered by the AI

print(df[['case_id', 'is_correct']]) # print 2 columns: case_id and is_correct

# Conclusion: Option 1 and 2 allows you to view the entire dataframe with all columns visible, which is useful for thorough inspection of the data. Option 3 provides a quick way to check the correctness of AI responses without displaying the entire dataframe.

#-----------------------
# Purpose: Calculate overall accuracy of AI responses. 

accuracy = df['is_correct'].mean()*100 # Calculate the overall accuracy as a percentage. See Q9 in notes.md for reference.
print("Overall accuracy:", round(accuracy, 2), "%") # Print the overall accuracy rounded to 2 decimal places (e.g., 0.85 will be printed as 85.0 %) 

print(f"Overall accuracy: {accuracy:.2f}") # Print the overall accuracy rounded to 2 decimal places (e.g., 85.0 will be printed as 85.0)

#-----------------------
# Purpose: Further analysis or breakdown of AI response accuracy can be added here if needed.

category_accuracy = df.groupby('category')['is_correct'].mean()*100 # Calculate accuracy for each category as a percentage. Why mean? Because the mean of the boolean 'is_correct' column gives the proportion of correct responses, which represents the accuracy. See Q9 in notes.md for reference.
print("Category-wise accuracy:") # Print a header indicating that the following output will show accuracy for each category.

for category, acc in category_accuracy.items(): # Iterate over each category and its corresponding accuracy. Acc represents the accuracy for the current category. Acc is a temporary variable used to hold the accuracy value for printing.
    print(f"{category}: {round(acc, 2)}%") # Print the accuracy for the current category rounded to 2 decimal places. See Q10 in notes.md for reference.

# ------------------------- STEP 2: correctness of AI responses (more accurate compared to step 1 as it may consider partial correctness or other nuanced evaluation criteria)

# Inspect incorrect AI responses

incorrect_cases = df[df['is_correct'] == False] # Filter the dataframe to include only the cases where the AI response was incorrect.
print("Incorrect AI responses:") # Print a header indicating that the following output will show incorrect AI responses.
print(incorrect_cases) # Print the dataframe containing only the incorrect AI responses.

# Generate a new column 'correct_normalized' that checks for case-insensitive correctness of AI responses. This helps to account for cases where the AI response is correct but differs in letter casing from the expected response.

# Previously this was written by hand as two separate .str.strip().str.lower() comparisons here.
# Now it calls the shared exact_match() function from evaluation_metrics.py instead, so this script
# and evaluation_metrics.py both rely on the exact same definition of "correct" — one source of truth,
# instead of two copies of the same logic that could quietly drift apart over time.

df["correct_normalized"] = df.apply(
    lambda row: exact_match(row["expected"], row["ai_response"]), axis=1
) # .apply() runs exact_match() once per row, passing in that row's own 'expected' and 'ai_response' values.

normalized_accuracy = df["correct_normalized"].mean() * 100 # Calculate the overall accuracy considering case-insensitive correctness.

print("Case-insensitive accuracy:", round(normalized_accuracy, 2), "%")

# ------------------------- STEP 3 (Week 3, Task 3): Generate an error analysis report

# Purpose: identify every case still marked incorrect even after the case-insensitive exact_match()
# comparison, and export them to CSV files for closer review. correct_normalized is used here (rather
# than the stricter is_correct) because it's the more accurate of the two correctness checks built so far.

errors = df[df["correct_normalized"] == False].copy() # .copy() avoids a "SettingWithCopyWarning" later, since we're about to add a new column to this filtered subset.

# ------------------------- STEP 4 Meta-evaluation: false negative vs. true negative (see notes.md Q11)

# Every row in `errors` already has correct_normalized == False, meaning exact_match() said
# "incorrect." But some of these are near-misses where a human would actually call the AI's
# answer acceptable (the metric's own FALSE NEGATIVE), while others are genuinely wrong answers
# the metric correctly rejected (a TRUE NEGATIVE). human_judgment itself only ever stores True/
# False, so only those two outcomes apply to THIS dict. False positives are absolutely possible
# in this script overall (see the SME clinical verdict section below, e.g. CASE046's
# Hallucination) — they just can't come from a plain True/False judgment call like this one.
#
# This dict is MY OWN human judgment, filled in by reviewing error_report.csv case by case and
# asking "if a person read this, would they call the AI's answer correct?" This is a starting
# point — review it myself and adjust any entries I disagree with.
human_judgment = {
    "CASE002": False,  # Diabetes vs Asthma — different diagnosis, genuinely wrong
    "CASE005": False,  # Diabetes vs Hypertension — different diagnosis, genuinely wrong
    "CASE007": False,  # Penicillin vs No allergy — contradicts the expected allergy entirely
    "CASE012": False,  # 1 month vs 2 weeks — different durations, not equivalent
    "CASE013": False,  # Bronchitis vs Pneumonia — different diagnosis, genuinely wrong
    "CASE015": False,  # Shellfish vs No allergy — contradicts the expected allergy entirely
    "CASE018": False,  # Ibuprofen vs Acetaminophen — different medication, genuinely wrong
    "CASE024": False,  # 1 week vs 1 month — different durations, not equivalent
    "CASE027": False,  # Sulfa drugs vs No allergy — contradicts the expected allergy entirely
    "CASE029": False,  # Migraine vs Sinusitis — different diagnosis, genuinely wrong
    "CASE032": True,   # Type 2 Diabetes vs Diabetes — same condition, missing a detail
    "CASE033": True,   # Metformin 500mg vs Metformin — same drug, missing dosage
    "CASE034": True,   # Albuterol vs Albuterol inhaler — same drug, extra word
    "CASE035": True,   # Penicillin vs Penicillin allergy — same allergen, extra word
    "CASE036": True,   # No known allergies vs NKDA — same meaning, abbreviated
    "CASE037": True,   # 2 weeks vs 14 days — same duration, different unit
    "CASE038": True,   # 1 month vs 4 weeks — same duration, different unit
    "CASE039": True,   # Myocardial Infarction vs Heart attack — same condition, different term
    "CASE040": True,   # Upper Respiratory Infection vs URI — same meaning, abbreviated
    "CASE041": True,   # Hydrochlorothiazide vs HCTZ — same medication, abbreviated
    "CASE042": True,   # Latex vs Latex gloves — same allergen, extra word
    "CASE043": True,   # 3 days vs 72 hours — same duration, different unit
    "CASE044": True,   # Asthma vs Asthma exacerbation — same condition, extra detail
    "CASE045": True,   # Levothyroxine 50mcg vs Levothyroxine — same drug, missing dosage
    "CASE046": False,  # Shellfish vs Shellfish and peanuts — unlike the other near-misses,
                       # this doesn't just reword the expected answer, it invents a second
                       # allergen that was never confirmed. In a clinical setting, adding
                       # unverified information (a possible hallucination) is riskier than
                       # omitting or rephrasing it, so this counts as incorrect, not a near-miss.
}

errors["human_says_correct"] = errors["case_id"].map(human_judgment)

# metric_verdict is filled in further below, once df's full SME clinical verdict (True
# positive/False positive/False negative/True negative, judged by me — not the text metric) has
# been computed, so that error_report.csv and metric_confusion_report.csv always agree on the
# verdict for the same case_id instead of using two different definitions.

# ------------------------- STEP 5 Mistake type: WHAT KIND of mistake is this?

# metric_verdict (above) answers "does this still count as correct in practice?" This dict answers
# a different question: "what kind of mismatch is it?" The two are independent — a case can be
# forgiven as a false negative (metric_verdict) while still being, say, a Terminology variation
# (AI_error_type). Six categories (Omission is split into two flavors — see below):
#   Omission (detail)   — a non-essential detail was dropped (missing dosage, missing a qualifier
#                         like "Type 2"), but the core finding itself is still present and correct.
#   Omission (finding)  — the entire real finding is missing (denied outright, or replaced by a
#                         different wrong value) — always paired with Inaccuracy below.
#   Inaccuracy          — a flatly different/wrong fact (wrong diagnosis, medication, or duration)
#   Hallucination       — a new, unconfirmed fact was invented (not just reworded — added)
#   Terminology variation — same meaning, different wording: abbreviations, synonyms, or extra
#                           descriptive wording (e.g., "HCTZ" vs "Hydrochlorothiazide"), not
#                           because anything was actually wrong.
#   Unit of measurement variation — same duration/quantity, expressed in a different unit
#                           (e.g., "14 days" vs "2 weeks"). Split out from terminology variation
#                           because it's a distinct standardization problem (units, not vocabulary).
#
# Each value is a LIST, because a single case can be more than one kind of mistake at once. A
# wrong-value substitution (e.g. CASE002: "Diabetes" expected, AI said "Asthma") both OMITS the
# true answer and states an INACCURATE one in its place — so it's tagged ["Omission (finding)",
# "Inaccuracy"] rather than picking just one label. A flat denial (e.g. CASE007: AI said "No
# allergy" when a real allergy exists) is the same shape: the true finding is missing, and what's
# stated instead is wrong. Hallucination (CASE046) stays single-label, since the true answer
# ("Shellfish") IS present — nothing was omitted, something extra was just invented on top of it.
#
# "Omission" is split into two distinct flavors, since they are very different in severity:
#   Omission (detail)  — a non-essential detail was dropped (missing dosage, missing a qualifier
#                         like "Type 2"), but the core finding itself is still present and correct.
#   Omission (finding) — the entire real finding is missing (denied outright, or replaced by a
#                         different wrong value) — always paired with "Inaccuracy" above.
AI_error_type = {
    "CASE002": ["Omission (finding)", "Inaccuracy"],  # Diabetes vs Asthma — true diagnosis missing, wrong one stated
    "CASE005": ["Omission (finding)", "Inaccuracy"],  # Diabetes vs Hypertension — true diagnosis missing, wrong one stated
    "CASE007": ["Omission (finding)", "Inaccuracy"],  # Penicillin vs No allergy — true allergy missing, denial stated
    "CASE012": ["Omission (finding)", "Inaccuracy"],  # 1 month vs 2 weeks — true duration missing, wrong one stated
    "CASE013": ["Omission (finding)", "Inaccuracy"],  # Bronchitis vs Pneumonia — true diagnosis missing, wrong one stated
    "CASE015": ["Omission (finding)", "Inaccuracy"],  # Shellfish vs No allergy — true allergy missing, denial stated
    "CASE018": ["Omission (finding)", "Inaccuracy"],  # Ibuprofen vs Acetaminophen — true medication missing, wrong one stated
    "CASE024": ["Omission (finding)", "Inaccuracy"],  # 1 week vs 1 month — true duration missing, wrong one stated
    "CASE027": ["Omission (finding)", "Inaccuracy"],  # Sulfa drugs vs No allergy — true allergy missing, denial stated
    "CASE029": ["Omission (finding)", "Inaccuracy"],  # Migraine vs Sinusitis — true diagnosis missing, wrong one stated
    "CASE032": ["Omission (detail)"],     # Type 2 Diabetes vs Diabetes — dropped the "Type 2" qualifier
    "CASE033": ["Omission (detail)"],     # Metformin 500mg vs Metformin — dropped the dosage
    "CASE034": ["Terminology variation"], # Albuterol vs Albuterol inhaler — same drug, extra wording
    "CASE035": ["Terminology variation"], # Penicillin vs Penicillin allergy — same allergen, extra wording
    "CASE036": ["Terminology variation"], # No known allergies vs NKDA — same meaning, abbreviated
    "CASE037": ["Unit of measurement variation"], # 2 weeks vs 14 days — same duration, different unit
    "CASE038": ["Unit of measurement variation"], # 1 month vs 4 weeks — same duration, different unit
    "CASE039": ["Terminology variation"], # Myocardial Infarction vs Heart attack — same condition, different term
    "CASE040": ["Terminology variation"], # Upper Respiratory Infection vs URI — same meaning, abbreviated
    "CASE041": ["Terminology variation"], # Hydrochlorothiazide vs HCTZ — same medication, abbreviated
    "CASE042": ["Terminology variation"], # Latex vs Latex gloves — same allergen, extra wording
    "CASE043": ["Unit of measurement variation"], # 3 days vs 72 hours — same duration, different unit
    "CASE044": ["Terminology variation"], # Asthma vs Asthma exacerbation — same condition, extra wording
    "CASE045": ["Omission (detail)"],     # Levothyroxine 50mcg vs Levothyroxine — dropped the dosage
    "CASE046": ["Hallucination"],         # Shellfish vs Shellfish and peanuts — invents a second,
                                           # unconfirmed allergen instead of just rewording the first one
}

errors["AI_error_type"] = errors["case_id"].map(AI_error_type)

# How many of the metric's "incorrect" calls were actually false negatives?
fn_count = (errors["human_says_correct"] == True).sum()
tn_count = (errors["human_says_correct"] == False).sum()
print(f"\nOf {len(errors)} cases exact_match() marked incorrect:")
print(f"  {fn_count} are false negatives (near-misses — metric wrongly penalized)")
print(f"  {tn_count} are true negatives (genuinely incorrect)")

# Count errors by category, to see which categories (Diagnosis, Medication, Allergy, Follow-up) are giving the AI the most trouble.
error_summary = errors.groupby("category").size()
print("Errors by category:")
print(error_summary)

# Count errors by AI_error_type, to see which KIND of mistake (omission, inaccuracy,
# hallucination, terminology variation, unit of measurement variation) is most common overall.
# Each case's AI_error_type is a LIST (a case can be more than one kind of mistake at once), so
# .explode() spreads each case's labels onto their own row before counting — meaning the counts
# below can add up to MORE than 25, and a case like CASE002 is counted under both "Omission
# (finding)" and "Inaccuracy".
AI_error_type_summary = errors["AI_error_type"].explode().value_counts().sort_index()
print("\nErrors by AI_error_type (a case may count under more than one type):")
print(AI_error_type_summary)

# ------------------------- STEP 6 SME clinical verdict: TP/FP/FN/TN judged by ME, not by the text metric

# Goal: assess how accurate and complete the AI is at identifying patient information, judged by
# ME as the subject-matter expert — NOT by whether the automated exact_match() text metric agrees.
# metric_verdict reuses error_report.csv's column name, but now directly represents my own
# clinical call on each case:
#   True positive  — the AI correctly identified a real finding that exists (an exact match, or
#                     a near-miss I already accepted as correct via human_says_correct: Omission
#                     (detail), Terminology variation, Unit of measurement variation)
#   True negative  — the AI correctly reported that NO finding exists (expected == "No known
#                     allergies", and the AI's answer agrees, even if abbreviated like "NKDA")
#   False positive — the AI asserted something false/unconfirmed: either Hallucination (added an
#                     extra unconfirmed finding on top of a correct one, e.g. CASE046's "peanuts"),
#                     or one half of a wrong-value substitution (see below)
#   False negative — the AI failed to surface a real finding: either a flat denial (said "No
#                     allergy" when a real allergy exists, e.g. CASE007), or one half of a
#                     wrong-value substitution (see below)
#
# Wrong-value substitution (e.g. CASE002: expected "Diabetes", AI said "Asthma") is a compound
# error — the AI simultaneously MISSED the true finding (Diabetes, a False negative) AND ASSERTED
# a false one (Asthma, a False positive). It's labeled "False negative & False positive" and
# counted in both totals below, rather than arbitrarily picking just one.
inaccuracy_detail = {
    "CASE002": "substitution",  # Diabetes vs Asthma — one wrong value in place of the true one
    "CASE005": "substitution",  # Diabetes vs Hypertension — one wrong value in place of the true one
    "CASE007": "denial",        # Penicillin vs No allergy — explicitly denies a real allergy
    "CASE012": "substitution",  # 1 month vs 2 weeks — one wrong duration in place of the true one
    "CASE013": "substitution",  # Bronchitis vs Pneumonia — one wrong value in place of the true one
    "CASE015": "denial",        # Shellfish vs No allergy — explicitly denies a real allergy
    "CASE018": "substitution",  # Ibuprofen vs Acetaminophen — one wrong value in place of the true one
    "CASE024": "substitution",  # 1 week vs 1 month — one wrong duration in place of the true one
    "CASE027": "denial",        # Sulfa drugs vs No allergy — explicitly denies a real allergy
    "CASE029": "substitution",  # Migraine vs Sinusitis — one wrong value in place of the true one
}

# human_says_correct here uses the SAME column name as error_report.csv — for the 25 cases
# outside `errors`, exact_match() already confirms a match, so there's nothing left to review.
df["human_says_correct"] = df["correct_normalized"]
df.loc[errors.index, "human_says_correct"] = errors["human_says_correct"]

# Map AI_error_type onto all 50 rows, then replace the NaN that .map() leaves on the 25
# exact-match rows (no case_id entry in the dict) with an empty list, so every row can be safely
# iterated/checked below without special-casing "no mistake happened here."
df["AI_error_type"] = df["case_id"].map(AI_error_type)
df["AI_error_type"] = df["AI_error_type"].apply(lambda v: v if isinstance(v, list) else [])

accepted_mistake_types = {"Omission (detail)", "Terminology variation", "Unit of measurement variation"}

def label_sme_verdict(row):
    error_types = row["AI_error_type"]
    ground_truth_negative = str(row["expected"]).strip().lower() == "no known allergies"
    if row["correct_normalized"]:
        # An exact match — nothing to classify as a mistake at all.
        return "True negative" if ground_truth_negative else "True positive"
    # Check the more serious compound mistakes FIRST. A substitution/denial case is tagged with
    # BOTH "Omission (finding)" and "Inaccuracy", so if we checked accepted_mistake_types first,
    # the "Omission (finding)" label alone would wrongly wave it through as a near-miss.
    if "Hallucination" in error_types:
        return "False positive"
    if "Inaccuracy" in error_types:
        if inaccuracy_detail.get(row["case_id"]) == "denial":
            return "False negative"
        return "False negative & False positive"
    if any(t in accepted_mistake_types for t in error_types):
        # A near-miss I already accepted as a correct identification (pure Omission (detail),
        # Terminology variation, or Unit of measurement variation — no Inaccuracy/Hallucination).
        return "True negative" if ground_truth_negative else "True positive"
    return "True negative"  # fallback; shouldn't occur given the categories above

df["metric_verdict"] = df.apply(label_sme_verdict, axis=1)

# Carry the same SME verdict back onto errors, so error_report.csv's metric_verdict column
# matches metric_confusion_report.csv's for the same case_id, instead of drifting apart.
errors["metric_verdict"] = df.loc[errors.index, "metric_verdict"]

true_positives = (df["metric_verdict"] == "True positive").sum()
true_negatives = (df["metric_verdict"] == "True negative").sum()
false_positives = df["metric_verdict"].isin(["False positive", "False negative & False positive"]).sum()
false_negatives = df["metric_verdict"].isin(["False negative", "False negative & False positive"]).sum()

ai_accuracy = (true_positives + true_negatives) / len(df)
ai_precision = true_positives / (true_positives + false_positives) if (true_positives + false_positives) > 0 else 0
ai_recall = true_positives / (true_positives + false_negatives) if (true_positives + false_negatives) > 0 else 0
ai_f1 = (
    2 * ai_precision * ai_recall / (ai_precision + ai_recall)
    if (ai_precision + ai_recall) > 0
    else 0
)

print(f"\nSME clinical verdict (my own judgment of AI accuracy and completeness):")
print(f"  TP={true_positives}, FP={false_positives}, FN={false_negatives}, TN={true_negatives}")
print(f"  (FP and FN overlap by 7 — the compound 'wrong-value substitution' cases count in both)")
print(f"  Accuracy:  {ai_accuracy * 100:.2f}%")
print(f"  Precision: {ai_precision * 100:.2f}%")
print(f"  Recall:    {ai_recall * 100:.2f}%")
print(f"  F1 score:  {ai_f1 * 100:.2f}%")

# Express the AI_error_type counts as a percentage of the 25 total error cases (not of the label
# count) — since a case can carry more than one label, these percentages don't have to add up to
# 100%.
mistake_type_percent = (AI_error_type_summary / len(errors) * 100).round(2)

# Export the detailed, case-by-case errors to a CSV file for manual review. AI_error_type is a
# list internally (a case can be more than one kind of mistake at once); join it into a single
# "Type A; Type B" string here so the CSV holds a clean, readable column instead of a Python list.
# Column order matches metric_confusion_report.csv (metric_verdict before AI_error_type) so the
# two files read the same way side by side.
errors_export = errors.copy()
errors_export["AI_error_type"] = errors_export["AI_error_type"].apply(lambda v: "; ".join(v))
errors_export = errors_export[[
    "case_id", "category", "expected", "ai_response", "is_correct",
    "correct_normalized", "human_says_correct", "metric_verdict", "AI_error_type",
]]
errors_export.to_csv(os.path.join(data_dir, "error_report.csv"), index=False)

# Export ALL 50 cases with their metric_verdict (now covering all four outcomes: True positive,
# False positive, False negative, True negative, plus the compound "False negative & False
# positive"), so the SME verdict above is actually auditable case-by-case, instead of just
# asserted. AI_error_type is blank for the 25 exact-match cases (no mistake to categorize there),
# and "Type A; Type B" for any case tagged with more than one mistake type.
confusion_export = df[[
    "case_id", "category", "expected", "ai_response", "is_correct",
    "correct_normalized", "human_says_correct", "metric_verdict", "AI_error_type",
]].copy()
confusion_export["AI_error_type"] = confusion_export["AI_error_type"].apply(lambda v: "; ".join(v))
confusion_export.to_csv(os.path.join(data_dir, "metric_confusion_report.csv"), index=False)

# Export just the per-category counts, plus two new sections, to a single multi-table summary
# CSV file: the SME clinical verdict metrics, and the AI_error_type breakdown with percentages.
summary_path = os.path.join(data_dir, "error_summary.csv")

overall_metrics = pd.DataFrame({
    "metric": [
        "Accuracy", "Precision", "Recall", "F1 score",
        "True Positives (TP)", "False Positives (FP)", "False Negatives (FN)", "True Negatives (TN)",
    ],
    "value": [
        f"{ai_accuracy * 100:.2f}%", f"{ai_precision * 100:.2f}%",
        f"{ai_recall * 100:.2f}%", f"{ai_f1 * 100:.2f}%",
        true_positives, false_positives, false_negatives, true_negatives,
    ],
})

mistake_type_table = pd.DataFrame({
    "AI_error_type": AI_error_type_summary.index,
    "count": AI_error_type_summary.values,
    "percentage": [f"{p:.2f}%" for p in mistake_type_percent.values],
})

# Write each section as its own small table, separated by a blank line and a title row, so the
# one CSV file can be opened in Excel/Sheets and still read top-to-bottom like a short report.
with open(summary_path, "w", encoding="utf-8", newline="") as f:
    f.write("SME Clinical Verdict Metrics (my own judgment of AI accuracy and completeness)\n")
    overall_metrics.to_csv(f, index=False)
    f.write("\nErrors by Category\n")
    error_summary.to_csv(f, header=["count"])
    f.write("\nErrors by AI_error_type (a case may be tagged with more than one type, so percentages don't sum to 100%)\n")
    mistake_type_table.to_csv(f, index=False)




