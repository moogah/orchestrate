import contextlib, io, os, unittest

from tally import cli
from tests import support


class Options(unittest.TestCase):
    @unittest.expectedFailure
    def test_unknown_option_refused(self):
        """Scenario: reporting § An unknown option is refused"""
        path = support.ledger_file("2026-10-01,food,13.05\n")
        out, err = io.StringIO(), io.StringIO()
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                with self.assertRaises(SystemExit) as e:
                    cli.main([path, "--yaml"])
        finally:
            os.remove(path)
        self.assertEqual(e.exception.code, 2)
        self.assertEqual(err.getvalue().strip(), "tally: unknown option --yaml")
        self.assertEqual(out.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
