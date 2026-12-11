#!/usr/bin/env python3
"""Create an isolated XJTLU task workspace; never overwrite a source or workspace."""
import argparse
from datetime import datetime
import json
from pathlib import Path
import shutil
from zoneinfo import ZoneInfo
from deck_audit import audit,sha,write_json

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('output',type=Path)
    p.add_argument('--ratio',choices=['4x3','16x9'],default='16x9');p.add_argument('--source',type=Path)
    p.add_argument('--profile',choices=['teaching','research','defense','seminar'],default='teaching')
    p.add_argument('--language',choices=['zh','en','bilingual'],default='en');p.add_argument('--include-photos',action='store_true')
    a=p.parse_args();root=Path(__file__).resolve().parents[1];dest=a.output.resolve()
    source=a.source.resolve() if a.source else root/'assets/templates'/f'xjtlu-hss-{a.ratio}.pptx'
    baseline=audit(source) # fail before creating workspace if source is unavailable
    if dest.exists():raise FileExistsError('Refusing existing workspace: '+str(dest))
    dest.mkdir(parents=True)
    for d in ['source','assets','planning','data','figures','output/versions','output/previews','output/private']:(dest/d).mkdir(parents=True,exist_ok=True)
    name=source.name if a.source else 'template.pptx';shutil.copy2(source,dest/'source'/name)
    for f in (root/'assets').glob('*.png'):shutil.copy2(f,dest/'assets'/f.name)
    if a.include_photos:shutil.copytree(root/'assets/photos',dest/'assets/photos')
    baseline['path']=str((dest/'source'/name).resolve());write_json(dest/'planning/baseline.json',baseline)
    stamp=datetime.now(ZoneInfo('Asia/Shanghai')).strftime('%Y%m%d-%H%M%S')
    manifest={'schema_version':2,'mode':'revise' if a.source else 'create','profile':a.profile,'language':a.language,
        'source_file':str(Path('source')/name),'source_sha256':sha(source.read_bytes()),'source_slide_size_emu':baseline['slide_size_emu'],
        'proposed_output':f'output/versions/{source.stem}__{stamp}__r01.pptx',
        'status':'workspace_only_not_an_authored_deck','style_version':'personal-v7','qa_status':'not_started'}
    write_json(dest/'planning/manifest.json',manifest);write_json(dest/'planning/slide-locks.json',{'slides':[]})
    write_json(dest/'planning/sources.json',{'sources':[]})
    (dest/'planning/revisions.md').write_text('# 修订记录\n\n以source副本为基线；记录用户要求、修改页、保留内容、字体替换、预览与实际导出结果。\n',encoding='utf-8')
    print(json.dumps({'workspace':str(dest),**manifest},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
