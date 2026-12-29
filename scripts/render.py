"""Typeset one trusted local lesson.json as a single PDF and optional PNG."""
import argparse, json, re, shutil, subprocess
from pathlib import Path
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

FONTS = Path(__file__).resolve().parents[1]/'assets'/'fonts'
NAVY, INK = '#0a205c','#141b25'
# face, size, baseline spacing, colour
TYPE = {
 'title':('R',100,108,NAVY),'long':('R',76,82,NAVY),
 'lead':('I',41,46,NAVY),'subtitle':('R',32,38,NAVY),
 'head':('B',32,38,NAVY),'label':('B',23,29,NAVY),
 'body':('R',23,29,INK),'caption':('I',19,24,INK),
 'note':('Hand',30,34,'#184985'),'band':('B',21,26,'#ffffff'),
 'cap':('R',112,115,NAVY),'wide':('R',74,78,NAVY),
 'boxed':('R',86,89,'#ffffff'),'boxwide':('R',52,55,'#ffffff')
}

def render(src,output):
    for name,face in zip(('R','B','I','BI'),('Regular','Bold','Italic','BoldItalic')):
        fm.registerFont(TTFont(name,str(FONTS/f'LiberationSerif-{face}.ttf')))
    fm.registerFont(TTFont('Hand',str(FONTS/'Caveat_400Regular.ttf')))
    fm.registerFontFamily('R',normal='R',bold='B',italic='I',boldItalic='BI')
    lesson=json.loads(src.read_text(encoding='utf8'))
    c=Canvas(str(output),pagesize=(595.28,841.89),invariant=1,initialFontName="R")
    c.setTitle(lesson['title'])
    c.scale(595.28/1000,841.89/1414)
    c.setFillColor(HexColor('#e3f3fe'))
    c.rect(0,0,1000,1414,stroke=0,fill=1)
    used=[]
    for i,b in enumerate(lesson['blocks']):
        x,y,w,h=b['box']
        if min(x,y)<0 or min(w,h)<=0 or x+w>1000 or y+h>1414:
            raise ValueError(f'Outside page: {i}')
        bottom=1414-y-h
        c.saveState()
        kind=b['kind']
        if kind=='rect':
            if b.get('fill'): c.setFillColor(HexColor(b['fill']))
            if b.get('stroke'): c.setStrokeColor(HexColor(b['stroke']))
            c.setLineWidth(b.get('line',1))
            c.rect(x,bottom,w,h,fill=int(bool(b.get('fill'))),stroke=int(bool(b.get('stroke'))))
        elif kind=='art':
            path=(src.parent/b['file']).resolve()
            if src.parent.resolve() not in path.parents: raise ValueError('Use local art')
            clip=c.beginPath()
            clip.rect(x,bottom,w,h)
            c.clipPath(clip,stroke=0)
            dx,dy,iw,ih=b.get('view',[0,0,w,h])
            c.drawImage(str(path),x+dx,1414-y-dy-ih,iw,ih,mask='auto',preserveAspectRatio=True)
        else:
            face,size,leading,color=TYPE[kind]
            text=b['text']
            plain=re.sub('<[^>]*>','',text)
            missing={v for v in plain if ord(v) not in fm.getFont(face).face.charWidths and not v.isspace()}
            if missing: raise ValueError(f'Unsupported script or glyph: {missing}')
            if re.search(r'<(?!/?(?:b|i|br|yellow|rose)\b)',text): raise ValueError('Unsupported markup')
            for tag,shade in [('yellow','#fff18e'),('rose','#ffc2d6')]:
                text=text.replace('<'+tag+'>',f'<span backColor="{shade}">').replace('</'+tag+'>','</span>')
            s=ParagraphStyle(kind,fontName=face,fontSize=size,leading=leading,textColor=HexColor(color),alignment={'left':0,'center':1,'right':2}[b.get('align','left')],splitLongWords=0)
            p=Paragraph(text,s)
            _,height=p.wrap(w,h)
            if height>h+.01 or p.minWidth()>w+.01: raise ValueError(f'Overflow in block {i}: {plain[:30]} needs {height} high')
            for ox,oy,ow,oh in used:
                if x<ox+ow and ox<x+w and y<oy+oh and oy<y+height: raise ValueError(f'Text collision in block {i}')
            used.append((x,y,w,height))
            if b.get('gold') and kind in ('cap','wide'):
                if len(text)!=1: raise ValueError('Ornate cap must be one letter')
                c.setFillColor(HexColor(NAVY))
                c.setStrokeColor(HexColor('#c3a56a'))
                c.setLineWidth(1.5)
                obj=c.beginText(x,1414-y-size)
                obj.setFont(face,size)
                obj.setTextRenderMode(2)
                obj.textOut(text)
                c.drawText(obj)
            else:
                p.drawOn(c,x,1414-y-height)
        c.restoreState()
    c.showPage()
    c.save()

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('source',type=Path)
    cli.add_argument('output',type=Path)
    cli.add_argument('--png',action='store_true')
    a=cli.parse_args()
    if a.output.suffix!='.pdf' or a.source.resolve()==a.output.resolve(): cli.error('Choose a separate PDF output')
    render(a.source,a.output)
    if a.png:
        if not shutil.which('pdftoppm'): cli.error('PDF saved. Install Poppler for PNG export.')
        subprocess.run(['pdftoppm','-scale-to','2828','-singlefile','-png',str(a.output),str(a.output.with_suffix(''))],check=True)
