# Clinical-AI-Evaluation 2.0 — Backlog

**Status:** not started. This is a parking lot for ideas deferred out of
[Clinical-AI-Evaluation 1.0](../learning_roadmap.md) once that project's 30-day
roadmap (Weeks 1-4) is complete.

## Project 2.0 goal

Where 1.0 is about learning the *concepts* of evaluation (metrics, error
analysis, SME-judged confusion matrix) on a small, fully hand-reviewable
50-case dataset, 2.0 is about **automating the evaluation process so it can
run across much larger datasets** without a human manually judging every
single case.

Rough scope ideas to develop later, once 1.0 is finished:

- Scale the pipeline from 50 fictional cases to hundreds/thousands of cases.
- Reduce reliance on manually re-deriving the SME verdict for every case —
  e.g. sample-based human review + automated extrapolation, or calibrating
  cheaper automated metrics (see Week 5 below) against a smaller human-judged
  subset, then trusting the automated metric on the rest.
- Revisit the TP/FP/FN/TN definitions from 1.0's
  [confusion_matrix_definitions.md](./confusion_matrix_definitions.md) and
  check whether they still hold up at scale, or need to be made more
  systematic/less case-by-case.
- Possibly reintroduce batch/pipeline automation tooling (e.g. scripts that
  re-run the whole evaluation on a refreshed dataset with one command, rather
  than re-editing `analyze_cases.py` by hand each time).

## Deferred from 1.0: Week 5 — Semantic/embedding-based evaluation (optional extension)

This was originally drafted as an optional Week 5 extension to
`learning_roadmap.md`. It's being carried forward to 2.0 instead, since
automated semantic-similarity scoring (rather than manual SME review) is
exactly the kind of technique that matters once you're evaluating a dataset
too large to read case-by-case.

> This week is **not part of the core 30-day plan** — it's an optional next
> step once Weeks 1-4 are finished, for when exact-match and completeness
> scoring start to feel limiting (as seen with near-miss cases like CASE037:
> expected `"2 weeks"`, AI said `"14 days"` — semantically identical, but
> marked incorrect by exact-match).

Weekly objective: measure whether two pieces of text *mean* the same thing,
not just whether the characters match.

### Task 1. Understand what an embedding is (no code yet)

Recommended time: 30 minutes

An embedding is a list of numbers that represents the *meaning* of a piece of
text, produced by a pre-trained language model. Texts with similar meaning
produce similar lists of numbers, even if the words themselves are completely
different (e.g., `"2 weeks"` and `"14 days"`).

You are not training this model yourself — you're using one that's already
been trained, the same way `pd.read_csv()` uses code someone else already
wrote.

### Task 2. Install a model and generate your first embeddings

Recommended time: 45 minutes

Install the library:

```
pip install sentence-transformers scikit-learn
```

Create `semantic_demo.py`:

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
vector = model.encode("2 weeks")
print(vector)
print("Length of the vector:", len(vector))
```

You should see a long list of numbers printed. That list is the model's
numeric representation of the meaning of `"2 weeks"`. Don't worry about
interpreting the individual numbers — what matters is that similar meanings
produce similar lists.

### Task 3. Measure similarity between two pieces of text

Recommended time: 45 minutes

Add cosine similarity, a standard way to measure how close two vectors are
(1.0 = identical meaning, 0.0 = unrelated):

```python
from sklearn.metrics.pairwise import cosine_similarity

expected_vec = model.encode("2 weeks")
actual_vec = model.encode("14 days")
similarity = cosine_similarity([expected_vec], [actual_vec])[0][0]
print("Similarity:", round(similarity, 3))
```

Try this with a few pairs you expect to be similar (`"2 weeks"` / `"14 days"`)
and a few you expect to be unrelated (`"2 weeks"` / `"Hypertension"`). Note
the similarity scores for each, to build intuition for what "high" vs. "low"
similarity looks like before setting a threshold.

### Task 4. Build a semantic_match() function and test it on your near-miss cases

Recommended time: 90 minutes

Add to `evaluation_metrics.py`:

```python
def semantic_match(expected, actual, model, threshold=0.8):
    expected_vec = model.encode(expected)
    actual_vec = model.encode(actual)
    similarity = cosine_similarity(
        [expected_vec], [actual_vec]
    )[0][0]
    return similarity >= threshold, similarity
```

Run this against your near-miss cases (CASE031–CASE050) from
`clinical_cases.csv`, alongside your existing `exact_match()` results. For
each near-miss case, record: exact-match result, completeness result (where
applicable), and semantic-match result side by side.

Expect some disagreement between the metrics — that disagreement is the
point. Also expect semantic_match() to occasionally be *wrong* in the other
direction (marking something similar when it shouldn't be) — picking a good
threshold always involves a tradeoff, the same false-positive/false-negative
tradeoff from Week 3's precision/recall discussion.

### Task 5. Write a comparison reflection

Recommended time: 30 minutes

In `notes.md` or a comment at the top of your semantic evaluation script,
write 3–5 sentences comparing exact-match, completeness, and semantic-match
on your near-miss cases: which near-misses did semantic-match fix that
exact-match couldn't? Did it introduce any new mistakes? What threshold did
you settle on, and why?

### Task 6 (optional, advanced). Evaluate your metrics themselves with TP/FP/FN/TN

Recommended time: 60 minutes

This is a different question from 1.0's confusion matrix. In 1.0, you used
TP/FP/FN/TN to judge **the AI model's** accuracy and completeness, with your
SME judgment as the ground truth. Here, you apply the same TP/FP/FN/TN
framework one level up, to judge **your evaluation metrics themselves**: how
good is `exact_match()` (or `completeness()`, or `semantic_match()`) at
correctly predicting whether your SME judgment would call a response right or
wrong?

To do this, you reuse the SME judgment column you already built in 1.0
(`human_says_correct` / your clinical verdict) as the ground truth, and
compare each metric's own True/False prediction against it:

1. You already have your own judgment of whether each case is actually
   correct, from 1.0's SME clinical verdict work. If you haven't judged every
   case yet, do that first.
2. For each metric (`exact_match`, `completeness` where applicable,
   `semantic_match`), compare its True/False prediction against your SME
   judgment column:
   - **TP** — metric says correct, you agree it's correct
   - **FP** — metric says correct, but you judged it incorrect
   - **FN** — metric says incorrect, but you judged it correct (e.g.,
     CASE037: `"2 weeks"` vs. `"14 days"` — `exact_match()` wrongly rejects a
     response that's actually right)
   - **TN** — metric says incorrect, you agree it's incorrect
3. Calculate precision, recall, and F1 for each metric using the same
   formulas from 1.0's classification-metrics work.

Compare the three metrics' FN counts specifically. You should see
`semantic_match()` have noticeably fewer false negatives than
`exact_match()`, since that's exactly the failure mode it was designed to
fix. This is a legitimate, portfolio-worthy way to demonstrate "I didn't just
build an evaluation metric, I evaluated how good my evaluation metric is" —
a step beyond what most beginner projects attempt, and a natural building
block for 2.0's larger-scale automation goal (calibrate a cheap automated
metric against a human-judged sample, then trust it at scale).

**Completion criteria (when you pick this back up in 2.0)**

☐ Explained what an embedding is, in your own words

☐ Installed `sentence-transformers` and generated an embedding for a sample piece of text

☐ Computed cosine similarity for at least one similar pair and one unrelated pair

☐ Implemented `semantic_match()` and ran it against the near-miss cases

☐ Compared exact-match, completeness, and semantic-match results side by side

☐ Documented the comparison and chosen similarity threshold

☐ (Optional) Compared exact-match, completeness, and semantic-match against your own SME judgment and calculated precision/recall/F1 for each metric
