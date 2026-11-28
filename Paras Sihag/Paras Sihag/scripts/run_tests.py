"""
Runner script for pytest / test execution.
Developer: Paras Sihag | ABES Engineering College
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tests.test_pipeline import run_all_tests

if __name__ == "__main__":
    success = run_all_tests()
    if not success:
        sys.exit(1)
    else:
        sys.exit(0)
