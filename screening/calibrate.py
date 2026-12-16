"""Draw a held-out 100-paper calibration set from the pilot's frozen hit lists."""
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from collect import get
from packets import materialize, text

HERE = Path(__file__).resolve().parent
BATCH = HERE / "calibration"
PILOT = HERE / "pilot"
SEED = "tabular-constraints-02"
QUOTAS = {"enriched": 17, "broad": 8}
CACHE = BATCH / ".cache" / "xml"


def inspect(pid, cache=CACHE):
    path = cache / (pid + ".xml")
    url = f"https://pmc-oa-opendata.s3.amazonaws.com/{pid}.1/{pid}.1.xml"
    try:
        raw = path.read_bytes() if path.exists() else get(url)
        root = ET.fromstring(raw)
        meta = root.find("./front/article-meta")
        if meta is None or not any(text(n).removeprefix("PMC") == pid[3:]
                for n in meta.findall("article-id") if n.get("pub-id-type") in ("pmc", "pmcid")):
            return "", "", "source identity unresolved"
        path.write_bytes(raw)
        title = text(meta.find("title-group/article-title"))
        doi = text(meta.find("article-id[@pub-id-type='doi']")).lower()
        if title.lower().startswith("retracted") or root.find(".//related-article[@related-article-type='retraction-forward']") is not None:
            return title, doi, "retracted"
        journal = text(root.find("./front/journal-meta/journal-title-group/journal-title"))
        if re.search("medRxiv|bioRxiv|Research Square|preprint|SSRN", journal, re.I) or doi.startswith("10.21203/"):
            return title, doi, "preprint"
        if root.get("article-type") == "abstract":
            return title, doi, "abstract-only record"
        if root.get("article-type") in ("correction", "retraction", "addendum"):
            return title, doi, "notice"
        return title, doi, ""
    except (OSError, ET.ParseError) as err:
        return "", "", "unresolved access: " + str(err)


def draw():
    source = json.loads((PILOT / "search.json").read_text())
    pilot = list(csv.DictReader((PILOT / "manifest.csv").open()))
    used = {r["pmcid"] for r in pilot}
    dois = {r["doi"].lower() for r in pilot if r["doi"]}
    titles = {r["title"].casefold() for r in pilot}
    selected, log = [], []
    CACHE.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(6) as pool:
        for q in source["queries"]:
            topic, arm = q["topic"], q["arm"]
            def rank(pid):
                return hashlib.sha256(f"{SEED}|{topic}|{arm}|{pid}".encode()).digest()
            ids = sorted(set(q["ids"]) - used, key=rank)
            left = QUOTAS[arm]
            while left:
                if len(ids) < left:
                    raise ValueError(f"Insufficient records in {topic}/{arm}")
                batch, ids = ids[:left], ids[left:]
                for pid, (title, doi, reason) in zip(batch, pool.map(inspect, batch)):
                    if not reason and ((doi and doi in dois) or title.casefold() in titles):
                        reason = "duplicate"
                    # The pilot found that the survey name alone retrieved unrelated topics.
                    cleaned = re.sub("health and nutrition examination survey", "", title, flags=re.I)
                    if not reason and topic == "nutrition" and not re.search("nutrition|diet|food", cleaned, re.I):
                        reason = "nutrition word confined to survey name"
                    log.append((topic, arm, pid, reason or "selected", title, doi))
                    if reason:
                        print(pid, reason, flush=True)
                        continue
                    used.add(pid)
                    if doi:
                        dois.add(doi)
                    titles.add(title.casefold())
                    selected.append(dict(topic=topic, arm=arm, pmcid=pid))
                    left -= 1
            print(topic, arm, len(selected), flush=True)
    source.update(seed=SEED, selected=selected, quotas=QUOTAS, pilot_excluded=[p["pmcid"] for p in pilot])
    with (BATCH / "draw.csv").open("w", newline="") as fp:
        writer = csv.writer(fp)
        writer.writerow(["topic", "arm", "pmcid", "status", "title", "doi"])
        writer.writerows(log)
    (BATCH / "search.json").write_text(json.dumps(source, indent=2) + "\n")


if __name__ == "__main__":
    if not (BATCH / "search.json").exists():
        draw()
    materialize(BATCH)
