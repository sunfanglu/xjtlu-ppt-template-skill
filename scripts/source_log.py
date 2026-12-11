#!/usr/bin/env python3
"""Record an already reviewed source. Does not fetch pages or download images."""
import argparse
from datetime import datetime
import json
from pathlib import Path
import tempfile
import os
from urllib.parse import urlparse
from zoneinfo import ZoneInfo
from deck_audit import sha

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('manifest',type=Path);p.add_argument('--url',required=True)
    p.add_argument('--title',required=True);p.add_argument('--note',default='');p.add_argument('--local-file',type=Path)
    p.add_argument('--usage',choices=['reference','used','pending','rejected'],default='pending');p.add_argument('--rights',default='待核实');p.add_argument('--slides',default='')
    a=p.parse_args();u=urlparse(a.url)
    if u.scheme not in ['http','https'] or not u.netloc or u.username or u.password:raise ValueError('Use a source HTTP(S) URL without embedded credentials')
    d=json.loads(a.manifest.read_text()) if a.manifest.exists() else {'sources':[]}
    local={'path':str(a.local_file),'sha256':sha(a.local_file.read_bytes())} if a.local_file else None
    record={'url':a.url,'title':a.title,'recorded_at':datetime.now(ZoneInfo('Asia/Shanghai')).isoformat(timespec='seconds'),
        'note':a.note,'usage':a.usage,'rights':a.rights,'slides':a.slides,'local_file':local}
    # Keep repeated observations and the user's wording; never silently replace an earlier record.
    d['sources'].append(record);a.manifest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile('w',encoding='utf-8',dir=a.manifest.parent,delete=False) as f:
        json.dump(d,f,ensure_ascii=False,indent=2);f.write('\n');tmp=f.name
    os.replace(tmp,a.manifest);print(json.dumps({'recorded':a.url,'observations':len(d['sources'])},ensure_ascii=False))
if __name__=='__main__':main()
