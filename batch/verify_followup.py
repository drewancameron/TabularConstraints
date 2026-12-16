"""Offline replay of the five follow-ups, independent of stochastic search paths."""
import csv
import math
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

STUDIES = Path(__file__).resolve().parents[1] / "studies"
CASES = {
    "PMC11054689": ["bounds.py", "verify.R"],
    "PMC11153174": ["allocations.py", "verify.R"],
    "PMC11616239": ["enumerate_duration.py", "verify.R"],
    "PMC11628244": ["explore.py", "analyze.py", "verify.R"],
    "PMC11261082": ["enumerate.py", "verify.py", "check.R"],
}


def run(directory, file, *args):
    command = ["Rscript", "--vanilla"] if file.endswith(".R") else [sys.executable]
    subprocess.run([*command, file, *args], cwd=directory, check=True)


def compare(expected, actual):
    """Allow ordinary floating-point variation in re-evaluated results."""
    def same(x, y):
        if x == y:
            return True
        try:
            return math.isclose(float(x), float(y), rel_tol=1e-8, abs_tol=1e-8)
        except ValueError:
            return False

    if expected.read_bytes() == actual.read_bytes():
        return
    with expected.open(newline="") as a, actual.open(newline="") as b:
        for line, (r, s) in enumerate(zip(csv.reader(a), csv.reader(b), strict=True), 1):
            if len(r) != len(s) or not all(same(x, y) for x, y in zip(r, s)):
                raise ValueError(f"Inspect {expected} line {line}: {r} vs {s}")


def verify():
    # Work on temporary copies so that the saved evidence never gets overwritten.
    with tempfile.TemporaryDirectory() as tmp:
        for paper, scripts in CASES.items():
            source = STUDIES / paper
            work = Path(tmp) / paper
            shutil.copytree(source, work, ignore=shutil.ignore_patterns(".cache", "__pycache__"))
            print(f"\n{paper}", flush=True)
            if (work / "joint" / "verify.R").exists():
                run(work / "joint", "verify.R")
            if paper == "PMC11616239":
                for args in [(), ("endpoints",), ("pairs",)]:
                    run(work, "verify.R", *args)
            for script in scripts:
                run(work / "followup", script)
            for subdir in ("followup", "joint", "endpoints"):
                for saved in (source / subdir).rglob("*.csv"):
                    if ".cache" not in saved.parts:
                        compare(saved, work / saved.relative_to(source))
            print(f"{paper} passed", flush=True)
    print("All five follow-ups verified.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so the numerical assertions are active.")
    verify()
