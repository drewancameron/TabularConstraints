"""Build compact and detailed review inputs from a frozen set of PMCID records."""
import csv
import hashlib
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

from collect import get


def text(node):
    return " ".join("".join(node.itertext()).split()) if node is not None else ""


def build(root):
    title = text(root.find(".//article-meta/title-group/article-title"))
    doi = text(root.find(".//article-meta/article-id[@pub-id-type='doi']"))
    abstract = " ".join(text(a) for a in root.findall(".//article-meta/abstract"))
    blocks = []
    tables = list(root.findall(".//table-wrap"))
    for t in tables:
        caption = " ".join([text(t.find("label")), text(t.find("caption"))])
        rows = []
        for row in t.findall(".//tr"):
            cells = [" ".join(text(c).split()) for c in row if c.tag in ("td", "th")]
            rows.append(" | ".join(cells))
        blocks.append((caption, rows, text(t.find("table-wrap-foot"))))
    figs = [text(f.find("label")) + " " + text(f.find("caption")) for f in root.findall(".//fig")]
    supplements = [text(s)[:300] for s in root.findall(".//supplementary-material")]
    lead = [title, doi]
    short = lead + [abstract[:2000]]
    full = lead + [abstract]
    for section in root.findall("./body/sec"):
        heading = text(section.find("title"))
        if not re.search(r'method|result|analys|participant|sample|measure|procedure|statistic|design|population|data |material|finding', heading, re.I):
            continue
        full.append(heading)
        for el in section.iter():
            if el.tag == "title" and el is not section.find("title"):
                full.append(text(el))
            if el.tag == "p" and el.find(".//table-wrap") is None:
                full.append(text(el))
    for caption, rows, foot in blocks:
        short.extend([caption, *rows[:4], foot[:300]])
        full.extend([caption, *rows, foot])
        if not rows:
            short.append("[Table text unavailable]")
            full.append("[Table text unavailable]")
    end = figs + supplements
    return title, doi, len(tables), "\n".join(short + end), "\n".join(full + end)


def materialize(folder):
    cache = folder / ".cache"
    for sub in ("xml", "screen", "vet"):
        (cache / sub).mkdir(parents=True, exist_ok=True)
    records = []
    for item in json.loads((folder / "search.json").read_text())["selected"]:
        pid = item["pmcid"]
        xml = cache / "xml" / f"{pid}.xml"
        url = f"https://pmc-oa-opendata.s3.amazonaws.com/{pid}.1/{pid}.1.xml"
        rec = dict(**item, url=url)
        try:
            if not xml.exists():
                xml.write_bytes(get(url))
            raw = xml.read_bytes()
            root = ET.fromstring(raw)
            actual = [text(n) for n in root.findall(".//article-meta/article-id") if n.get("pub-id-type") in ("pmc", "pmcid")]
            if pid not in actual and pid[3:] not in actual:
                raise ValueError(f"Unexpected PMCID {actual}")
            title, doi, tables, screen, vet = build(root)
            withdrawn = root.find(".//related-article[@related-article-type='retraction-forward']") is not None or title.lower().startswith("retracted")
            rec.update(status="retracted" if withdrawn else "retrieved", title=title, doi=doi, tables=tables, screen_chars=len(screen),
                       vet_chars=len(vet), sha256=hashlib.sha256(raw).hexdigest())
            for sub, body in [("screen", screen), ("vet", vet)]:
                (cache / sub / f"{pid}.txt").write_text(body + "\n")
            print(pid, tables, len(screen), len(vet), title, flush=True)
        except (OSError, ET.ParseError, ValueError) as e:
            rec.update(status=f"unresolved access: {e}")
            print(pid, rec["status"], flush=True)
        records.append(rec)
    dest = folder / "manifest.csv"
    fields = ["topic", "arm", "pmcid", "status", "title", "doi", "url", "tables", "screen_chars", "vet_chars", "sha256"]
    if dest.exists():
        with dest.open() as fp:
            old = {row["pmcid"]: row["sha256"] for row in csv.DictReader(fp)}
        for r in records:
            if old.get(r["pmcid"]) and old[r["pmcid"]] != r.get("sha256"):
                raise ValueError("Source changed. Review in a separate folder: " + r["pmcid"])
    with dest.open("w", newline="") as fp:
        writer = csv.DictWriter(fp, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)


if __name__ == "__main__":
    materialize(Path(sys.argv[1]))
