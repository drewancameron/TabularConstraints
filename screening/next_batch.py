"""Draw or replay a further 100 detailed reviews from the original PMC hit lists."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from functools import partial
from hashlib import sha256
from pathlib import Path
import argparse
import csv
import json
import re
import unicodedata

from calibrate import PILOT, QUOTAS, inspect
from packets import materialize
from summarize import ACTIONS, ROUTES, read, summarize, write

HERE = Path(__file__).resolve().parent
BATCH = HERE / "round3"
PRIOR = [PILOT / "manifest.csv", HERE / "calibration/draw.csv"]
SEED = "tabular-constraints-03"
# Fill the smallest enriched pool first, before cross-topic duplicates are assigned.
ORDER = ("social_science", "nutrition", "psychology", "epidemiology")
FIELDS = ["topic", "arm", "pmcid", "status", "title", "doi"]


def rows(path):
    with path.open(newline="") as fp:
        return list(csv.DictReader(fp))


def key(s):
    return "".join(c for c in unicodedata.normalize("NFKC",s).casefold() if c.isalnum())


def selection(lookup):
    source = json.loads((PILOT / "search.json").read_text())
    prior = [r for f in PRIOR for r in rows(f)]
    used = {r["pmcid"] for r in prior}
    dois = {r["doi"].lower() for r in prior if r["doi"]}
    titles = {key(r["title"]) for r in prior if r["title"]}
    source.update(seed=SEED, excluded=sorted(used), order=list(ORDER), quotas=QUOTAS,
                  fallback="Transfer exhausted enriched quota to same-topic broad",selected=[])
    log = []
    for topic in ORDER:
        left = 0
        for arm in ("enriched","broad"):
            q, = (q for q in source["queries"] if (q["topic"],q["arm"])==(topic,arm))
            left += QUOTAS[arm]
            def rank(pid):
                return sha256(f"{SEED}|{topic}|{arm}|{pid}".encode()).digest()
            ids = sorted(set(q["ids"])-used, key=rank)
            while left and ids:
                batch,ids=ids[:left],ids[left:]
                for pid,(title,doi,reason) in zip(batch,lookup(batch),strict=True):
                    used.add(pid)
                    if not reason and ((doi and doi in dois) or key(title) in titles):
                        reason="duplicate"
                    cleaned = re.sub("health and nutrition examination survey","",title,flags=re.I)
                    if not reason and topic=="nutrition" and not re.search("nutrition|diet|food",cleaned,re.I):
                        reason="nutrition word confined to survey name"
                    rec=dict(topic=topic,arm=arm,pmcid=pid)
                    log.append(dict(**rec,status=reason or "selected",title=title,doi=doi))
                    if not reason:
                        if doi:
                            dois.add(doi)
                        titles.add(key(title))
                        source["selected"].append(rec)
                        left-=1
        if left:
            raise ValueError(f"Unfilled quota for {topic}")
    return source,log


def draw():
    cache=BATCH/".cache/xml"
    cache.mkdir(parents=True,exist_ok=True)
    if not (BATCH/"search.json").exists():
        with ThreadPoolExecutor(6) as pool:
            source,log=selection(lambda batch: pool.map(partial(inspect,cache=cache),batch))
        source["drawn"]=datetime.now(timezone.utc).isoformat()
        write(BATCH/"draw.csv",FIELDS,log)
        (BATCH/"search.json").write_text(json.dumps(source,indent=2)+"\n")
    materialize(BATCH)


def validate(folder=BATCH):
    attempts=read([folder/"draw.csv"],"status")
    def saved(ids):
        for pid in ids:
            r=attempts[pid]
            s=r["status"]
            if s not in ("selected","duplicate","nutrition word confined to survey name",
                         "preprint","notice","retracted","abstract-only record","source identity unresolved") and not s.startswith("unresolved access:"):
                raise ValueError(f"Review exclusion for {pid}")
            yield r["title"],r["doi"],("" if s in ("selected","duplicate","nutrition word confined to survey name") else s)
    source,log=selection(saved)
    snapshot=json.loads((folder/"search.json").read_text())
    datetime.fromisoformat(snapshot.pop("drawn"))
    if source!=snapshot or log!=list(attempts.values()):
        raise ValueError("Draw or replacement history differs")
    m=read([folder/"manifest.csv"],"status")
    if len(m)!=100 or list(m)!=[x["pmcid"] for x in source["selected"]]:
        raise ValueError("Expected 100 distinct selected records")
    for pid,r in m.items():
        a=attempts[pid]
        if (r["status"]!="retrieved" or a["status"]!="selected" or r["doi"].lower()!=a["doi"]
                or any(a[k]!=r[k] for k in ["topic","arm","title"])):
            raise ValueError(f"Check source metadata for {pid}")
        xml=folder/".cache/xml"/(pid+".xml")
        if xml.exists() and sha256(xml.read_bytes()).hexdigest()!=r["sha256"]:
            raise ValueError(f"Changed source for {pid}")
    return m


def assemble(folder=BATCH):
    """Confirm the frozen draw and one complete review per paper, then rebuild all outputs."""
    manifest=validate(folder)
    hfields=["pmcid","action","assignment","adjusted_barrier"]
    vfields=["pmcid","route","model","table_evidence","regression_evidence","sample_missingness","limitation"]
    sfields=["pmcid","url","sha256","note"]
    handoffs,attachments={},[]
    for topic in ORDER:
        expected={p for p,r in manifest.items() if r["topic"]==topic}
        reviews=read([folder/f"vet_{topic}.csv"],"route",ROUTES)
        assignments=read([folder/f"handoff_{topic}.csv"],"action",set(ACTIONS))
        if len(expected)!=25 or set(reviews)!=expected or set(assignments)!=expected:
            raise ValueError(f"Review coverage differs for {topic}")
        if (any(list(r)!=vfields for r in reviews.values()) or
            any(list(r)!=hfields for r in assignments.values())):
            raise ValueError(f"Incorrect handoff or review fields for {topic}")
        handoffs.update(assignments)
        for r in rows(folder/f"supplements_{topic}.csv"):
            if (list(r)!=sfields or not r['note'] or r['pmcid'] not in expected or
                    not r['url'].startswith('https://') or not re.fullmatch('[a-f0-9]{64}',r['sha256'])):
                raise ValueError(f"Invalid source log for {topic}")
            attachments.append(r)
    if len({r['url'] for r in attachments})!=len(attachments):
        raise ValueError("Duplicate supplementary URL")
    for f in ("notices.csv","versions.csv"):
        records=read([folder/f],"pmcid")
        if list(records)!=list(manifest):
            raise ValueError(f"Incomplete source coverage in {f}")
        for pid,r in records.items():
            if f=="notices.csv":
                if r['pubmed_status'] in ('no PMID','unresolved'):
                    raise ValueError(f"Review PubMed status of {pid}")
                for notice in r["xml_forward"].split():
                    if not any(a["pmcid"]==pid and notice in a["url"] for a in attachments):
                        raise ValueError(f"Unreviewed notice {notice} for {pid}")
            elif r["xml_versions"]!=f"{pid}.1/{pid}.1.xml":
                raise ValueError(f"Review archived versions for {pid}")
    if (folder/"screen.csv").exists():
        raise ValueError("Unexpected fast review in detailed-only round")
    write(folder/"handoff.csv",hfields,[handoffs[p] for p in manifest])
    write(folder/"supplements.csv",sfields,attachments)
    summarize(folder)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--retrieve",action="store_true",help="Fetch PMC sources and prepare the review files")
    if parser.parse_args().retrieve:
        draw()
        validate()
    else:
        assemble()
