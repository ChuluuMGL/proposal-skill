"""Local tests for packaging and decoding only. No quality scoring."""
import json
import tempfile
import unittest
from pathlib import Path

from scripts.blind_pitch_review import pack, reveal


class PackTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.work = self.root / "private"
        self.key = self.work / "private_key.json"
        self.ids = list("ABCD")
        self.briefs = self.write("briefs", [dict(id=i, ask="题"+i) for i in self.ids])
        self.old = self.write("old", [dict(id=i, text="old"+i) for i in self.ids])
        self.new = self.write("new", [dict(id=i, text="new"+i, author="X")
                                      for i in reversed(self.ids)])

    def write(self, name, data):
        path = self.root / name
        path.write_text(json.dumps(data), encoding="utf-8")
        return path

    def prepare(self):
        pack(self.briefs, self.old, self.new, self.work)
        return [json.loads((self.work / f"{name}.json").read_text(encoding="utf-8"))
                for name in ("a", "b")]

    def test_balance_reverse_order_and_no_metadata(self):
        a, b = self.prepare()
        self.assertEqual(sum(r["left"].startswith("new") for r in a), 2)
        for i, row, other in zip(self.ids, a, b):
            self.assertEqual(set(row), {"id", "ask", "left", "right"})
            self.assertEqual(row["ask"], "题"+i)
            self.assertEqual({row["left"], row["right"]}, {"old"+i, "new"+i})
            self.assertEqual(dict(row, left=row["right"], right=row["left"]), other)
        with self.assertRaises(FileExistsError):
            self.prepare()

    def test_decisions_preserve_disagreement_and_abstentions(self):
        a, b = self.prepare()
        ballots = []
        for name, rows, target in [("one", a, "new"), ("two", b, "old")]:
            data = []
            for row in rows:
                pick = "left" if row["left"].startswith(target) else "right"
                if row["id"] in "CD":
                    pick = "tie" if row["id"] == "C" else "neither"
                data.append(dict(id=row["id"], pick=pick, reason=name))
            ballots.append(self.write(name, data))
        result = reveal(self.key, *ballots)
        self.assertEqual([(r["a"]["pick"], r["b"]["pick"]) for r in result],
                         [("candidate", "baseline")] * 2 +
                         [("tie", "tie"), ("neither", "neither")])
        self.assertEqual(result[0]["b"]["reason"], "two")
        with self.assertRaises(ValueError):
            reveal(self.key, ballots[0], ballots[0])

    def test_reject_incomplete_duplicate_or_empty(self):
        for ids, text in [("ABC", "x"), ("ABCC", "x"), ("ABCD", " ")]:
            self.write("new", [dict(id=i, text=text) for i in ids])
            with self.assertRaises(ValueError):
                self.prepare()
            self.assertFalse(self.work.exists())

    def test_invalid_vote_or_no_reason(self):
        self.prepare()
        valid = [dict(id=i, pick="left", reason="why") for i in self.ids]
        a = self.write("one", valid)
        for change in [dict(pick="other"), dict(reason=""), dict(id="unknown")]:
            b = self.write("two", [dict(valid[0], **change)] + valid[1:])
            with self.assertRaises(ValueError):
                reveal(self.key, a, b)
