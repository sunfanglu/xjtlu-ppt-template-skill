#!/usr/bin/env python3
"""Render an unchanged PPTX with LibreOffice and pdftoppm, using isolated profiles."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
from deck_audit import audit,sha,write_json

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('pptx',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--soffice');p.add_argument('--pdftoppm');p.add_argument('--timeout',type=int,default=120);p.add_argument('--check-only',action='store_true');a=p.parse_args()
    lo=a.soffice or shutil.which('soffice');ppm=a.pdftoppm or shutil.which('pdftoppm')
    if a.check_only:print(json.dumps({'soffice':lo,'pdftoppm':ppm,'powerpoint_open_tested':False}));return 0 if lo and ppm else 2
    if not lo or not ppm:raise RuntimeError('Need existing LibreOffice and pdftoppm; no packages will be installed.')
    source=a.pptx.resolve();baseline=audit(source);dest=a.output.resolve();dest.mkdir(parents=True,exist_ok=False)
    started=time.monotonic();record={'engine':'LibreOffice + pdftoppm','source_sha256':baseline['sha256'],'status':'started','powerpoint_open_tested':False}
    try:
        with tempfile.TemporaryDirectory(prefix='xjtlu-render-') as t:
            temp=Path(t);env=os.environ.copy()
            if Path('/System/Library/Fonts').exists():
                conf=temp/'fonts.conf';conf.write_text('<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd"><fontconfig><dir>/System/Library/Fonts</dir><dir>/System/Library/Fonts/Supplemental</dir><dir>/Library/Fonts</dir><cachedir>'+str(temp/'cache')+'</cachedir></fontconfig>');env['FONTCONFIG_FILE']=str(conf)
            shutil.copy2(source,temp/'source.pptx')
            commands=[[lo,'-env:UserInstallation='+ (temp/'profile').as_uri(),'--headless','--convert-to','pdf','--outdir',str(dest),str(temp/'source.pptx')],
                [ppm,'-png','-scale-to','1400',str(dest/'source.pdf'),str(dest/'slide')]]
            logs=[]
            for cmd in commands:
                r=subprocess.run(cmd,capture_output=True,text=True,env=env,timeout=a.timeout,check=True);logs.append({'stdout':r.stdout[-3000:],'stderr':r.stderr[-3000:]})
            previews=sorted(dest.glob('slide-*.png'));assert len(previews)==baseline['slide_count'], 'Preview count mismatch'
            assert sha(source.read_bytes())==baseline['sha256'],'Source changed'
            record.update(status='rendered_not_visually_reviewed',preview_count=len(previews),logs=logs)
    except Exception as e:record.update(status='failed',error=str(e));raise
    finally:
        record['elapsed_seconds']=round(time.monotonic()-started,2);write_json(dest/'render-report.json',record)
    print(json.dumps({'output':str(dest),'status':record['status'],'preview_count':record['preview_count']},ensure_ascii=False))
    return 0
if __name__=='__main__':raise SystemExit(main())
