"""Behavioral tests use private copies, never change the style assets."""
from pathlib import Path
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile,ZIP_DEFLATED
import xml.etree.ElementTree as E

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from deck_audit import audit,compare,NS
BASE=ROOT/'assets/templates/xjtlu-hss-16x9.pptx'
class Checks(unittest.TestCase):
    def setUp(self):self.tmp=tempfile.TemporaryDirectory(prefix='xjtlu-v8-test-');self.dir=Path(self.tmp.name)
    def tearDown(self):self.tmp.cleanup()
    def run_cli(self,name,*args):return subprocess.run([sys.executable,str(ROOT/'scripts'/name),*map(str,args)],capture_output=True,text=True)
    def altered(self,change):
        with ZipFile(BASE) as z:parts={n:z.read(n) for n in z.namelist()}
        change(parts);p=self.dir/'altered.pptx'
        with ZipFile(p,'w',ZIP_DEFLATED) as z:
            for n,v in parts.items():z.writestr(n,v)
        return p
    def test_json_roundtrip_and_chart_comparison(self):
        a=audit(BASE);b=json.loads(json.dumps(a));self.assertEqual(compare(b,a)['status'],'structurally_equal')
        self.assertEqual(a['slide_count'],10);self.assertTrue(any(s['charts'] for s in a['slides']))
        self.assertFalse(a['relationship_errors'])
    def test_real_slide_order_uses_relationships(self):
        def reorder(parts):
            r=E.fromstring(parts['ppt/presentation.xml']);s=r.find('p:sldIdLst',NS);a=list(s);s[:]=list(reversed(a));parts['ppt/presentation.xml']=E.tostring(r)
        b=audit(self.altered(reorder));a=audit(BASE)
        self.assertEqual(b['slides'][0]['text'],a['slides'][-1]['text'])
        self.assertNotEqual(compare(a,b)['status'],'structurally_equal')
    def test_lost_text_and_notes_are_flagged(self):
        a=audit(BASE)
        def mutate(parts):
            for n in ['ppt/slides/slide4.xml','ppt/notesSlides/notesSlide4.xml']:
                r=E.fromstring(parts[n]);t=r.find('.//a:t',NS);t.text='Changed';parts[n]=E.tostring(r)
        b=audit(self.altered(mutate));codes={x['code'] for x in compare(a,b)['findings']}
        self.assertIn('text_changed',codes);self.assertIn('notes_changed',codes)
    def test_media_and_workbook_changes(self):
        a=audit(BASE)
        def mutate(parts):
            for n in list(parts):
                if n.startswith('ppt/media/') or n.endswith('.xlsx'):parts[n]+=b'changed'
        b=audit(self.altered(mutate));codes={x['code'] for x in compare(a,b)['findings']}
        self.assertIn('media_changed',codes);self.assertIn('chart_workbook_changed',codes)
    def test_lock_detects_content_change(self):
        a=audit(BASE);b=json.loads(json.dumps(a));b['slides'][0]['content_fingerprint']='different'
        r=compare(a,b,{'slides':[{'slide_key':a['slides'][0]['slide_key'],'content':True}]})
        self.assertIn('locked_content_changed',[x['code'] for x in r['findings']])
    def test_workspace_ratio_and_no_overwrite(self):
        dest=self.dir/'task with spaces & symbols';r=self.run_cli('prepare_workspace.py',dest,'--source',ROOT/'assets/templates/xjtlu-hss-4x3.pptx');self.assertEqual(r.returncode,0,r.stderr)
        m=json.loads((dest/'planning/manifest.json').read_text());self.assertEqual(m['source_slide_size_emu']['cx'],9144000)
        sentinel=dest/'sentinel';sentinel.write_text('user work');r=self.run_cli('prepare_workspace.py',dest);self.assertNotEqual(r.returncode,0);self.assertEqual(sentinel.read_text(),'user work')
    def test_notes_export_refuses_overwrite(self):
        out=self.dir/'notes.json';r=self.run_cli('notes_export.py',BASE,out);self.assertEqual(r.returncode,0,r.stderr)
        data=json.loads(out.read_text());self.assertEqual(len(data['slides']),10)
        self.assertTrue(any(s['notes'] for s in data['slides']));self.assertNotEqual(self.run_cli('notes_export.py',BASE,out).returncode,0)
    def test_source_log_keeps_observations(self):
        out=self.dir/'sources.json'
        for note in ['my words','second observation']:
            r=self.run_cli('source_log.py',out,'--url','https://example.edu/resource','--title','Source','--note',note);self.assertEqual(r.returncode,0,r.stderr)
        d=json.loads(out.read_text());self.assertEqual([x['note'] for x in d['sources']],['my words','second observation'])
    def test_missing_relationship_is_detected(self):
        def mutate(parts):
            name=next(n for n in parts if n.startswith('ppt/media/'));del parts[name]
        self.assertTrue(audit(self.altered(mutate))['relationship_errors'])
    def test_style_lock_and_both_ratios(self):
        self.assertEqual(self.run_cli('style_guard.py').returncode,0)
        for ratio in ['4x3','16x9']:
            r=self.run_cli('style_guard.py','--pptx',ROOT/f'assets/templates/xjtlu-hss-{ratio}.pptx','--cover-slides','1,2');self.assertEqual(r.returncode,0,r.stdout+r.stderr)
    def test_plot_helper_without_matplotlib(self):
        from plot_style import apply_xjtlu_style,PALETTE,save_figure
        class Plot:rcParams={}
        apply_xjtlu_style(Plot);self.assertEqual(Plot.rcParams['text.color'],'#080746')
        class Figure:
            def savefig(self,path,**kwargs):Path(path).write_text('figure')
        files=save_figure(Figure(),self.dir/'figure');self.assertEqual(len(files),2)
        with self.assertRaises(FileExistsError):save_figure(Figure(),self.dir/'figure')
if __name__=='__main__':unittest.main(verbosity=2)
