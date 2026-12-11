#!/usr/bin/env python3
"""Read-only PPTX inventory and preservation comparison. Python standard library."""
import argparse
from collections import Counter
import hashlib
import io
import json
from pathlib import Path
import posixpath
import xml.etree.ElementTree as E
from zipfile import ZipFile

NS = {'p':'http://schemas.openxmlformats.org/presentationml/2006/main',
      'a':'http://schemas.openxmlformats.org/drawingml/2006/main',
      'r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
def sha(data): return hashlib.sha256(data).hexdigest()
def write_json(path, data):
    with Path(path).open('x', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2); f.write('\n')
def rels(z, part):
    rp=posixpath.join(posixpath.dirname(part),'_rels',posixpath.basename(part)+'.rels')
    if rp not in z.namelist(): return {}
    return {r.get('Id'):{'type':r.get('Type','').rsplit('/',1)[-1],
        'target':r.get('Target') if r.get('TargetMode')=='External' else
        posixpath.normpath(posixpath.join(posixpath.dirname(part),r.get('Target',''))).lstrip('/'),
        'external':r.get('TargetMode')=='External'} for r in E.fromstring(z.read(rp))}
def paragraphs(root):
    return [''.join(e.text or '' for e in p.iter() if e.tag in
        (f"{{{NS['a']}}}t",f"{{{NS['a']}}}br")) for p in root.findall('.//a:p',NS)]
def rects(root):
    result=[]
    for tag in ['sp','pic','graphicFrame','cxnSp']:
        for element in root.findall('.//p:'+tag,NS):
            props=element.find('.//p:cNvPr',NS)
            xf=element.find('p:spPr/a:xfrm',NS)
            if xf is None: xf=element.find('p:xfrm',NS)
            if xf is None: continue
            off=xf.find('a:off',NS);ext=xf.find('a:ext',NS)
            if off is None or ext is None: continue
            result.append({'kind':tag,'name':props.get('name','') if props is not None else '',
                'id':props.get('id','') if props is not None else '',
                'box_emu':[int(off.get('x','0')),int(off.get('y','0')),int(ext.get('cx','0')),int(ext.get('cy','0'))]})
    return result

def audit(path):
    path=Path(path)
    with ZipFile(path) as z:
        if z.testzip(): raise ValueError('Corrupt ZIP member')
        names=set(z.namelist()); errors=[]
        for name in names:
            if name.endswith(('.xml','.rels')): E.fromstring(z.read(name))
        for name in names:
            if name.endswith('.rels'):
                if name=='_rels/.rels': part=''
                else: part=posixpath.join(posixpath.dirname(posixpath.dirname(name)),posixpath.basename(name)[:-5])
                for r in rels(z,part).values():
                    if not r['external'] and r['target'] not in names: errors.append({'part':part,'missing':r['target']})
        pres=E.fromstring(z.read('ppt/presentation.xml'));size=pres.find('p:sldSz',NS)
        pr=rels(z,'ppt/presentation.xml');slides=[]
        for index,item in enumerate(pres.findall('p:sldIdLst/p:sldId',NS),1):
            part=pr[item.get('{'+NS['r']+'}id')]['target'];root=E.fromstring(z.read(part));rr=rels(z,part)
            notes=[];media=[];charts=[];external=[];inherited=[]
            for r in rr.values():
                if r['external']: external.append(r['target']);continue
                target=r['target']
                if target not in names:continue
                if r['type']=='notesSlide':
                    nr=E.fromstring(z.read(target))
                    for sp in nr.findall('.//p:sp',NS):
                        ph=sp.find('p:nvSpPr/p:nvPr/p:ph',NS)
                        if ph is None or ph.get('type') not in ['sldNum','sldImg','dt','hdr','ftr']:
                            notes.extend(paragraphs(sp))
                if r['type'] in ['image','audio','video','media']:
                    media.append({'sha256':sha(z.read(target)),'extension':Path(target).suffix.lower()})
                if r['type']=='chart':
                    cr=E.fromstring(z.read(target));books=[]
                    for crrel in rels(z,target).values():
                        if not crrel['external'] and crrel['target'] in names and crrel['type']=='package':
                            books.append(sha(z.read(crrel['target'])))
                    charts.append({'sha256':sha(z.read(target)),'data':[[e.tag.rsplit('}',1)[-1],e.text or ''] for e in cr.iter() if e.tag.rsplit('}',1)[-1] in ['f','v']], 'workbook_sha256':books})
                if r['type']=='slideLayout':
                    lr=E.fromstring(z.read(target));inherited.extend(rects(lr))
                    for mr in rels(z,target).values():
                        if mr['type']=='slideMaster' and mr['target'] in names:inherited.extend(rects(E.fromstring(z.read(mr['target']))))
            shapes=root.findall('.//p:sp',NS)
            slide={'index':index,'slide_key':item.get('id'),'part':part,'text':paragraphs(root),
                'notes':notes,'media':media,'charts':charts,'tables':[paragraphs(t) for t in root.findall('.//a:tbl',NS)],
                'text_shape_count':sum(bool(s.findall('.//a:t',NS)) for s in shapes),
                'image_count':len(root.findall('.//p:pic',NS)), 'external_links':external,
                'geometry':rects(root),'inherited_geometry':inherited}
            slide['content_fingerprint']=sha(json.dumps({k:slide[k] for k in ['text','notes','media','charts','tables']},sort_keys=True,ensure_ascii=False).encode())
            slides.append(slide)
        fonts=Counter()
        for name in names:
            if name.startswith('ppt/') and name.endswith('.xml'):
                for el in E.fromstring(z.read(name)).iter():
                    if el.get('typeface'):fonts[el.get('typeface')]+=1
        return {'schema_version':1,'path':str(path.resolve()),'sha256':sha(path.read_bytes()),
            'slide_size_emu':{'cx':int(size.get('cx')),'cy':int(size.get('cy'))},'slide_count':len(slides),
            'slides':slides,'fonts_observed':dict(fonts),'relationship_errors':errors,
            'risk_flags':{'emf_wmf_parts':[n for n in names if n.lower().endswith(('.emf','.wmf'))],
                'has_animations':any(b'<p:timing' in z.read(n) or b':timing' in z.read(n) for n in names if n.startswith('ppt/slides/') and n.endswith('.xml')),
                'embeddings':[n for n in names if n.startswith('ppt/embeddings/')],
                'macros':[n for n in names if n.lower().endswith('vbaproject.bin')]},
            'limitations':['Structure only; not a render or native PowerPoint verification.',
                'PPTX element groups and inherited text require manual review.',
                'Fingerprints are not semantic equivalence or animation certification.']}

def compare(before, after, locks=None):
    findings=[];warnings=[]
    def flag(code,slide=None,**detail):findings.append({'code':code,'slide':slide,**detail})
    if before['slide_size_emu']!=after['slide_size_emu']:flag('ratio_or_size_changed')
    if before['slide_count']!=after['slide_count']:flag('slide_count_changed')
    if [s['slide_key'] for s in before['slides']] != [s['slide_key'] for s in after['slides']]:warnings.append('slide_keys_or_order_changed: import may reassign IDs; verify manually')
    for i,(a,b) in enumerate(zip(before['slides'],after['slides']),1):
        for field in ['text','notes','tables','external_links']:
            if a[field]!=b[field]:flag(field+'_changed',i)
        if a['image_count']!=b['image_count']:flag('image_object_count_changed',i)
        if Counter(x['sha256'] for x in a['media'])!=Counter(x['sha256'] for x in b['media']):flag('media_changed',i)
        if [x['data'] for x in a['charts']]!=[x['data'] for x in b['charts']]:flag('chart_data_changed',i)
        if [x['workbook_sha256'] for x in a['charts']]!=[x['workbook_sha256'] for x in b['charts']]:flag('chart_workbook_changed',i)
    for lock in (locks or {}).get('slides',[]):
        old=next((s for s in before['slides'] if s['slide_key']==lock['slide_key']),None)
        new=next((s for s in after['slides'] if s['slide_key']==lock['slide_key']),None)
        if old is None or new is None:flag('locked_slide_missing_or_id_changed',slide_key=lock['slide_key']);continue
        if lock.get('content',True) and old['content_fingerprint']!=new['content_fingerprint']:flag('locked_content_changed',new['index'])
        if lock.get('layout',False) and old['geometry']!=new['geometry']:flag('locked_layout_changed',new['index'])
    return {'schema_version':1,'status':'review_required' if findings or warnings else 'structurally_equal',
            'findings':findings,'warnings':warnings,'visual_review_required':True,
            'note':'Expected authorized edits also appear as findings; review each instead of disabling checks.'}

def main():
    ap=argparse.ArgumentParser(description=__doc__);sub=ap.add_subparsers(dest='command',required=True)
    p=sub.add_parser('snapshot');p.add_argument('pptx',type=Path);p.add_argument('--output',type=Path)
    p=sub.add_parser('compare');p.add_argument('before',type=Path);p.add_argument('after',type=Path);p.add_argument('--locks',type=Path);p.add_argument('--output',type=Path)
    args=ap.parse_args()
    if args.command=='snapshot':result=audit(args.pptx)
    else:
        def load(p):return json.loads(p.read_text()) if p.suffix=='.json' else audit(p)
        result=compare(load(args.before),load(args.after),json.loads(args.locks.read_text()) if args.locks else None)
    if args.output:write_json(args.output,result)
    print(json.dumps(result if not args.output else {'output':str(args.output),'status':result.get('status','audited')},ensure_ascii=False,indent=2))
    if args.command=='compare' and result['status']!='structurally_equal':return 2
    if args.command=='snapshot' and result['relationship_errors']:return 2
    return 0
if __name__=='__main__':raise SystemExit(main())
