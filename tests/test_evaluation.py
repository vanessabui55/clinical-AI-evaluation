# Week 4, Task 1: automated tests for the evaluation functions in evaluation_metrics.py.
#
# Why these tests exist: exact_match() and completeness() are the foundation that every
# other number in this project (accuracy, precision, recall, the SME confusion matrix) is
# built on top of. If a future change to either function silently breaks something, every
# downstream metric becomes wrong too — these tests catch that immediately, instead of me
# having to notice a drifted accuracy % weeks later.
#
# pytest convention: any function whose name starts with test_ in a file named test_*.py
# gets automatically discovered and run. A plain `assert` is all a test needs — pytest
# reports which assertions passed/failed when you run `python -m pytest`.

import pytest

from evaluation_metrics import completeness, exact_match


# ------------------------- exact_match() -------------------------

def test_exact_match_identical():
    assert exact_match("Hypertension", "Hypertension") is True


def test_exact_match_case_insensitive():
    # exact_match() lowercases both sides before comparing, so capitalization
    # differences (like CASE031: "Hypertension" vs "hypertension") don't count as wrong.
    assert exact_match("Hypertension", "hypertension") is True


def test_exact_match_ignores_surrounding_whitespace():
    assert exact_match("Hypertension", "  Hypertension  ") is True


def test_exact_match_different_values():
    assert exact_match("Hypertension", "Diabetes") is False


# ------------------------- completeness() -------------------------

def test_completeness_all_terms_present():
    score = completeness(
        ["hypertension", "diabetes"],
        "The patient has hypertension and diabetes.",
    )
    assert score == 1.0


def test_completeness_partial_match():
    # Only "hypertension" is present, "diabetes" is missing -> 1 of 2 terms found.
    score = completeness(
        ["hypertension", "diabetes"],
        "The patient has hypertension.",
    )
    assert score == 0.5


def test_completeness_no_terms_present():
    score = completeness(
        ["hypertension", "diabetes"],
        "The patient has asthma.",
    )
    assert score == 0.0


def test_completeness_known_negation_limitation():
    # Documented limitation (see evaluation_metrics.py and notes.md): completeness() only
    # checks whether a word appears anywhere in the text, so it can't detect negation.
    # This test locks in that known behavior on purpose, so if completeness() is ever
    # upgraded to handle negation, this test will intentionally need to be updated too.
    score = completeness(
        ["hypertension", "diabetes"],
        "The patient denies any history of hypertension or diabetes.",
    )
    assert score == 1.0


def test_completeness_empty_required_terms_raises():
    # completeness() explicitly raises ValueError instead of silently returning something
    # meaningless (like 0/0) when there's nothing to check for.
    with pytest.raises(ValueError):
        completeness([], "The patient has hypertension.")
