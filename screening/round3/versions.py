"""List archived PMC JATS versions for the batch. Save original listings in the local cache."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import csv
import re
import sys
import xml.etree.ElementTree as ET

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from collect import get
from summarize import write

def versions(p):
    url=f"https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix={p}."
    file=here/'.cache/versions'/f'{p}.xml'
    try:
        if not file.exists():
            file.write_bytes(get(url))
        listing=ET.parse(file)
        if listing.findtext('./{*}IsTruncated')!='false':
            raise ValueError("truncated")
        paths=[key.text for key in listing.findall('.//{*}Key') if re.fullmatch(p+r'\.\d+/'+p+r'\.\d+\.xml',key.text)]
        value=" ".join(paths) if paths else "unresolved"
    except (ValueError,ET.ParseError,OSError) as e:
        print(p,e,flush=True)
        value="unresolved"
    return dict(pmcid=p,listing=url,xml_versions=value)

if __name__=="__main__":
    (here/'.cache/versions').mkdir(exist_ok=True,parents=True)
    with (here/"manifest.csv").open() as fp, ThreadPoolExecutor(5) as pool:
        records=list(pool.map(versions,[r['pmcid'] for r in csv.DictReader(fp)]))
    for r in records:
        p=r['pmcid']
        if r["xml_versions"]!=f"{p}.1/{p}.1.xml":
            print(r)
    write(here/'versions.csv',['pmcid','listing','xml_versions'],records)
