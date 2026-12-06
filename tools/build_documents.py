from pathlib import Path
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,Table,TableStyle,Image,KeepTogether
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4,landscape
from xml.sax.saxutils import escape
from PIL import Image as PIL
import csv,re,subprocess,cairosvg
from pptx import Presentation
from pptx.util import Inches,Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
root=Path.cwd(); out=root/'submission'; evidence=root/'docs/evidence'; tmp=Path('/tmp/tsisrender');tmp.mkdir(exist_ok=True)
for name in ['wireframe-desktop','wireframe-mobile']:
 cairosvg.svg2png(url=str(root/'docs/diagrams'/f'{name}.svg'),write_to=str(tmp/f'{name}.png'))
for name,dot in {'sitemap':'digraph {graph [rankdir=TB]; node [shape=box,style="rounded,filled",fillcolor="#edf2df",fontname="DejaVu Sans"]; Home -> {Intro Experience Education Subjects Activities Projects Plans Contact Privacy Languages};}', 'use-case':'digraph {rankdir=LR; node [fontname="DejaVu Sans"]; Visitor [shape=box]; node [shape=ellipse,style=filled,fillcolor="#edf2df"]; Visitor -> {"Read intro, experience and education" "Browse learning and activities" "View projects" "Switch language" "Read plans and privacy" "Open professional contact"};}', 'components':'digraph {rankdir=LR; node [shape=box,style="rounded,filled",fillcolor="#edf2df",fontname="DejaVu Sans"]; Visitor -> HTML; InfinityFree -> {HTML CSS JS Dictionary}; HTML -> {CSS JS "GitHub and email links"}; JS -> {Dictionary "Language preference"};}'}.items():
 subprocess.run(['dot','-Tpng','-o',str(tmp/f'{name}.png')],input=dot.encode(),check=True)
for style,name in [('','DejaVu'),('-Bold','DejaVuBold')]:pdfmetrics.registerFont(TTFont(name,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+style+'.ttf'))
pdfmetrics.registerFontFamily('DejaVu',normal='DejaVu',bold='DejaVuBold',italic='DejaVu',boldItalic='DejaVuBold')
styles=getSampleStyleSheet(); ink=colors.HexColor('#20372c'); muted=colors.HexColor('#4e6057'); lime=colors.HexColor('#b7e45d')
for name,size,lead,col,font in [('Body',9,14,ink,'DejaVu'),('Small',7.4,10.4,ink,'DejaVu'),('H1x',23,29,ink,'DejaVuBold'),('H2x',13,18,ink,'DejaVuBold'),('Label',8,11,muted,'DejaVuBold'),('Cover',32,39,ink,'DejaVuBold')]: styles.add(ParagraphStyle(name,fontName=font,fontSize=size,leading=lead,textColor=col,spaceAfter=7,spaceBefore=3,allowWidows=0,allowOrphans=0))
def P(x,sty='Body'):return Paragraph(escape(str(x).replace('✅','[OK]').replace('🟡','[Review]').replace('⏳','[Pending]')),styles[sty])
def table(rows,widths=None):
 t=Table([[P(v,'Small') for v in row] for row in rows],colWidths=widths,repeatRows=1,hAlign='LEFT');t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),lime),('VALIGN',(0,0),(-1,-1),'TOP'),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#f5f2eb'),colors.white]),('LINEBELOW',(0,0),(-1,0),0.6,ink),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]));return t
def md(path, skipfirst=False):
 lines=path.read_text(encoding='utf-8').splitlines(); result=[]; i=0
 while i<len(lines):
  l=lines[i].strip();i+=1
  if not l:continue
  if l.startswith('|'):
   rr=[l];
   while i<len(lines) and lines[i].startswith('|'):rr.append(lines[i]);i+=1
   data=[[c.strip() for c in row.strip('|').split('|')] for row in rr if not re.fullmatch(r'[| :\-]+',row)]
   if data:result.append(table(data,[497/len(data[0])]*len(data[0])));result.append(Spacer(1,8))
  elif l.startswith('# '):
   if not skipfirst:result.append(P(l[2:],'H1x'))
  elif l.startswith('## '):result.append(P(l[3:],'H2x'))
  elif l.startswith('- '):result.append(P('• '+l[2:]))
  else:result.append(P(l))
 return result
def img(path,maxw=490,maxh=450):
 with PIL.open(path) as im:w,h=im.size
 ratio=min(maxw/w,maxh/h);return Image(str(path),w*ratio,h*ratio)
def footer(c,d):
 c.setFillColor(muted);c.setFont('DejaVu',8);c.drawString(49,27,'TSIS #01  /  HOSTED SITE / STUDENT-REPORTED CHECKS  /  06 DEC 2026');c.drawRightString(A4[0]-49,27,str(d.page));c.setStrokeColor(colors.HexColor('#d7dbd1'));c.line(49,40,A4[0]-49,40)
def build(name,flow):SimpleDocTemplate(str(out/name),pagesize=A4,leftMargin=49,rightMargin=49,topMargin=45,bottomMargin=50,title=name,author='TSIS development').build(flow,onFirstPage=footer,onLaterPages=footer)
flow=[Spacer(1,55),P('SOFTWARE ENGINEERING / TSIS #01','Label'),P('Personal portfolio\nEngineering report','Cover'),P('Shirzad Noor Mohammad | 24B032221 | KBTU','H2x'),P('6 December 2026 • Hosted release documentation','Label'),Spacer(1,18),P('A three-language static portfolio with traceable requirements, privacy-aware design, two implementation iterations and local browser evidence.'),P('Status: 20 local Chromium checks passed; 9 hosted checks and positive independent feedback were confirmed by the student. Teacher checkpoints, full translation review and separate AI-agent verification are unconfirmed.'),Spacer(1,18),img(evidence/'mobile-kk.png',240,370),PageBreak()]
for k in ['01_requirements','02_content_privacy','03_design','04_testing','05_ai_review','06_deployment','07_reflection','08_checkpoints']:
 flow.extend(md(root/'docs'/f'{k}.md'))
 if k=='03_design':
  for name in ['sitemap','use-case','components','wireframe-desktop','wireframe-mobile']:
   flow += [P(name.replace('-',' ').title(),'H2x'),img(tmp/f'{name}.png',490,380),Spacer(1,8)]
 flow.append(PageBreak())
flow += [P('Requirements traceability','H1x'),P('Working source: docs/requirements.csv. IDs and text preserved.')]
rr=list(csv.reader((root/'docs/requirements.csv').open()));flow += [table(rr,[52,35,54,254,53,49]),PageBreak(),P('Executed local and hosted checks','H1x'),P('Working source: docs/tests.csv. T-01–T-20 are local assertions; T-21–T-29 are student-reported hosted checks.')]
rows=list(csv.DictReader((root/'docs/tests.csv').open()));flow += [table([['Test / AC','Category','Steps and expected result','Actual / result','Evidence / fix']]+[[r['test_id']+' / '+(r['ac_id'] or '—'),r['category'],r['steps']+' | '+r['expected'],r['actual']+' / '+r['result'],r['evidence']+(' | '+r['fix'] if r['fix'] else '')] for r in rows],[57,65,190,61,124]),PageBreak(),P('Local browser evidence','H1x'),P('Screenshots from actual in-memory Chromium renders; not production hosting.')]
with PIL.open(evidence/'desktop-en.png') as im:im.crop((0,0,im.width,min(im.height,900))).save(tmp/'desktop.png')
flow += [P('Desktop / English','H2x'),img(tmp/'desktop.png',490,250),P('Mobile / English, Kazakh and Russian','H2x')]
flow += [Table([[img(evidence/f'mobile-{c}.png',157,280) for c in ['en','kk','ru']]],colWidths=[165]*3)]
flow += [PageBreak(),P('Footer privacy dialog / mobile','H1x'),img(evidence/'privacy-mobile.png',250,520)]
flow += [PageBreak(),P('Hosted website evidence','H1x'),P('Student-supplied screenshots: desktop EN, KK and RU; 440 px mobile emulator. Address bar and privacy dialog not visible. Public HTTPS and all nine hosted checks confirmed by student.')]
for i,c in enumerate(['en','kk','ru','mobile-440']):
 if i==2:flow.append(PageBreak())
 flow += [P(c.upper(),'H2x'),img(evidence/f'live-{c}.png',490,300 if c!='mobile-440' else 350),Spacer(1,8)]
build('01_Report.pdf',flow)
flow=[P('AI workflow evidence','H1x'),P('Shirzad Noor Mohammad | 24B032221 | ChatGPT GPT-6.2','Label'),P('Seven actual conversation turns, transcribed from user-visible answers; UI cards and historical download links represented by visible labels. Original screenshot prompts are noted where applicable. No hidden reasoning or fabricated exchanges are included. The planning exchange shown is a later scope confirmation; initial baseline and first output are separately preserved. Structural refactoring and separate agent review are not claimed.')]
for p in sorted((root/'ai').glob('exchange-*.md')):flow+=md(p);flow.append(Spacer(1,10))
flow += [P('Actual review and evaluation','H1x')]+md(root/'docs/05_ai_review.md',True)
build('03_AI_Evidence.pdf',flow)
# Presentation
prs=Presentation();prs.slide_width=Inches(13.333);prs.slide_height=Inches(7.5)
BG=RGBColor(245,242,235);INK=RGBColor(32,55,44);MUT=RGBColor(78,96,87);ACC=RGBColor(183,228,93)
def slide(title,sub=''):
 s=prs.slides.add_slide(prs.slide_layouts[6]);s.background.fill.solid();s.background.fill.fore_color.rgb=BG
 shape=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(.5),Inches(.48),Inches(.14),Inches(.52));shape.fill.solid();shape.fill.fore_color.rgb=ACC;shape.line.fill.background()
 tx(s,title,.8,.43,11.9,.78,30,True);tx(s,sub,.8,1.19,11.8,.45,14,False,MUT);tx(s,'TSIS #01  •  HOSTED SITE / STUDENT-REPORTED CHECKS',.8,7.04,10,.26,10,False,MUT);tx(s,str(len(prs.slides)),12.1,7.04,.4,.26,10,False,MUT);return s
def tx(s,text,x,y,w,h,size=22,bold=False,col=INK):
 f=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)).text_frame;f.word_wrap=True;f.margin_left=0;f.margin_right=0
 for i,line in enumerate(text.split('\n')):
  p=f.paragraphs[0] if i==0 else f.add_paragraph();p.text=line;p.font.name='Aptos';p.font.size=Pt(size);p.font.bold=bold;p.font.color.rgb=col;p.space_after=Pt(10)
 return f
def panel(s,x,y,w,h,title,body):
 sh=s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,Inches(x),Inches(y),Inches(w),Inches(h));sh.fill.solid();sh.fill.fore_color.rgb=RGBColor(252,251,246);sh.line.color.rgb=RGBColor(215,219,209);tx(s,title,x+.22,y+.22,w-.44,.5,22,True);tx(s,body,x+.22,y+.85,w-.44,h-.98,17)
s=slide('Personal portfolio','Shirzad Noor Mohammad  /  24B032221  /  KBTU Information Systems');tx(s,'Technology.\nDesign.\nPeople.',.8,2.05,6.3,3.4,47,True);s.shapes.add_picture(str(tmp/'desktop.png'),Inches(6.7),Inches(2.05),width=Inches(5.8));tx(s,'ChatGPT-assisted development | 6 December 2026',.8,6.22,11,.5,15,False,MUT)
s=slide('Requirements and scope','A personal website built as a traceable engineering project.');panel(s,.8,1.85,3.8,4.5,'9 FR / 8 NFR','8 required markers + professional experience\n3 complete language versions\nResponsive and accessible\nNo login or visitor data collection');panel(s,4.8,1.85,3.8,4.5,'7 user stories','Given / When / Then criteria\nTwo iterations\nCSV requirement traceability\nOriginal design');panel(s,8.8,1.85,3.7,4.5,'Audience','University peers\nPotential employers\nProject collaborators\nPublic portfolio')
s=slide('Architecture and design','Static HTML, CSS and JavaScript; no external dependencies.');s.shapes.add_picture(str(tmp/'components.png'),Inches(1.76),Inches(1.9),width=Inches(9.8));tx(s,'Trade-offs: single-page navigation; JS required for full translations; no contact form or authentication.',.8,6.0,11.7,.65,16)
s=slide('Three-language experience','English / Kazakh / Russian — student-supplied hosted screenshots.');
for i,c in enumerate(['en','kk','ru']):
 x=.8+i*4.2;s.shapes.add_picture(str(evidence/f'live-{c}.png'),Inches(x),Inches(2.1),width=Inches(3.9));tx(s,c.upper(),x,4.6,2.2,.3,13,True)
tx(s,'Three localized homepages; mobile emulator evidence is also included in the report.',.8,5.45,11.6,.8,20)
s=slide('Testing and iteration','Real in-memory Chromium checks; not a production website test.');panel(s,.8,1.85,5.65,4.65,'Iteration 1: 15 / 17','Missing section links detected.\nKeyboard test started from stale focus.\nEnglish-only decorative caption and privacy wording reviewed.');panel(s,6.65,1.85,5.85,4.65,'Latest: 20 / 20','Career and email update retested.\nPrivacy dialog works in three languages.\nMonogram number removed; third year verified.\nStorage simulated; external links not fetched.')
s=slide('AI review and security','Review decisions made in the same ChatGPT implementation session.');panel(s,.8,1.85,5.65,4.65,'Review decisions','3 accepted: navigation, caption, privacy.\n1 corrected: keyboard-test interpretation.\n1 rejected: optional login.');panel(s,6.65,1.85,5.85,4.65,'Risk controls','Text rendering, no HTML injection.\nNo credentials or visitor forms.\nLocal preference only. Approved email contact.\nNo third-party assets.')
s=slide('Launch and reflection','6 December 2026 / InfinityFree free hosting');panel(s,.8,1.85,5.65,4.65,'Hosted verification','9 / 9 checks reported by student.\nFriend liked the site; no issues reported.\n4 screenshots: EN, KK, RU and mobile emulator.\nPublic GitHub with nine development commits.');panel(s,6.65,1.85,5.85,4.65,'Next improvement','Test additional browsers and physical devices.\nReview translations more deeply.\nTeacher checkpoints not confirmed.\nFinal tag and Microsoft Forms still to complete.')
tx(s,'https://noorshirzad.infinityfree.me',.8,6.55,11,.35,14,True)
prs.save(out/'05_presentation.pptx')
