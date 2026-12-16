"""Offline checks against the frozen review files. Run with python3 tests/test_screening.py."""
from contextlib import redirect_stdout
import csv
import io
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "screening"))
from evaluate import BATCH, PILOT, validate_draw
from summarize import summarize
from next_batch import BATCH as ROUND3, assemble


class ScreeningTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)

    def copy_inputs(self, source, comparison=False):
        names = ["manifest.csv", "search.json", "handoff.csv", "vet_*.csv"]
        if comparison:
            names.append("screen.csv")
        for name in names:
            for path in source.glob(name):
                shutil.copyfile(path, self.folder / path.name)

    def rebuild(self):
        with redirect_stdout(io.StringIO()):
            summarize(self.folder)

    def rows(self, name):
        with (self.folder / name).open(newline="") as file:
            return list(csv.DictReader(file))

    def test_detailed_only(self):
        self.assertEqual(len(validate_draw()), 100)
        self.copy_inputs(BATCH)
        self.rebuild()
        rows = self.rows("queue.csv")
        self.assertEqual(len(rows), 100)
        self.assertNotIn("screen", rows[0])
        self.assertEqual(len(self.rows("shortlist.csv")), 49)
        self.assertEqual((self.folder / "shortlist.csv").read_bytes(),
                         (BATCH / "shortlist.csv").read_bytes())
        single_metrics = self.rows("metrics.csv")
        self.assertEqual(single_metrics[0]["joint"], "20")
        self.assertNotIn("rejected", single_metrics[0])
        shutil.copyfile(BATCH / "screen.csv", self.folder / "screen.csv")
        self.rebuild()
        self.assertEqual((self.folder / "shortlist.csv").read_bytes(),
                         (BATCH / "shortlist.csv").read_bytes())
        double_metrics = self.rows("metrics.csv")
        self.assertEqual(double_metrics[0]["retained"], "98")
        for row in double_metrics:
            self.assertEqual(row["candidates_missed"], "0")
        self.assertEqual([{k: row[k] for k in single_metrics[0]} for row in double_metrics],
                         single_metrics)

    def test_incomplete_detailed_review_fails(self):
        self.copy_inputs(BATCH)
        (self.folder / "vet_nutrition.csv").unlink()
        with self.assertRaisesRegex(ValueError, "coverage"):
            self.rebuild()

    def copy_round3(self):
        for name in ("search.json", "draw.csv", "manifest.csv", "notices.csv", "versions.csv",
                     "vet_*.csv", "handoff_*.csv", "supplements_*.csv"):
            for path in ROUND3.glob(name):
                shutil.copyfile(path, self.folder / path.name)

    def test_round3_offline_replay(self):
        self.copy_round3()
        with redirect_stdout(io.StringIO()):
            assemble(self.folder)
        for file in ("queue.csv", "shortlist.csv", "metrics.csv", "supplements.csv", "handoff.csv"):
            self.assertEqual((self.folder / file).read_bytes(), (ROUND3 / file).read_bytes())
        current = self.rows("manifest.csv")
        self.assertEqual(len(current), 100)
        for column in ("pmcid", "doi", "title"):
            keys = {r[column].casefold() for r in current}
            self.assertEqual(len(keys), 100)
            for source in (PILOT / "manifest.csv", BATCH / "draw.csv"):
                with source.open(newline="") as fp:
                    self.assertTrue(keys.isdisjoint(r[column].casefold() for r in csv.DictReader(fp)))
        self.assertEqual(len(self.rows("shortlist.csv")), 53)
        self.assertEqual(self.rows("metrics.csv")[0]["joint"], "13")
        self.assertNotIn("screen", self.rows("queue.csv")[0])

    def test_round3_swapped_topic_review(self):
        self.copy_round3()
        shutil.copyfile(self.folder / "vet_social_science.csv", self.folder / "vet_nutrition.csv")
        with self.assertRaisesRegex(ValueError, "coverage"):
            assemble(self.folder)

    def test_round3_reordered_draw(self):
        self.copy_round3()
        records = self.rows("draw.csv")
        records[0], records[1] = records[1], records[0]
        with (self.folder / "draw.csv").open("w", newline="") as fp:
            writer = csv.DictWriter(fp, fieldnames=list(records[0]))
            writer.writeheader()
            writer.writerows(records)
        with self.assertRaisesRegex(ValueError, "Draw"):
            assemble(self.folder)

    def test_pilot_queue(self):
        self.copy_inputs(PILOT, comparison=True)
        self.rebuild()
        self.assertEqual((self.folder / "queue.csv").read_bytes(), (PILOT / "queue.csv").read_bytes())
        self.assertEqual(len(self.rows("shortlist.csv")), 5)


if __name__ == "__main__":
    unittest.main()
