#!/usr/bin/env python3
"""Check locked XJTLU asset hashes or advise on a deck's footer/crest geometry."""
import argparse
import json
from pathlib import Path
from deck_audit import audit,sha

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--pptx',type=Path);p.add_argument('--cover-slides',default='1');a=p.parse_args()
    root=Path(__file__).resolve().parents[1]
    lock=json.loads((root/'references/style-assets-lock.json').read_text());bad=[]
    for name,digest in lock['files'].items():
        f=root/name
        if not f.is_file() or sha(f.read_bytes())!=digest:bad.append(name)
    findings=[]
    if a.pptx:
        deck=audit(a.pptx);W=deck['slide_size_emu']['cx'];H=deck['slide_size_emu']['cy'];scale=H/720
        covers={int(x) for x in a.cover_slides.split(',') if x}
        for s in deck['slides']:
            furniture=s['geometry']+s['inherited_geometry'];top=H*(696/720)
            bars=[e for e in furniture if e['name']=='Brand gradient footer']
            if not bars:findings.append({'slide':s['index'],'issue':'recognized_footer_not_found_manual_review'})
            for e in bars:
                x,y,w,h=e['box_emu']
                if abs(y-top)>scale or abs(h-H/30)>scale or abs(w-W)>scale:findings.append({'slide':s['index'],'issue':'footer_geometry'})
            if s['index'] not in covers:
                marks=[e for e in furniture if 30*scale<e['box_emu'][2]<60*scale and 40*scale<e['box_emu'][3]<65*scale and e['box_emu'][0]>W*.85]
                if not marks:findings.append({'slide':s['index'],'issue':'crest_geometry_not_recognized'})
                for e in marks:
                    _,y,_,h=e['box_emu']
                    if top-y-h<12*scale-scale*.01:findings.append({'slide':s['index'],'issue':'crest_footer_clearance'})
    print(json.dumps({'asset_hash_failures':bad,'geometry_findings':findings,'visual_review_required':True,
        'limitations':'Geometry recognises current XJTLU template, not all imported layouts; it does not verify glyphs, colors or visual identity.'},ensure_ascii=False,indent=2))
    return 2 if bad or findings else 0
if __name__=='__main__':raise SystemExit(main())
