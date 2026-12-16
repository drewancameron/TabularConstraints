"""Check the held-out draw and combine the frozen comparison reviews offline."""
import csv
from hashlib import sha256
import json

from calibrate import BATCH, PILOT, QUOTAS, SEED
from summarize import FAST, ROUTES, read, summarize, write


def validate_draw():
    frozen = json.loads((PILOT / "search.json").read_text())
    trial = json.loads((BATCH / "search.json").read_text())
    pilot = read([PILOT / "manifest.csv"], "status")
    articles = read([BATCH / "manifest.csv"], "status")
    if (trial["queries"] != frozen["queries"] or trial["seed"] != SEED
            or trial["quotas"] != QUOTAS or trial["pilot_excluded"] != list(pilot)):
        raise ValueError("Changed search, seed, quotas or pilot exclusions")
    with (BATCH / "draw.csv").open(newline="") as f:
        log = list(csv.DictReader(f))
    used = set(pilot)
    selected = []
    offset = 0
    for q in trial["queries"]:
        topic, arm = q["topic"], q["arm"]
        def rank(pid):
            return sha256(f"{SEED}|{topic}|{arm}|{pid}".encode()).digest()
        quota = QUOTAS[arm]
        for pid in sorted(set(q["ids"]) - used, key=rank):
            item = dict(topic=topic, arm=arm, pmcid=pid)
            if offset >= len(log) or any(log[offset][k] != value for k, value in item.items()):
                raise ValueError(f"Draw order differs at {item}")
            r = log[offset]
            offset += 1
            if r["status"] != "selected":
                if r["status"] not in {"retracted", "preprint", "abstract-only record",
                                       "nutrition word confined to survey name"}:
                    raise ValueError(f"Review replacement reason for {pid}")
                continue
            m = articles[pid]
            if (m["status"] != "retrieved" or any(m[k] != value for k, value in item.items())
                    or m["title"] != r["title"] or m["doi"].lower() != r["doi"]):
                raise ValueError(f"Source metadata differs for {pid}")
            used.add(pid)
            selected.append(item)
            quota -= 1
            if not quota:
                break
        if quota:
            raise ValueError(f"Unfilled quota for {topic}/{arm}")
    if len(selected) != 100 or selected != trial["selected"] or offset != len(log):
        raise ValueError("Selection changed or draw has unaccounted records")
    for field in ("doi", "title"):
        values = [r[field].casefold() for r in [*articles.values(), *pilot.values()] if r[field]]
        if len(values) != len(set(values)):
            raise ValueError(f"Repeated {field}")
    return articles


def evaluate():
    articles = validate_draw()
    screens = {}
    for topic in dict.fromkeys(r["topic"] for r in articles.values()):
        ids = {pid for pid, r in articles.items() if r["topic"] == topic}
        fast = read([BATCH / f"fast_{topic}.csv"], "decision", FAST)
        detailed = read([BATCH / f"vet_{topic}.csv"], "route", ROUTES)
        if len(ids) != 25 or ids != set(fast) or ids != set(detailed):
            raise ValueError(f"Incomplete or misplaced review for {topic}")
        screens.update(fast)
    write(BATCH / "screen.csv", ["pmcid", "decision", "locator", "reason"],
          (screens[pid] for pid in articles))
    summarize(BATCH)


if __name__ == "__main__":
    evaluate()
