"""Optional source replay. Pass a local v1 questionnaire path as the only argument."""
import csv
from hashlib import md5
from io import BytesIO
from pathlib import Path
import re
import sys
from urllib.request import urlopen
import xml.etree.ElementTree as ET
from zipfile import ZipFile

base = 'https://pmc-oa-opendata.s3.amazonaws.com/PMC11153174.1/'


def fetch(path, filename, checksum):
    if path and Path(path).exists():
        raw = Path(path).read_bytes()
    else:
        with urlopen(base + filename, timeout=60) as handle:
            raw = handle.read()
    assert md5(raw).hexdigest() == checksum, filename
    return raw


fetch('../../../batch/.cache/PMC11153174.pdf', 'PMC11153174.1.pdf',
      'ac6f6c0e4a3e34aeab39563441a220f3')
xml = fetch('../../../screening/calibration/.cache/xml/PMC11153174.xml',
            'PMC11153174.1.xml', '55591f1728ea1221eb360e9b3655d40c')
docx = fetch(sys.argv[1] if len(sys.argv) > 1 else None, 'mmc1.docx',
             'be90aedad61ed512f4d7ee893d5ac607')
paper = ET.fromstring(xml)
href = '{http://www.w3.org/1999/xlink}href'
assert [m.get(href) for m in paper.findall('.//supplementary-material/media')] == ['mmc1.docx']
with ZipFile(BytesIO(docx)) as z:
    assert not any('embeddings/' in f for f in z.namelist())
    doc = ET.fromstring(z.read('word/document.xml'))
table, = [tbl for tbl in doc.findall('.//{*}tbl') if 'following three' in ''.join(tbl.itertext())]
form = [[' '.join(''.join(p.itertext()).strip() for p in cell.findall('{*}p')).strip()
         for cell in r.findall('{*}tc')] for r in table.findall('{*}tr')]
assert 'alone or jointly with your husband/parents' in form[0][0]
assert form[1:] == [[name, 'Yes No'] for name in
                    ['Own health care', 'Major household purchases', 'Visits to her family or relatives']]
print('Questionnaire section IV:', form[1:])

t1, t2, t3 = (paper.find(f".//table-wrap[@id='tbl{i}']") for i in (1, 2, 3))
rows = {''.join(row[0].itertext()): row for tbl in (t1, t2) for row in tbl.findall('.//tbody/tr')}


def freqs(key):
    return tuple(map(int, rows[key][2].itertext()))


for suffix, count in zip(['own health care', 'major household purchase',
                          'visiting families and relatives'], [389, 262, 216]):
    name = 'Participation in decision of ' + suffix
    assert freqs(name) == (count, 621 - count)
    assert list(rows[name][1].itertext()) == ['Alone or jointly with her husband/parents',
                                            'Husband/parents only']
    print(name, freqs(name))
assert freqs("Women's decision-making autonomy") == (260, 361)
edu = freqs('Respondent educational status')
totals = (*edu[:2], sum(edu[2:]), *freqs('Husband educational status'),
          *freqs('Family monthly income'), *freqs('ANC visit'),
          *reversed(freqs('Morbidity in the past two weeks')),
          *reversed(freqs('Nutritional information')),
          *freqs("Women's decision-making autonomy"), *freqs('Food insecurity'))
with open('../inputs.csv') as f:
    data = list(csv.DictReader(f))
xml_rows = t3.findall('.//tbody/tr')
assert len(xml_rows) == len(data) == len(totals) == 22
for row, target, total in zip(xml_rows, data, totals):
    level, a, b, crude, adj = [''.join(cell.itertext()) for cell in row][-5:]
    assert (level, a, b) == (target['level'], target['cases'], target['controls'])
    assert int(a) + int(b) == total
    if target['reference'] == '1':
        assert crude == adj == '1'
    else:
        assert re.findall(r'\d+\.\d+', crude + ' ' + adj) == [
            target[key] for key in ('cor', 'cl', 'cu', 'aor', 'al', 'au')]
print('All 22 Table 3 category counts and 84 OR/limit components agree with the transcription.')
