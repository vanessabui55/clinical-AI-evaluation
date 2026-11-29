# Clinical-AI-Evaluation 1.0

## Project Overview

This is a beginner Python project, my very first one actually, built while I'm learning AI Evaluation Engineering (see [learning_roadmap.md](./learning_roadmap.md)). It simulates evaluating a hypothetical AI model that screens electronic medical record (EMR) data and drafts clinical notes for clinicians.

I'm a clinician with a background in critical and cardiac care, and I've gotten curious about the growing role of AI in healthcare. AI scribes, analytics tools, and systems that read through EHR/EMR data and help with documentation are showing up more and more in clinical practice. My recent studies in Health Informatics pulled me further into the clinical AI evaluation side of things, mainly the question of how anyone actually knows if these tools are working well. That's what got this small project started. I'm learning to code so I can build a hypothetical case and see how accurately and completely an AI can read chart data and draft a progress note.

For 50 fictional clinical cases, the project compares the AI's response against an expected (ground-truth) value, then decides whether the AI was accurate and complete. It doesn't rely on exact text matching alone; I also weigh in my own judgment as the subject-matter expert (SME), the same way I'd double-check a colleague's note. The project reports the AI's accuracy, precision, recall, and F1 score, and sorts out why it got things wrong when it did.

No real patient information is included anywhere in this project. All 50 cases are fictional.

## Project Journey

A running log of how the evaluation approach changed over time, so reviewers can see the progression, not just the final result.

- **Week 1**: learned core Python (variables, lists/dictionaries, loops, functions) and built a tiny 5-case accuracy checker by hand.
- **Week 2**: scaled up to a 50-case dataset using Pandas/CSV/JSON, with accuracy/category/incorrect-case breakdowns, plus basic SQL filtering practice.
- **Week 3**: learned precision/recall/F1 from a worked example, then implemented reusable `exact_match()` and `completeness()` metrics, and built a first error-analysis report. Documented where simple text matching fails on near-miss cases (capitalization, abbreviations, synonyms, unit formats).
- **Week 4**: the core of this project. Built a full **SME clinical verdict confusion matrix**. Every case is labeled True positive / False positive / False negative / True negative based on my own clinical judgment of whether the AI's response is accurate and complete, not just whether the text matches exactly. Each error is also tagged with one or more `AI_error_type` labels (Omission (detail), Omission (finding), Inaccuracy, Hallucination, Terminology variation, Unit of measurement variation), and the project reports overall accuracy, precision, recall, and F1.
- **Next (Clinical-AI-Evaluation 2.0, future project)**: automate this evaluation process so it can work across much larger datasets, including embedding-based semantic similarity scoring to catch near-misses that exact-match and completeness couldn't (e.g. "2 weeks" vs. "14 days"). See [clinical-ai-evaluation-2.0-backlog.md](./clinical-ai-evaluation-2.0-backlog.md).

## Project Structure

```
clinical-AI-evaluation/
├── README.md                          # This file
├── learning_roadmap.md                # The 30-day learning plan this project was built from
├── notes.md                           # Running Q&A log of concepts learned along the way
├── conftest.py                        # Lets pytest find src/ modules from tests/
├── src/                                # The actual evaluation pipeline
│   ├── analyze_cases.py               #   Dataset analysis + SME clinical verdict (main script)
│   └── evaluation_metrics.py          #   exact_match() and completeness() functions
├── tests/
│   └── test_evaluation.py             # Automated pytest tests for src/evaluation_metrics.py
├── data/                               # All fictional case data + generated reports
│   ├── clinical_cases.csv             #   50 fictional evaluation cases
│   ├── error_report.csv               #   Cases flagged incorrect by exact_match()
│   ├── metric_confusion_report.csv    #   Per-case TP/FP/FN/TN verdict + error types
│   └── error_summary.csv              #   Aggregate accuracy/precision/recall/F1 + error-type breakdown
├── docs/
│   ├── confusion_matrix_definitions.md      # How TP/FP/FN/TN are defined, with real case examples
│   └── clinical-ai-evaluation-2.0-backlog.md # Deferred Week 5 content, scoped for the next project
└── learning_exercises/                 # Week 1-3 practice files, not part of the main pipeline
    ├── hello.py, lesson1_variables.py, lesson2_data_structures.py, ...
    ├── classification_metrics.py      #   Toy precision/recall/F1 worked example
    ├── sql_queries.py                 #   SQL filtering practice over data/clinical_cases.csv
    └── read_json_example.py, example-case.json
```

## Objectives

- Assess AI output correctness
- Evaluate response completeness
- Score accuracy and completeness via my own SME judgment (TP/FP/FN/TN), not just exact-text matching
- Identify and categorize *why* the AI got a case wrong
- Generate performance reports (accuracy, precision, recall, F1)

## Technologies

- Python
- Pandas
- pytest
- CSV, JSON, and basic SQL

## Evaluation Methodology

The project uses three methods, roughly in order of how much they rely on my own judgment versus plain text comparison:

1. **Exact-match comparison** (`exact_match()` in [evaluation_metrics.py](./src/evaluation_metrics.py)): does the AI's response match the expected value exactly, ignoring case and whitespace?
2. **Required-term completeness** (`completeness()` in [evaluation_metrics.py](./src/evaluation_metrics.py)): what fraction of required key terms appear anywhere in the response? (Documented limitation: it can't tell "has hypertension" apart from "denies any history of hypertension".)
3. **SME clinical verdict confusion matrix (TP/FP/FN/TN)**: the main method. [analyze_cases.py](./src/analyze_cases.py) labels every one of the 50 cases with my own clinical judgment of correctness (`label_sme_verdict()`), handling near-misses (accepted as correct), ground-truth-negative cases (e.g. "No known allergies"), and compound cases (a wrong-value substitution counts as both a false negative and a false positive). See [confusion_matrix_definitions.md](./docs/confusion_matrix_definitions.md) for the full, auditable definition of each outcome, with real case examples.

## Dataset

The project uses 50 fictional clinical information extraction examples in [clinical_cases.csv](./data/clinical_cases.csv) (`case_id`, `category`, `expected`, `ai_response`). Categories include Diagnosis, Medication, Allergy, and Follow-up. No real patient information is included.

## Results

Current headline metrics from [error_summary.csv](./data/error_summary.csv) (regenerate by running `src/analyze_cases.py`):

| Metric | Value |
|--------|-------|
| Accuracy | 78.00% |
| Precision | 82.22% |
| Recall | 78.72% |
| F1 score | 80.43% |
| True Positives (TP) | 37 |
| False Positives (FP) | 8 |
| False Negatives (FN) | 10 |
| True Negatives (TN) | 2 |

Because a handful of cases are compound (a wrong-value substitution is simultaneously a false negative and a false positive), `TP+FP+FN+TN` adds up to more than the 50 total cases. Accuracy is still computed as `(TP+TN) / 50`. See [confusion_matrix_definitions.md](./docs/confusion_matrix_definitions.md) for why.

### What these numbers actually mean

- **Accuracy (78.00%)** is the simplest number to read: out of all 50 cases, the AI's response was clinically correct, by my judgment and not just exact text, 78% of the time. On its own this isn't very useful, because it treats "missed a real allergy" and "used an abbreviation I'd accept anyway" the same way. That's why I also look at precision, recall, and the error-type breakdown below.
- **Precision (82.22%)** answers: *of everything the AI confidently told me was true, how much of it actually was?* At about 82%, roughly 1 in 6 of the AI's "positive" claims (a diagnosis, a medication, an allergy) was either made up or just plain wrong. In a real clinical workflow, low precision means a clinician has to double-check things the AI states with full confidence, which adds review work instead of saving time.
- **Recall (78.72%)** answers: *of everything that was actually true in the chart, how much did the AI actually catch?* At about 79%, roughly 1 in 5 real findings were missed by the AI entirely. This is the number that worries me most clinically. A missed real finding (a true allergy, a true diagnosis) doesn't come with a warning; it's only caught if a human happens to notice.
- **F1 score (80.43%)** is the balance point between precision and recall in one number. It's useful for a quick comparison between model versions down the line, but it hides which failure mode (false reassurance vs. false alarm) is actually driving the score, which is why I don't treat it as the headline metric either.

### Error types I found, and what they'd mean for real patient care

Of the 25 cases that weren't a clean true positive, here's the breakdown (full detail in `data/error_summary.csv` / [confusion_matrix_definitions.md](./docs/confusion_matrix_definitions.md)):

| AI_error_type | Count | % of errors | Example | Why it matters clinically |
|---|---|---|---|---|
| **Inaccuracy** | 10 | 40.00% | CASE002: expected "Diabetes," AI said "Asthma" | The AI stated a confident, specific, wrong fact in place of the true one. This is the error type I'd be most cautious about trusting unsupervised. A clinician reading a note that confidently says "Asthma" has no reason to suspect "Diabetes" was the real diagnosis, unless they go back to the source chart themselves. |
| **Omission (finding)** | 10 | 40.00% | CASE007: expected "Penicillin," AI said "No allergy" | The real finding is missing entirely, either denied outright or swapped for a wrong value. In clinical settings, a missed allergy or a dropped diagnosis isn't a formatting nitpick. It's the kind of gap that can directly change a treatment decision, for example prescribing a drug the patient is actually allergic to. |
| **Terminology variation** | 8 | 32.00% | CASE036: expected "No known allergies," AI said "NKDA" | Same clinical meaning, just abbreviated or reworded differently than expected. I judge these as correct, not an error in substance, but they're a good reminder that a text-only evaluation metric would have wrongly flagged these as failures. That's exactly why this project uses SME judgment on top of `exact_match()`. |
| **Omission (detail)** | 3 | 12.00% | CASE032: expected "Type 2 Diabetes," AI said "Diabetes" | A secondary detail got dropped, but the core finding is intact and correct. Lower-stakes than a missing finding, but still worth tracking. Losing "Type 2" vs. "Type 1" does matter for management even if "Diabetes" alone is technically true. |
| **Unit of measurement variation** | 3 | 12.00% | CASE037: expected "2 weeks," AI said "14 days" | Same real-world quantity, different unit. Judged correct, for the same reason as Terminology variation above: the clinical meaning is unchanged. |
| **Hallucination** | 1 | 4.00% | CASE046: expected "Shellfish," AI said "Shellfish and peanuts" | The AI kept the true finding but added something extra and unconfirmed. These are easy to miss, because the original fact looks right at a glance, so a reviewer skimming quickly could accept the added, unverified detail along with it. An invented allergy is the kind of thing that could unnecessarily restrict a patient's treatment options. |

A case can be tagged with more than one error type at once (for example, a wrong-value substitution is always both an Omission (finding) and an Inaccuracy: the true fact is gone, and a false one took its place), which is why the percentages above don't add up to 100%.

**The overall conclusion:** this AI model is reasonably good at getting things right when it does report them confidently and correctly (Precision ~82%), but it's weaker at not missing real findings (Recall ~79%). The errors it does make split almost evenly between stating something flatly wrong (Inaccuracy) and leaving something out entirely (Omission (finding)). Neither failure mode is something I'd want an unsupervised AI making on a real chart. This is a small project, but it's meant as an honest rehearsal of the kind of scrutiny I think these tools deserve before they touch real patient documentation.

## Limitations

- Small, fictional 50-case dataset, not evidence of real-world clinical AI performance
- The SME verdict is my own single judgment (informed by a critical/cardiac care clinical background), not a multi-reviewer consensus
- Simplified evaluation metrics, no semantic/embedding-based matching yet (planned for 2.0)
- No real model deployment or real clinical validation

## How to Run

Install dependencies:

```
py -m pip install pandas
```

Run the main analysis:

```
py src\analyze_cases.py
```

This prints dataset exploration output to the terminal and (re)generates `error_report.csv`, `metric_confusion_report.csv`, and `error_summary.csv` inside `data/`. Since all 50 cases are fictional, these CSVs are tracked in the repo rather than gitignored, so reviewers can see the actual results without re-running anything.

Run the automated tests:

```
py -m pytest -v
```

Other standalone scripts (Week 1-3 learning exercises, not part of the main pipeline):

- `py learning_exercises\classification_metrics.py`: the toy precision/recall/F1 worked example
- `py src\evaluation_metrics.py`: runs `exact_match()`/`completeness()` demo cases
- `py learning_exercises\sql_queries.py`: SQL filtering practice over the dataset

## Future Improvements

- **Embedding-based semantic similarity scoring.** Right now, a response is only counted as "complete" if it contains the exact required words. That still misses meaning-equivalent answers that don't share wording, like "2 weeks" vs. "14 days" in this dataset, or a longer paraphrase of a diagnosis. Semantic similarity scoring would catch those automatically instead of relying on me to catch every one by hand. Deferred to Clinical-AI-Evaluation 2.0.
- **Automating the evaluation process for much larger datasets.** This whole project was hand-reviewed by me, case by case, which only works because there are 50 cases. A real clinical dataset could have thousands of notes, so the next project needs a pipeline that doesn't depend on me personally reading every single one. Deferred to Clinical-AI-Evaluation 2.0.
- **LLM-as-judge evaluation.** Once the dataset is too large for me to review by hand, something has to stand in for my judgment at scale. Using another AI model to assess correctness is a common approach, but it introduces its own risk (the judge model can be wrong or biased too), so I'd want to validate it against my own SME verdicts on a sample before trusting it.
- **Retrieval evaluation.** This project assumes the AI already has the right chart data in front of it and only checks what it wrote. A more realistic clinical AI system would first have to retrieve the relevant parts of a patient's chart before drafting anything, and that retrieval step can fail on its own (pulling the wrong note, missing a relevant one). That's a separate failure mode worth evaluating on its own.
- **Human reviewer calibration (multiple SMEs, inter-rater agreement).** Every verdict in this project reflects my own clinical judgment alone. A different clinician reviewing the same 50 cases might disagree with me on some of the borderline ones (like what counts as an acceptable near-miss). Bringing in more than one reviewer and measuring how often we agree would show whether my judgment is a reasonable stand-in for "correct," or just one person's opinion.
