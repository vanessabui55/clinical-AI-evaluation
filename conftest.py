# pytest automatically loads conftest.py files before running tests. This one exists for a
# single reason: tests/test_evaluation.py needs to `import` from evaluation_metrics.py, which
# now lives in src/ (not the project root), so Python wouldn't find it without this.
#
# Adding src/ to sys.path here means "also look inside the src/ folder for importable modules,"
# so `from evaluation_metrics import ...` keeps working no matter where pytest is run from.
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
