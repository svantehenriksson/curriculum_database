#!/usr/bin/env python3
"""Minimal reference renderer, NOT a production publishing engine.
Requires Python 3, PyYAML, lxml, Pandoc 3.x; optional Chromium for PDF.
Run from any directory: python render_demo.py [--pdf]
"""
from pathlib import Path
import argparse, subprocess, json, html, re, shutil
import yaml
from lxml import html as lx
ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)
manifest = yaml.safe_load((ROOT/'manifest.yaml').read_text())
theme = yaml.safe_load((ROOT/manifest['theme']).read_text())

def run(args, source=None):
    return subprocess.run(args, input=source, text=True, capture_output=True, check=True).stdout

def preprocess(source):
    # Two author-friendly typed line conventions. They are whole lines only;
    # normal Markdown links with other labels are unaffected.
    return re.sub(r'^\[(caption|check): (.+)\]$', r'::: {.\1}\n\2\n:::', source, flags=re.M)

def walk(node):
    if isinstance(node, dict):
        yield node
        for v in node.values(): yield from walk(v)
    elif isinstance(node, list):
        for v in node: yield from walk(v)

def remove_solutions(node):
    if isinstance(node, list):
        return [remove_solutions(x) for x in node if not (
            isinstance(x,dict) and x.get('t')=='Div' and 'solution' in x['c'][0][1])]
    if isinstance(node,dict):
        return {k:remove_solutions(v) for k,v in node.items()}
    return node

def ast_html(ast):
    return run(['pandoc','-f','json','-t','html5','--mathml','--wrap=none'],json.dumps(ast,ensure_ascii=False))

def tag(cls,text):
    e=lx.Element('div',{'class':cls}); e.text=text; return e

def layout_html(fragment, page_no):
    root=lx.fragment_fromstring(fragment,create_parent='div')
    pages=list(root)
    assert len(pages)==2 and all('page' in el.get('class','').split() for el in pages)
    assert 'theory' in pages[0].get('class','').split()
    assert 'practice' in pages[1].get('class','').split()
    for page in pages:
        for el in page.iter('div'):
            classes=el.get('class','').split()
            if 'formula' in classes:
                label=el.attrib.pop('data-label',el.attrib.pop('label',''))
                unit=el.attrib.pop('data-unit',el.attrib.pop('unit',''))
                expr=lx.Element('div',{'class':'formula-expression'})
                for child in list(el): expr.append(child)
                el.append(tag('formula-label',label))
                el.append(expr)
                el.append(tag('formula-unit',unit))
            elif any(x in classes for x in ('example','definition','note')):
                title=el.attrib.pop('data-title',el.attrib.pop('title',''))
                if title: el.insert(0,tag('box-title',title))
        page.set('id',f'page-{page_no}'); page.append(tag('folio',str(page_no))); page_no+=1
    return '<section class="spread">'+''.join(lx.tostring(el,encoding='unicode',method='html') for el in root)+'</section>'

def tokens():
    pairs={}
    for section,data in theme.items():
        for key,value in data.items():
            name=key.replace('_','-')
            if section=='page' and key in ('width','height'): name='page-'+name
            pairs[name]=value
    return ':root{'+''.join(f'--{k}:{v};' for k,v in pairs.items())+'}'

def document(body,title,css):
    return '<!doctype html><html lang="fi"><head><meta charset="utf-8"><title>'+html.escape(title)+'</title><style>'+css+'</style></head><body>'+body+'</body></html>'

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--pdf',action='store_true')
    args=parser.parse_args()
    pages=[]; solutions=[]; number=manifest['start_page']; all_exercise_ids=set()
    for name in manifest['spreads']:
        f=ROOT/name
        ast=json.loads(run(['pandoc','-f','markdown+fenced_divs+tex_math_dollars+yaml_metadata_block','-t','json'],preprocess(f.read_text())))
        # Validate important invariants before exposing pupil pages.
        exercises=[n for n in walk(ast['blocks']) if n.get('t')=='Div' and 'exercise' in n['c'][0][1]]
        ids=[n['c'][0][0] for n in exercises]
        assert all(ids) and len(ids)==len(set(ids)) and not all_exercise_ids.intersection(ids), f'Duplicate/missing exercise IDs: {f}'
        all_exercise_ids.update(ids)
        answers=[]
        for i,exercise in enumerate(exercises,1):
            blocks=[n for n in walk(exercise) if n.get('t')=='Div' and 'solution' in n['c'][0][1]]
            assert len(blocks)==1, f'Solution missing or duplicated: {f}, {i}'
            mini={**ast,'blocks':blocks[0]['c'][1]}
            answers.append(f'<h3>{i}. ({html.escape(exercise["c"][0][0])})</h3>'+ast_html(mini))
        solutions.append(f'<h1>{html.escape(f.stem)}</h1>'+''.join(answers))
        pupil=remove_solutions(ast)
        assert not any(n.get('t')=='Div' and 'solution' in n['c'][0][1] for n in walk(pupil))
        for n in walk(pupil):
            if n.get('t')=='Image':
                path=n['c'][2][0]
                assert (f.parent/path).is_file(), f'Missing image {path}'
        pages.append(layout_html(ast_html(pupil),number))
        number+=2
    css=tokens()+(ROOT/'templates/spread.css').read_text()
    preview=OUT/'demo-spreads.html'
    preview.write_text(document(''.join(pages),manifest['title'],css))
    (OUT/'solutions.html').write_text(document(''.join(solutions),'Malliratkaisut',tokens()+'body{font-family:var(--body-family);max-width:180mm;margin:15mm auto;}h1{color:var(--burgundy)}'))
    if args.pdf:
        chromium=shutil.which('chromium') or shutil.which('google-chrome')
        if not chromium: raise SystemExit('Chromium not found; open HTML and print to PDF manually.')
        subprocess.run([chromium,'--headless','--no-sandbox','--disable-dev-shm-usage','--no-pdf-header-footer',f'--print-to-pdf={OUT/"demo-spreads.pdf"}',preview.as_uri()],check=True)
    print(f'{len(pages)} spreads, {len(pages)*2} pages. HTML: {preview}')
if __name__=='__main__':main()
