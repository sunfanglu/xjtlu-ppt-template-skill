#!/usr/bin/env python3
"""Export native speaker notes for review; never writes a PPTX."""
import argparse
from pathlib import Path
from deck_audit import audit,write_json

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('pptx',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    d=audit(a.pptx);records=[{'slide':s['index'],'slide_key':s['slide_key'],'notes':s['notes']} for s in d['slides']]
    if a.output.suffix=='.json':write_json(a.output,{'source_sha256':d['sha256'],'slides':records})
    else:
        with a.output.open('x',encoding='utf-8') as f:
            for s in records:f.write(f"## 第{s['slide']}页（ID {s['slide_key']}）\n\n"+'\n'.join(s['notes'])+'\n\n')
    print(a.output)
if __name__=='__main__':main()
