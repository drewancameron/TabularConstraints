"""Freeze a topic-stratified PMC search. Python 3.10+, standard library."""
import argparse
import hashlib
import json
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

TOPICS = {
    "epidemiology": ["prevalence", "infection", "incidence"],
    "nutrition": ["nutrition", "diet", "dietary", "food", "malnutrition"],
    "social_science": ["social support", "social capital", "social isolation", "financial", "employment", "school dropout", "bullying", "social media"],
    "psychology": ["anxiety", "stress", "depression", "self-esteem", "burnout"],
}
BASE = 'open access[filter] AND 2024[dp] AND "logistic regression"[Title/Abstract]'
HINTS = '("AOR"[Title/Abstract] OR "bivariable"[Title/Abstract] OR "crude odds ratio"[Title/Abstract])'
SEED = "tabular-constraints-01"
SEARCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"


def get(url):
    for wait in (1, 2, 4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "TabularConstraints/0.1"})
            with urllib.request.urlopen(req, timeout=25) as r:
                return r.read()
        except OSError:
            if wait == 4:
                raise
            time.sleep(wait)


def freeze(folder, *, seed=SEED, enriched=2, broad=1, year=2024):
    folder.mkdir(parents=True, exist_ok=True)
    dest = folder / "search.json"
    if dest.exists():
        raise SystemExit("Existing snapshot. Choose a new directory for a fresh search.")
    seen = set()
    queries, selected = [], []
    for topic, terms in TOPICS.items():
        scope = BASE.replace("2024[dp]", f"{year}[dp]") + " AND (" + " OR ".join(f'"{t}"[Title]' for t in terms) + ")"
        for arm, operator, size in [("enriched", "AND", enriched), ("broad", "NOT", broad)]:
            query = f"{scope} {operator} {HINTS}"
            params = dict(db="pmc", term=query, retmode="json", retmax=9999, tool="TabularConstraints")
            url = SEARCH + "?" + urllib.parse.urlencode(params)
            time.sleep(.4)
            result = json.loads(get(url))["esearchresult"]
            if result.get("errorlist") or result.get("warninglist") or len(result["idlist"]) != int(result["count"]):
                raise ValueError((query, result.get("errorlist"), result.get("warninglist"), result["count"]))
            ids = sorted(set("PMC" + i for i in result["idlist"]))
            def rank(pmcid):
                return hashlib.sha256(f"{seed}|{topic}|{arm}|{pmcid}".encode()).hexdigest()
            picks = sorted(set(ids) - seen, key=rank)[:size]
            queries.append(dict(topic=topic, arm=arm, query=query, translated=result["querytranslation"], ids=ids))
            for pmcid in picks:
                selected.append(dict(topic=topic, arm=arm, pmcid=pmcid))
            seen.update(picks)
            print(topic, arm, len(ids), picks, flush=True)
    dest.write_text(json.dumps(dict(retrieved=datetime.now(timezone.utc).isoformat(), seed=seed,
                                    queries=queries, selected=selected), indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--seed", default=SEED)
    parser.add_argument("--year", type=int, default=2024)
    parser.add_argument("--enriched", type=int, default=2)
    parser.add_argument("--broad", type=int, default=1)
    args = parser.parse_args()
    if min(args.enriched, args.broad) < 0:
        parser.error("Use nonnegative sample sizes per topic")
    freeze(**vars(args))
