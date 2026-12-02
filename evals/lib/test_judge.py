"""pytest for lib/judge.py's reading of a judge's reply. Run: python3 -m pytest lib/test_judge.py (from evals/)."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from lib import judge  # noqa: E402


def test_a_raw_tab_in_a_quote_is_read():
    text = 'Here it is:\n{"items": [{"id": "X-E1", "verdict": "pass", "quote": "a\tb", "reason": "ok"}]}'
    assert judge.parse_json(text)["items"][0]["quote"] == "a\tb"


def test_no_object_is_empty():
    assert judge.parse_json("no json here") == {}
