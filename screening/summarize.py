"""Validate detailed reviews and handoffs. Historical fast labels are optional."""
from collections import Counter
import csv
import json
from pathlib import Path
import sys

CHECKS = ("joint", "direct", "recover")
ACTIONS = CHECKS + ("clarify", "exclude")
ROUTES = {"full", "conditional", "partial", "unresolved", "exclude"}
FAST = {"forward", "unsure", "exclude"}


def read(paths, field, allowed=None):
    records = {}
    for path in paths:
        with path.open(encoding="utf-8-sig", newline="") as fp:
            for r in csv.DictReader(fp):
                if None in r or (allowed is not None and not all((v or "").strip() for v in r.values())):
                    raise ValueError(f"Malformed row in {path}: {r}")
                pid = r["pmcid"]
                if not pid or pid in records or (allowed is not None and r[field] not in allowed):
                    raise ValueError(f"Duplicate, missing or invalid decision in {path}: {r}")
                records[pid] = r
    return records


def write(path, fields, rows):
    with path.open("w", newline="", encoding="utf-8") as fp:
        writer = csv.DictWriter(fp, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def counts(rows, manifest, group, label, compare):
    actions = Counter(r["action"] for r in rows)
    ready = [r for r in rows if r["action"] in CHECKS]
    details = sum(int(manifest[r["pmcid"]]["vet_chars"]) for r in rows)
    out = dict(group=group, label=label, papers=len(rows), candidates=len(ready),
               **{k: actions[k] for k in ACTIONS}, detailed_chars=details)
    if compare:
        fast = Counter(r["screen"] for r in rows)
        rejected = [r for r in rows if r["screen"] == "exclude"]
        out.update(forward=fast["forward"], unsure=fast["unsure"], rejected=len(rejected),
                   retained=len(rows) - len(rejected),
                   candidates_missed=sum(r["screen"] == "exclude" for r in ready),
                   joint_missed=sum(r["action"] == "joint" for r in rejected),
                   clarify_missed=sum(r["action"] == "clarify" for r in rejected),
                   candidates_unsure=sum(r["screen"] == "unsure" for r in ready),
                   screen_chars=sum(int(manifest[r["pmcid"]]["screen_chars"]) for r in rows),
                   avoidable_chars=sum(int(manifest[r["pmcid"]]["vet_chars"]) for r in rejected))
    return out


def summarize(folder):
    snapshot = json.loads((folder / "search.json").read_text())
    unique = {pid for q in snapshot["queries"] for pid in q["ids"]}
    selected = [r["pmcid"] for r in snapshot["selected"]]
    m = read([folder / "manifest.csv"], "status")
    if list(m) != selected or not set(selected) <= unique:
        raise ValueError("Manifest differs from search selection")
    ids = [k for k, v in m.items() if v["status"] == "retrieved"]
    v = read(sorted(folder.glob("vet_*.csv")), "route", ROUTES)
    h = read([folder / "handoff.csv"], "action", set(ACTIONS))
    compare = (folder / "screen.csv").exists()
    s = read([folder / "screen.csv"], "decision", FAST) if compare else {}
    for records in ([v, h, s] if compare else [v, h]):
        if set(records) != set(ids):
            raise ValueError(f"Review coverage differs: {set(records) ^ set(ids)}")

    rows = []
    for pid in ids:
        r = dict(pmcid=pid, topic_query=m[pid]["topic"], arm=m[pid]["arm"],
                 article=f"https://pmc.ncbi.nlm.nih.gov/articles/{pid}/")
        if compare:
            r["screen"] = s[pid]["decision"]
        r.update(vet=v[pid]["route"], **h[pid])
        rows.append(r)
    fields = ["pmcid", "topic_query", "arm", "article"] + (["screen"] if compare else [])
    write(folder / "queue.csv", fields + ["vet", "action", "assignment", "adjusted_barrier"], rows)

    # Numerical reviewers receive the assignment and source evidence without triage labels.
    evidence = ["model", "table_evidence", "regression_evidence", "sample_missingness"]
    usable = [{**r, **m[r["pmcid"]], **v[r["pmcid"]]}
              for action in CHECKS for r in rows if r["action"] == action]
    write(folder / "shortlist.csv", ["pmcid", "topic_query", "arm", "action", "title", "doi",
          "article", "assignment", "adjusted_barrier", *evidence], usable)

    metrics = [counts(rows, m, "all", "all", compare)]
    for field in ("topic_query", "arm"):
        for label in dict.fromkeys(r[field] for r in rows):
            group = [r for r in rows if r[field] == label]
            metrics.append(counts(group, m, field, label, compare))
    write(folder / "metrics.csv", list(metrics[0]), metrics)
    print(f"{len(unique)} unique search hits, {len(m)} selected, {len(ids)} reviewed")
    print("Detailed review", dict(Counter(r["route"] for r in v.values())))
    print("Handoff", dict(Counter(r["action"] for r in rows)))
    print(f"{len(usable)} possible check assignments")
    if compare:
        print("Fast review", dict(Counter(r["decision"] for r in s.values())))
        print("Candidates missed by fast review", [r["pmcid"] for r in usable if r["screen"] == "exclude"])
        print("Fast exclusions requiring clarification",
              [r["pmcid"] for r in rows if r["screen"] == "exclude" and r["action"] == "clarify"])
        overall = metrics[0]
        screen, full, saved = (overall[k] for k in ("screen_chars", "detailed_chars", "avoidable_chars"))
        print(f"Input characters: fast {screen}, all detailed {full}, potentially avoided detailed {saved}")
        if screen and full:
            print(f"Maximum detailed text avoided {saved/full:.1%}. Break-even relative input cost per character {saved/screen:.3f}")


if __name__ == "__main__":
    summarize(Path(sys.argv[1]))
