"""Public PubMed status links for the frozen source records. No numerical checks."""
import csv
import hashlib
from pathlib import Path
import sys
import time
import xml.etree.ElementTree as ET
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from collect import get
from summarize import write

ids={}
for r in csv.DictReader((here/'manifest.csv').open()):
    pid=r['pmcid']
    doc=ET.parse(here/'.cache/xml'/f'{pid}.xml')
    pmid=doc.findtext("./front/article-meta/article-id[@pub-id-type='pmid']")
    links=[a.get('{http://www.w3.org/1999/xlink}href') for a in doc.findall("./front/article-meta/related-article") if 'forward' in a.get("related-article-type","")]
    ids[pid]=dict(pmcid=pid,pmid=pmid or '',xml_forward=' '.join(links),pubmed_status='no PMID' if not pmid else 'unresolved')
pmids={v["pmid"]:k for k,v in ids.items() if v["pmid"]}
for i in range(0,len(pmids),20):
    chunk=list(pmids)[i:i+20]
    target=here/'.cache'/('pm_'+hashlib.sha256(','.join(chunk).encode()).hexdigest()[:10]+'.xml')
    if not target.exists():
        time.sleep(.5)
        target.write_bytes(get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id="+','.join(chunk)+"&retmode=xml"))
    for article in ET.parse(target).findall('PubmedArticle'):
        record=ids[pmids[article.findtext("./MedlineCitation/PMID")]]
        tags=[e.get('RefType')+" "+e.findtext("PMID","") for e in article.findall('.//CommentsCorrections')
              if e.get('RefType') in ('ErratumIn','RetractionIn','UpdateIn','ExpressionOfConcernIn','CorrectedandRepublishedIn','RepublishedIn','PartialRetractionIn')]
        tags += [e.text for e in article.findall('.//PublicationType') if e.text in ('Retracted Publication','Published Erratum','Preprint','Retraction of Publication')]
        record["pubmed_status"]=' | '.join(tags) if tags else 'no relevant link'
write(here/'notices.csv',list(next(iter(ids.values()))),ids.values())
for v in ids.values():
    if v['xml_forward'] or v['pubmed_status']!='no relevant link':print(v)
