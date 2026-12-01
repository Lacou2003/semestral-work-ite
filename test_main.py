"""Run all the tests of the project with a single command.

Usage:
    python test_main.py
"""

import sys
import unittest


if __name__ == "__main__":
    # find every test_*.py file in the tests folder
    suite = unittest.defaultTestLoader.discover("tests", top_level_dir=".")
    # run them and show the name of each test
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    # exit code 0 if all tests passed, 1 otherwise
    sys.exit(0 if result.wasSuccessful() else 1)

