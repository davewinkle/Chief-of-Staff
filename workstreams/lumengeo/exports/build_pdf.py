import json,sys,base64,re,io,pypdf
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, Color
from pypdf.generic import RectangleObject
from pypdf.annotations import Link

src, out = sys.argv[1], sys.argv[2]
if src.lower().endswith('.pdf'):
    full=pypdf.PdfReader(src)
else:
    d=json.load(open(src)); data=json.loads(d[1]['text'])['data']
    b=[v for v in data.values() if isinstance(v,str) and len(v)>100000][0]
    full=pypdf.PdfReader(io.BytesIO(base64.b64decode(re.sub(r'^data:[^,]*,','',b))))
cut=next(i for i,p in enumerate(full.pages) if (p.extract_text() or '').lstrip().startswith('Follow Up Items'))
body=full.pages[:cut]; N=len(body); TOT=len(full.pages)

groups=[("The opportunity",["Executive summary","Near-term US plan (Dec 21)","Case studies","Market & TAM","Drivers & scenarios","Competitors"]),
        ("The strategy",["Ideal Customer Profile (ICP)","Where to play & win","GTM strategy","Messaging","Channels & cycles"]),
        ("Execution",["Plan & roadmap","Pricing & economics","Owner ROI case","Certifications & policy","Budget & forecast","KPIs & dashboard","Target accounts","Risks & scenarios"]),
        ("Reference",["Sources"])]
names=[n for g in groups for n in g[1]]
start={}
for i,p in enumerate(body):
    f=(p.extract_text() or '').split('\n')[0].strip()
    if f in names and f not in start: start[f]=i+1
missing=[n for n in names if n not in start]; assert not missing, missing

F='/usr/share/fonts/truetype/crosextra/'
for n,f in [('Serif','Caladea-Regular'),('SerifB','Caladea-Bold'),('Sans','Carlito-Regular'),('SansB','Carlito-Bold'),('SansI','Carlito-Italic')]:
    pdfmetrics.registerFont(TTFont(n,F+f+'.ttf'))
navy=HexColor('#1F3A5F'); gold=HexColor('#D99A00'); ink=HexColor('#1C1C1C'); grey=HexColor('#6B6B6B'); light=HexColor('#EEF2F7')
W,H=612,792
buf=io.BytesIO(); c=canvas.Canvas(buf,pagesize=(W,H))
# cover
c.setFillColor(navy); c.rect(0,H-330,W,330,stroke=0,fill=1)
c.setFillColor(gold); c.rect(0,H-336,W,6,stroke=0,fill=1)
c.setFillColor(HexColor('#FFFFFF')); c.setFont('SansB',11); c.drawString(60,H-90,'WORKING DRAFT  ·  CONFIDENTIAL')
c.setFont('SerifB',40); c.drawString(60,H-200,'LumenGeo'); c.drawString(60,H-246,'US Go-To-Market Strategy')
c.setFont('Sans',15); c.setFillColor(HexColor('#D6E0EC')); c.drawString(60,H-290,'Bringing building-integrated solar to the US commercial market')
y=H-420
def block(label,lines):
    global y
    c.setFillColor(grey); c.setFont('SansB',10); c.drawString(60,y,label.upper()); y-=20
    c.setFillColor(ink)
    for i,l in enumerate(lines):
        c.setFont('Serif' if i==0 else 'Sans',16 if i==0 else 12); c.drawString(60,y,l); y-=18 if i==0 else 16
    y-=22
block('Prepared for',['Leandre Adifon','CEO, LumenGeo'])
block('Prepared by',['David Winkle','Founder and Principal Advisor, Precision Growth Advisors'])
block('Date',['December 22, 2026'])
c.setStrokeColor(HexColor('#D9D9D9')); c.line(60,92,W-60,92)
c.setFillColor(grey); c.setFont('SansI',10)
c.drawString(60,74,'Figures marked TBD or (?) are estimates or open questions to confirm with LumenGeo.')
c.showPage()
# TOC
c.setFillColor(navy); c.rect(0,H-14,W,14,stroke=0,fill=1)
c.setFillColor(ink); c.setFont('SerifB',30); c.drawString(60,H-90,'Contents')
c.setFillColor(gold); c.rect(60,H-104,48,3,stroke=0,fill=1)
y=H-150; links=[]
for g,items in groups:
    c.setFillColor(navy); c.setFont('SansB',10.5); c.drawString(60,y,g.upper()); y-=22
    for n in items:
        pg=str(start[n]+2); c.setFillColor(ink); c.setFont('Sans',13); c.drawString(76,y,n)
        tw=pdfmetrics.stringWidth(n,'Sans',13); pw=pdfmetrics.stringWidth(pg,'Sans',13)
        c.setFillColor(HexColor('#B5B5B5')); c.setFont('Sans',13)
        dx=76+tw+8
        while dx < W-60-pw-8: c.drawString(dx,y,'.'); dx+=6
        c.setFillColor(ink); c.drawRightString(W-60,y,pg)
        links.append((n,start[n],(70,y-5,W-56,y+14))); y-=21
    y-=12
c.showPage(); c.save()
front=pypdf.PdfReader(io.BytesIO(buf.getvalue()))
# footers: white out the exporter's tiny footer, draw a clear one on every page but the cover
TOTAL=2+N
def footer(num, blank_old):
    ob=io.BytesIO(); oc=canvas.Canvas(ob,pagesize=(W,H))
    if blank_old:
        oc.setFillColorRGB(1,1,1); oc.rect(510,9,70,18,stroke=0,fill=1)
    oc.setStrokeColor(HexColor('#D9D9D9')); oc.setLineWidth(0.6); oc.line(48,40,W-48,40)
    oc.setFillColor(grey); oc.setFont('Sans',9)
    oc.drawString(48,26,'LumenGeo US Go-To-Market Strategy  ·  Working draft  ·  December 22, 2026')
    oc.drawRightString(W-48,26,f'Page {num} of {TOTAL}'); oc.save()
    return pypdf.PdfReader(io.BytesIO(ob.getvalue())).pages[0]
w=pypdf.PdfWriter()
for i,p in enumerate(front.pages):
    if i>0: p.merge_page(footer(i+1,False))
    w.add_page(p)
for i,p in enumerate(body):
    p.merge_page(footer(i+3,True)); w.add_page(p)
off=len(front.pages)
for n,pg,rect in links:
    w.add_annotation(page_number=1, annotation=Link(rect=rect, target_page_index=off+pg-1))
w.add_outline_item('Cover',0); w.add_outline_item('Contents',1)
for n in names: w.add_outline_item(n, off+start[n]-1)
w.add_metadata({'/Title':'LumenGeo US Go-To-Market Strategy','/Author':'Precision Growth Advisors'})
w.write(out); print('pages',len(w.pages),'body',N,'starts',start)
