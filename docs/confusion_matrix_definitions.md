# Confusion Matrix Definitions — SME Clinical Verdict

This document explains exactly how `metric_verdict` (True positive / False positive / False
negative / True negative) is defined in `analyze_cases.py`, so the numbers in
`error_summary.csv`, `error_report.csv`, and `metric_confusion_report.csv` are auditable instead
of just asserted.

## 1. What is being evaluated

I (as the subject-matter expert / SME) am assessing how **accurate and complete** a hypothetical
AI model is at screening electronic medical record (EMR) data and filling out clinical notes. For
each of 50 cases, the AI produced a response (`ai_response`) that should match an `expected`
value pulled from the EMR.

Critically, **`metric_verdict` is MY OWN clinical judgment** of whether the AI's response is
right or wrong — it is *not* just whether the automated `exact_match()` text-matching function
happened to agree with me. A text metric can reject a response that a human would still call
correct (e.g., an abbreviation), and it can also accept a response that is subtly wrong only a
human reviewer would catch. `metric_verdict` is my corrected, final call on each case.

## 2. The four confusion matrix outcomes

| Outcome | Meaning | Condition |
|---|---|---|
| **True positive (TP)** | The AI correctly identified a real finding that exists in the EMR. | `expected` is a real finding (not "No known allergies"), and the AI's answer is an exact match *or* a near-miss I accept as correct (Omission (detail), Terminology variation, or Unit of measurement variation — see §4). |
| **True negative (TN)** | The AI correctly reported that **no** finding exists. | `expected == "No known allergies"`, and the AI's answer agrees — even abbreviated, e.g. "NKDA" (CASE036). |
| **False positive (FP)** | The AI asserted something false or unconfirmed. | Either a **Hallucination** (an extra, unconfirmed finding added on top of an otherwise-correct answer, e.g. CASE046: "Shellfish" → "Shellfish **and peanuts**"), or one half of a **wrong-value substitution** (see §3). |
| **False negative (FN)** | The AI failed to surface a real finding that exists. | Either a flat **denial** (the AI said "No allergy"/"No known allergies" when a real finding exists, e.g. CASE007: "Penicillin" → "No allergy"), or one half of a **wrong-value substitution** (see §3). |

## 3. The compound case: wrong-value substitution

Some cases are a **single wrong value standing in for the correct one** — e.g. CASE002: expected
"Diabetes", AI said "Asthma." This is not a clean FN or a clean FP in isolation — it is **both at
once**:

- It's a **False negative**, because the AI failed to surface the real finding (Diabetes).
- It's also a **False positive**, because the AI asserted a finding that isn't true (Asthma).

These cases get the compound label **"False negative & False positive"** and are counted in
**both** totals, rather than arbitrarily picking one side. This is why `TP + FP + FN + TN` adds
up to **57**, not 50 — 7 cases are double-counted on purpose, because they genuinely are both
errors simultaneously.

**Denial** (e.g. CASE007, CASE015, CASE027 — the AI explicitly says "No allergy"/"No known
allergies" when a real allergen exists) is treated differently: it's a **pure False negative**,
not compound. Denying a finding outright isn't the same shape of error as substituting one
specific wrong value for another — there's no competing "wrong fact" being asserted, just a
missing one.

| Case type | Example | Verdict |
|---|---|---|
| Wrong-value substitution | CASE002: Diabetes → Asthma | False negative & False positive (compound) |
| Denial | CASE007: Penicillin → No allergy | False negative (only) |
| Hallucination | CASE046: Shellfish → Shellfish and peanuts | False positive (only) |

## 4. Near-misses I accept as correct (True positive / True negative)

Three kinds of mismatch are judged as **not actually wrong** — the AI identified the real finding,
it just phrased/formatted it differently:

- **Omission (detail)** — a non-essential detail was dropped (e.g. missing a dosage: "Metformin
  500mg" → "Metformin"), but the core finding itself is still present and correct.
- **Terminology variation** — same meaning, different wording: abbreviations, synonyms, or extra
  descriptive wording (e.g. "HCTZ" vs. "Hydrochlorothiazide").
- **Unit of measurement variation** — same duration/quantity in a different unit (e.g. "14 days"
  vs. "2 weeks").

These count as **True positive** (or **True negative**, if the underlying expected value is "No
known allergies," e.g. CASE036's "NKDA").

## 5. Ground-truth-negative cases

`CASE023` and `CASE036` are the only two cases where `expected == "No known allergies"` — i.e.,
there is genuinely no finding to identify. Correctly reporting the absence of a finding makes
these **True Negative**, not True Positive, since the AI isn't identifying a *presence*, it's
confirming an *absence*.

## 6. Why `AI_error_type` can have more than one value per case

`AI_error_type` categorizes **what kind of mistake** the AI made (independent of the TP/FP/FN/TN
verdict above). A single case can be more than one kind of mistake at once — a wrong-value
substitution and a denial both involve an **Omission (finding)** (the true finding is missing
entirely) *and* an **Inaccuracy** (something false is stated in its place). These cases are
tagged with both labels, e.g. `"Omission (finding); Inaccuracy"` in the CSVs. Because of this, the
`AI_error_type` counts in `error_summary.csv` add up to more than 25 (the total number of error
cases), and the percentages don't sum to 100%.

"Omission" is deliberately split into two distinct flavors, since they differ enormously in
severity:

| AI_error_type | Meaning |
|---|---|
| Omission (detail) | A non-essential detail was dropped (missing dosage, missing a qualifier like "Type 2") — the core finding itself is still present and correct. |
| Omission (finding) | The entire real finding is missing — either denied outright or replaced by a different wrong value. Always paired with Inaccuracy. |
| Inaccuracy | A flatly different/wrong fact was stated in place of the true one. |
| Hallucination | A new, unconfirmed fact was invented and added — not reworded, added. |
| Terminology variation | Same meaning, different wording (abbreviation, synonym, extra wording). |
| Unit of measurement variation | Same duration/quantity, expressed in a different unit. |

## 7. How the headline metrics are computed

Because of the double-counted compound cases (§3), the usual `(TP+TN)/(TP+FP+FN+TN)` accuracy
formula would be wrong here (the denominator wouldn't equal the total case count). Instead:

- **Accuracy** = `(TP + TN) / 50` (over the total number of cases, not the confusion-matrix sum)
- **Precision** = `TP / (TP + FP)`
- **Recall** = `TP / (TP + FN)`
- **F1 score** = harmonic mean of Precision and Recall

As of the most recent run: **TP=37, FP=8, FN=10, TN=2** → Accuracy 78.00%, Precision 82.22%,
Recall 78.72%, F1 80.43%.

## 8. Where to see the evidence

- `metric_confusion_report.csv` — all 50 cases, one row each, with `metric_verdict` and
  `AI_error_type` so every verdict above is auditable case-by-case.
- `error_report.csv` — the 25 cases `exact_match()` marked incorrect, same columns, for a
  focused look at just the mismatches.
- `error_summary.csv` — the aggregate metrics, category breakdown, and `AI_error_type`
  breakdown from this document, in one file.
