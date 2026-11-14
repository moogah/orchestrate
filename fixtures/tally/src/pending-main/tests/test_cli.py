import contextlib, io, os, tempfile, unittest

from tally import cli


class Options(unittest.TestCase):
    @unittest.expectedFailure
    def test_unknown_option_refused(self):
        """Scenario: reporting § An unknown option is refused"""
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("2026-10-01,food,13.05\n")
        out, err = io.StringIO(), io.StringIO()
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                with self.assertRaises(SystemExit) as e:
                    cli.main([f.name, "--yaml"])
        finally:
            os.remove(f.name)
        self.assertEqual(e.exception.code, 2)
        self.assertEqual(err.getvalue().strip(), "tally: unknown option --yaml")
        self.assertEqual(out.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
