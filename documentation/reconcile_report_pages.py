"""Refresh explicit report-page locators in response-letter.md after report edits.

Uses the source-page provenance comments retained in validation.md and the
renderer-generated documentation/page-map.json. It does not edit application files.
"""
from pathlib import Path
import argparse,json,re

def compact(values):
    values=sorted(set(values));groups=[]
    for v in values:
        if groups and v==groups[-1][-1]+1:groups[-1].append(v)
        else:groups.append([v])
    return ', '.join(str(g[0]) if len(g)==1 else f'{g[0]}–{g[-1]}' for g in groups)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);a=p.parse_args();root=a.root.resolve()
    mapping=json.loads((root/'documentation/page-map.json').read_text(encoding='utf8'))['source_pages']
    letter=root/'response-letter.md';text=letter.read_text(encoding='utf8');count=0
    def replace(m):
        nonlocal count
        keys=m[1].split(',');pages=[v for k in keys for v in mapping[k.strip()]];count+=1
        return f'[Report pp. {compact(pages)}](validation.pdf#page={min(pages)}) <!-- report-source-pages: {m[1]} -->'
    text=re.sub(r'\[Report pp\. [^\]]+\]\(validation\.pdf#page=\d+\) <!-- report-source-pages: ([^>]+) -->',replace,text)
    if count!=20:raise ValueError(f'Expected 11 required + 9 optional report locators; found {count}')
    letter.write_text(text,encoding='utf8');print(f'Reconciled {count} report locators.')
if __name__=='__main__':main()
