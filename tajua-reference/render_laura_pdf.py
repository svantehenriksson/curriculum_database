#!/usr/bin/env python3
"""Independent visual proof of the Laura spread from the generated pupil HTML.
Not the HTML/CSS print engine. Requires ReportLab, lxml and Inkscape. Uses bundled Lato.
SVGs remain vector in the final PDF (placed using PyMuPDF).
"""
from pathlib import Path
import tempfile, subprocess, re
from xml.sax.saxutils import escape
from lxml import html
import fitz
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'output'
fontdir=ROOT/'assets/fonts'
pdfmetrics.registerFont(TTFont('Tajua',str(fontdir/'Lato_400Regular.ttf')))
pdfmetrics.registerFont(TTFont('Tajua-Bold',str(fontdir/'Lato_700Bold.ttf')))
pdfmetrics.registerFontFamily('Tajua',normal='Tajua',bold='Tajua-Bold')
W,H=420*mm,297*mm
burg=HexColor('#620d3c'); ink=HexColor('#222126'); rule=HexColor('#d9d4d7')
width=185*mm; xleft=12*mm; xright=223*mm
base=ParagraphStyle('body',fontName='Tajua',fontSize=11.5,leading=14.5,textColor=ink)
bold=ParagraphStyle('bold',parent=base,fontName='Tajua-Bold',fontSize=12,leading=14.5)
small=ParagraphStyle('small',parent=base,fontSize=10.4,leading=12.8)
boxhead=ParagraphStyle('boxhead',parent=bold,textColor=burg)
vector_placements=[]
temp=tempfile.TemporaryDirectory()
C=canvas.Canvas(str(Path(temp.name)/'base.pdf'),pagesize=(W,H))
C.setTitle('TAJUA! — Kolmio | Layout proof')
def text_markup(el):
    if el.tag=='math':
        mt=el.xpath('.//mrow')
        return escape(mt[0].text_content() if mt else el.text_content().split('\\')[0])
    if el.tag in ('annotation','figcaption'): return ''
    t=escape(el.text or '')
    for ch in el:
        t+=text_markup(ch)+escape(ch.tail or '')
    if el.tag=='strong': return '<b>'+t+'</b>'
    return t
def para(s,x,y,w,style=base):
    q=Paragraph(s,style); _,h=q.wrap(w,H)
    q.drawOn(C,x,H-y-h)
    return y+h
def image_el(el,x,y,w,maxh=None):
    f=(OUT/el.get('src')).resolve()
    if f.suffix=='.svg':
        pdf=Path(temp.name)/(f.stem+'.pdf')
        subprocess.run(['inkscape',str(f),'--export-type=pdf',f'--export-filename={pdf}'],check=True,capture_output=True)
        with fitz.open(pdf) as d: ratio=d[0].rect.width/d[0].rect.height
        h=w/ratio
        if maxh and h>maxh: h=maxh; w=h*ratio
        vector_placements.append((pdf,fitz.Rect(x,y,x+w,y+h)))
    else:
        ir=ImageReader(str(f)); iw,ih=ir.getSize(); h=w*ih/iw
        if maxh and h>maxh: h=maxh;w=h*iw/ih
        C.drawImage(ir,x,H-y-h,w,h,mask='auto')
    return y+h
def heading(title,x,y):
    C.setFont('Tajua-Bold',22);C.setFillColor(burg)
    C.drawString(x,H-y-22,title)
    C.setStrokeColor(burg);C.setLineWidth(.6)
    C.line(x,H-y-30,x+100*mm,H-y-30)
    return y+42
def draw_box(el,x,y,w):
    if 'formula' in el.get('class','').split():
        C.setFillColor(HexColor('#f1f5f6'));C.roundRect(x,H-y-42,w,42,5,fill=1,stroke=0)
        label=el.xpath('.//*[@class="formula-label"]')[0].text_content()
        C.setFillColor(HexColor('#676568')); C.setFont('Tajua',10.5);C.drawString(x+10,H-y-24,label)
        math=el.xpath('.//math')[0]; eq=text_markup(math).replace('⋅',' · ').replace('=',' = ')
        eq=re.sub(r'16m','16 m',eq)
        C.setFillColor(burg);C.setFont('Tajua-Bold',17);C.drawRightString(x+w-13,H-y-26,eq)
        return y+42
    title=el.xpath('.//*[@class="box-title"]')[0].text_content()
    ps=el.xpath('./p')
    q=Paragraph(' '.join(text_markup(p) for p in ps),small)
    _,h=q.wrap(w-18,H)
    total=10+15+h+9
    C.setFillColor(HexColor('#f5f1ee'));C.roundRect(x,H-y-total,w,total,5,fill=1,stroke=0)
    yy=para(escape(title),x+9,y+8,w-18,boxhead)
    para(' '.join(text_markup(p) for p in ps),x+9,yy+1,w-18,small)
    return y+total
doc=html.parse(str(OUT/'demo-spreads.html'))
spread=doc.xpath('//section[@class="spread"]')[-1]
left,right=list(spread)
C.setStrokeColor(rule);C.setLineWidth(.4);C.line(W/2,11*mm,W/2,H-11*mm)
y=heading(left[0].text_content(),xleft,11*mm)
for el in list(left)[1:]:
    cls=el.get('class','')
    if cls=='folio':continue
    if el.tag=='p':y=para(text_markup(el),xleft,y,width)+5
    elif cls=='figure-row':
        imgs=el.xpath('.//img');gap=3*mm;ww=(width-gap)/2
        y=max(image_el(im,xleft+i*(ww+gap),y,ww) for i,im in enumerate(imgs))+9
    elif el.tag=='figure':
        im=el.xpath('.//img')[0];ww=width*.84
        y=image_el(im,xleft+(width-ww)/2,y,ww)+6
    elif cls in ('formula','definition'):y=draw_box(el,xleft,y,width)+7
left_end=y
y=heading(right[0].text_content(),xright,11*mm)
exs=right.xpath('./div[@class="exercise"]')
for i,el in enumerate(exs,1):
    if i>1:
        C.setStrokeColor(rule);C.setLineWidth(.5);C.line(xright,H-y,xright+width,H-y);y+=15
    C.setFillColor(burg);C.setFont('Tajua-Bold',11.5);C.drawString(xright,H-y-11,f'{i}.')
    x=xright+7*mm; w=width-7*mm
    for ch in el:
        if ch.tag=='h3': y=para(text_markup(ch),x,y,w,bold)+4
        elif ch.tag=='p':y=para(text_markup(ch),x,y,w)+4
        elif ch.tag=='figure':y=image_el(ch.xpath('.//img')[0],x,y,w)+5
        elif ch.tag=='ol':
            for j,li in enumerate(ch.xpath('./li')):
                y=para(chr(97+j)+') '+text_markup(li).strip(),x,y,w)+7
    y+=15
right_end=y
for n,x,align in [(10,xleft,'left'),(11,xright+width,'right')]:
    C.setFillColor(burg);C.setFont('Tajua',9)
    (C.drawString if align=='left' else C.drawRightString)(x,7*mm,str(n))
assert max(left_end,right_end)<H-14*mm,(left_end,right_end,H)
C.showPage();C.save()
d=fitz.open(Path(temp.name)/'base.pdf')
for pdf,rect in vector_placements:
    with fitz.open(pdf) as vector: d[0].show_pdf_page(rect,vector,0)
d.save(OUT/'laura-layout-proof.pdf',garbage=4,deflate=True)
print('Proof content bottom positions (mm):',round(left_end/mm,1),round(right_end/mm,1),'of',H/mm)
d.close()
