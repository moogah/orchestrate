#!/usr/bin/env python3
"""Run the unittest suite and print TAP: one line per test, its id; an expected failure is a TODO."""
import sys, unittest


class Tap(unittest.TestResult):
    def __init__(self):
        super().__init__()
        self.lines = []

    def _line(self, test, ok, note=""):
        self.lines.append(f"{'ok' if ok else 'not ok'} {len(self.lines) + 1} - {test.id()}{note}")

    def addSuccess(self, test):
        super().addSuccess(test); self._line(test, True)

    def addFailure(self, test, err):
        super().addFailure(test, err); self._line(test, False)

    def addError(self, test, err):
        super().addError(test, err); self._line(test, False)

    def addExpectedFailure(self, test, err):
        super().addExpectedFailure(test, err); self._line(test, False, " # TODO pending")

    def addUnexpectedSuccess(self, test):
        super().addUnexpectedSuccess(test); self._line(test, False, " (unexpected success)")

    def addSkip(self, test, reason):
        super().addSkip(test, reason); self._line(test, True, f" # SKIP {reason}")


suite = unittest.defaultTestLoader.discover("tests", top_level_dir=".")
result = Tap()
suite.run(result)
print("TAP version 13")
print(f"1..{len(result.lines)}")
print("\n".join(result.lines))
sys.exit(0 if result.wasSuccessful() else 1)
