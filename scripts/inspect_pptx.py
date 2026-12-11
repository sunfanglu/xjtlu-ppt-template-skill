#!/usr/bin/env python3
"""Compatibility entrypoint: inspect a PPTX in its actual presentation order."""
import argparse
import json
from pathlib import Path
from deck_audit import audit

def inspect(path):
    d=audit(path)
    return {**d,'notes_parts':sum(bool(s['notes']) for s in d['slides']),
        'fonts_observed':d['fonts_observed'],
        'note':'notes_parts is now the number of slides with extracted notes; deck_audit is the canonical inspector.'}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('pptx',type=Path);a=p.parse_args()
    print(json.dumps(inspect(a.pptx),ensure_ascii=False,indent=2))
