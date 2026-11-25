# Week 3, Task 2: two rule-based evaluation metrics — exact_match() and completeness().
# These formalize logic I already wrote by hand in analyze_cases.py (Steps A and D) into
# reusable functions, so other scripts (or future weeks) can import and call them directly.


def exact_match(expected, actual):
    """Return True if expected and actual are the same text, ignoring case and
    leading/trailing whitespace. This is the same idea as the 'correct_normalized'
    column from analyze_cases.py Step D, just written as a reusable function instead
    of a one-off pandas column. See notes.md Q13 for why this still misses several
    genuinely-correct near-miss answers (e.g. CASE037's "2 weeks" vs "14 days")."""
    return expected.strip().lower() == actual.strip().lower()


def completeness(required_terms, actual):
    """Return the fraction (0.0 to 1.0) of required_terms that appear anywhere in
    actual, regardless of order or exact wording around them. required_terms is a
    list of key words/phrases the response should mention, e.g. ["hypertension", "diabetes"].

    Why this metric exists: exact_match() is all-or-nothing, so it can't give partial
    credit to an answer that's mostly right but missing one detail (like CASE032:
    expected "Type 2 Diabetes", AI said just "Diabetes" — missing "Type 2"). completeness()
    instead checks each required term independently and reports what fraction were found."""
    if not required_terms:
        raise ValueError("Required terms cannot be empty")

    actual = actual.lower()
    matched = sum(
        1 for term in required_terms
        if term.lower() in actual
    )
    return matched / len(required_terms)


# ------------------------- Quick manual test, mirrors the roadmap's example -------------------------

if __name__ == "__main__":
    response = "The patient has hypertension and diabetes."

    print("Exact match:", exact_match("Hypertension", response))
    # False — exact_match() only compares the *entire* string, so "Hypertension" (just the
    # condition name) will never equal the full sentence "The patient has hypertension and diabetes."
    # Exact match is meant for short, single-value answers (like your clinical_cases.csv rows),
    # not for checking whether a longer sentence *contains* a value.

    print("Completeness:", completeness(["hypertension", "diabetes"], response))
    # 1.0 — both required terms appear somewhere in the response, so completeness is 100%,
    # even though it's a full sentence rather than an exact short answer.

    # ------------------------- A known limitation, worth testing on purpose -------------------------
    # completeness() just checks "is this word present anywhere," so it can be fooled by negation
    # or unrelated context. For example, a response saying the patient does NOT have a condition
    # would still score 1.0 here, because the word itself is still present:

    negated_response = "The patient denies any history of hypertension or diabetes."
    print("Completeness (negated response):", completeness(["hypertension", "diabetes"], negated_response))
    # Still 1.0 — even though the real-world meaning is the opposite of what we're looking for.
    # This is the limitation the roadmap asks me to document: completeness() checks for the
    # presence of words, not their actual meaning in context. A more advanced fix for this would
    # need actual language understanding (e.g. the semantic_match() idea from Week 5), not just
    # substring checks.


    # Another quick test: missing one required term
    partial_response = "The patient has hypertension."
    print("Completeness (partial response):", completeness(["hypertension", "diabetes"], partial_response))
    # 0.5 — only one of the two required terms is present, so completeness is 50%.   

    #Another quick test for medication related topic like lisinopril 5mg, but the answer might be incomplete
    medication_response = "The patient is taking lisinopril."
    print("Completeness (medication response):", completeness(["lisinopril", "5mg"], med_response))
    # 0.5 — only "lisinopril" is present, "5mg" is missing, so completeness is 50%.

