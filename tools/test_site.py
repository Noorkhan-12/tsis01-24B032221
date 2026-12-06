"""Real local browser verification; writes CSV and screenshots. No hosted claims."""
import csv, pathlib, threading, http.server, functools, shutil, os
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parents[1]; E=ROOT/'docs/evidence'; E.mkdir(exist_ok=True)
# Browser policy blocks local-file and loopback navigation in this environment.
# Test source in a real Chromium DOM using an inline snapshot; storage is simulated.
html=(ROOT/'src/index.html').read_text(encoding='utf-8')
html=html.replace('<link rel="stylesheet" href="style.css">','<style>'+ (ROOT/'src/style.css').read_text()+'</style>')
for name in ['content.js','app.js']:
 html=html.replace(f'<script defer src="{name}"></script>','')
js='\n'.join((ROOT/'src'/name).read_text() for name in ['content.js','app.js'])
rows=[]
def load(page, stored=None, blocked=False):
 page.set_content(html)
 page.evaluate("""({stored,blocked}) => { const values=new Map(stored ? [['portfolio-language',stored]] : []); Object.defineProperty(window,'localStorage',{configurable:true,get(){if(blocked)throw Error('blocked');return {getItem:k=>values.get(k),setItem:(k,v)=>values.set(k,v)};}}); }""", {'stored':stored,'blocked':blocked})
 page.add_script_tag(content='(()=>{'+js+'})()')
def record(id,ac,cat,steps,expected,fn,evidence='docs/evidence/local-test-log.txt'):
 try: actual=fn(); ok=bool(actual); result='PASS' if ok else 'FAIL'; actual=str(actual)
 except Exception as e: result='FAIL';actual=str(e).splitlines()[0]
 rows.append([id,ac,cat,steps,expected,actual,result,'2026-12-06',evidence,'']); print(id,result,actual)
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium') or None,headless=True,args=['--no-sandbox']); page=browser.new_page(viewport={'width':1440,'height':900}); errors=[]; failed=[]; page.on('pageerror',lambda e:errors.append(str(e)));page.on('requestfailed',lambda r:failed.append(r.url));load(page)
 def lang(code):
  page.get_by_test_id('lang-'+code).click(); return page.evaluate("document.documentElement.lang") == code and page.get_by_test_id('lang-'+code).get_attribute('aria-pressed')=='true' and bool(page.title()) and page.locator('[data-section]').count()==8 and page.locator('.tile').count()==15 and page.locator('#education h2').inner_text()=={'en':'Education','kk':'Білім','ru':'Образование'}[code] and page.locator('#experienceCards .tile').count()==2 and page.locator('#experience h2').inner_text()=={'en':'Professional experience','kk':'Кәсіби тәжірибе','ru':'Профессиональный опыт'}[code] and page.locator('meta[name=description]').get_attribute('content') != ''
 for i,code in enumerate(['en','kk','ru'],1):
  record(f'T-{i:02}','AC-01','language',f'Click {code} and inspect html lang, title, selected state and cards','All markers and localized cards present',lambda code=code:lang(code))
 record('T-04','AC-02','content','Inspect education, experience and subjects','2 education, 2 experience and 6 subject cards',lambda:page.locator('#experienceCards .tile').count()==2 and page.locator('#educationCards .tile').count()==2 and page.locator('#subjectCards .tile').count()==6)
 record('T-05','AC-03','content','Click activities and inspect cards','Activities anchor and 3 cards',lambda: (page.locator('nav a[href="#activities"]').click() or page.evaluate('location.hash')=='#activities') and page.locator('#activityCards .tile').count()==3)
 record('T-06','AC-04','links','Inspect project source href','Expected HTTPS repository URL (syntax only)',lambda:page.locator('#projects a').get_attribute('href')=='https://github.com/Noorkhan-12/smart-campus-practice-13')
 record('T-07','AC-05','privacy','Inspect contact and privacy','HTTPS GitHub profile, confirmed mailto address and nonempty privacy notice',lambda:page.locator('#contact a[href="https://github.com/Noorkhan-12"]').count()==1 and page.locator('#contact a[href="mailto:noorshirzad2020@gmail.com"]').count()==2 and page.locator('.email-address').inner_text()=='noorshirzad2020@gmail.com' and len(page.locator('#privacy p').inner_text())>30)
 def mobile():
  page.set_viewport_size({'width':375,'height':812}); result=[]
  for c in ['en','kk','ru']:
   lang(c);result.append(page.evaluate('document.documentElement.scrollWidth <= innerWidth'));page.evaluate('scrollTo(0,0)');page.screenshot(path=str(E/f'mobile-{c}.png'),full_page=False,animations='disabled')
  return all(result)
 record('T-08','AC-06','responsive','375px in all languages','No horizontal overflow',mobile,'docs/evidence/mobile-kk.png')
 record('T-09','AC-07','storage','Select RU; inspect simulated storage and selected state','RU is saved and selected',lambda:(lang('ru') and (page.evaluate("localStorage.getItem('portfolio-language')")== 'ru') and page.evaluate('document.documentElement.lang')=='ru'))
 def nav():
  return page.evaluate("""() => {const anchors=[...document.querySelectorAll('a[href^="#"]')]; return anchors.every(a=>document.querySelector(a.getAttribute('href'))) && [...document.querySelectorAll('[data-section]')].every(s=>anchors.some(a=>a.getAttribute('href')==='#'+s.id));}""")
 record('T-10','','navigation','Inspect all local anchor targets and section coverage','Every section directly reachable and all targets valid',nav)
 def key():
  q=browser.new_page(); load(q); q.keyboard.press('Tab'); ok=q.locator(':focus').get_attribute('class')=='skip' and q.locator('main').count()==1; q.close(); return ok
 record('T-11','','accessibility','Fresh browser page and press Tab','Skip link gets keyboard focus; main exists',key)
 record('T-12','','security','Inspect all asset and external URL attributes','No insecure external resources; no forms or inputs',lambda:page.evaluate("""() => [...document.querySelectorAll('[src],[href]')].every(e=>!((e.getAttribute('src')||e.getAttribute('href')||'').startsWith('http:'))) && !document.querySelector('form,input')"""))
 record('T-13','','reliability','Inspect browser error and request-failure logs','No errors or failed local requests',lambda:not errors and not failed)
 record('T-14','','metadata','Inspect UTF-8 and viewport metadata','UTF-8 and viewport declared; images have alt',lambda:page.evaluate("""() => document.characterSet==='UTF-8' && !!document.querySelector('meta[name=viewport]') && [...document.images].every(i=>i.hasAttribute('alt'))"""))
 def storage_failure():
  q=browser.new_page();load(q,blocked=True);q.get_by_test_id('lang-kk').click();ok=q.evaluate('document.documentElement.lang')=='kk';q.close();return ok
 record('T-15','','error handling','Block localStorage, then switch language','Switch succeeds without storage',storage_failure)
 def desktop():
  page.set_viewport_size({'width':1440,'height':900});lang('en');page.evaluate('scrollTo(0,0)');page.screenshot(path=str(E/'desktop-en.png'),full_page=True,animations='disabled');return page.evaluate('document.documentElement.scrollWidth <= innerWidth')
 record('T-16','','responsive','1440px desktop','No horizontal overflow',desktop,'docs/evidence/desktop-en.png')
 def copycheck():
  for c in ['en','kk','ru']:
   lang(c)
   if not page.evaluate("""() => {return [...document.querySelectorAll('[data-copy]')].every(e=>e.textContent.trim() && e.textContent!=='undefined');}"""): return False
  return True
 record('T-17','','translation','Inspect populated data-copy values','All translated DOM values nonempty',copycheck)
 def privacy_dialog():
  for width in [1440,375]:
   page.set_viewport_size({'width':width,'height':900 if width==1440 else 812})
   for code in ['en','kk','ru']:
    lang(code);page.locator('#privacy-link').click();d=page.locator('#privacy-dialog')
    if not d.is_visible() or d.locator('p').inner_text()!=page.locator('#privacy p').inner_text():return False
    if d.locator('button').inner_text()!={'en':'Close','kk':'Жабу','ru':'Закрыть'}[code]:return False
    if not page.evaluate('document.querySelector("#privacy-dialog").scrollWidth <= document.querySelector("#privacy-dialog").clientWidth'):return False
    if code=='en' and width==375:page.screenshot(path=str(E/'privacy-mobile.png'))
    if code=='en':page.keyboard.press('Escape')
    else:d.locator('button').click()
    if d.is_visible() or page.locator(':focus').get_attribute('id')!='privacy-link':return False
  return True
 record('T-18','AC-05','privacy','Open and dismiss footer privacy dialog in three languages on desktop and mobile','Dialog displays translated notice; close/Escape restore focus',privacy_dialog,'docs/evidence/privacy-mobile.png')
 record('T-19','','visual','Inspect hero monogram','NS remains and no decorative number is present',lambda:page.locator('.monogram').inner_text()=='NS' and page.locator('.art-index').count()==0 and '01 — 09' not in page.locator('.hero-art').inner_text())
 def academic_year():
  for code,phrase in [('en','third-year'),('kk','үшінші курсында'),('ru','третьем курсе')]:
   lang(code)
   if phrase not in page.locator('[data-copy="intro"]').inner_text() or phrase.lower() not in page.locator('#educationCards .tile').first.inner_text().lower():return False
  return True
 record('T-20','AC-02','content','Check student-confirmed academic year in introduction and education card in all three languages','Third year is displayed in both sections for EN, KK and RU',academic_year)
 browser.close()

with (ROOT/'docs/tests.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.writer(f);w.writerow(['test_id','ac_id','category','steps','expected','actual','result','date','evidence','fix']);w.writerows(rows)
(E/'local-test-log.txt').write_text('\n'.join(f'{r[0]} {r[6]} | {r[3]} | actual: {r[5]}' for r in rows)+'\nEnvironment: in-memory source snapshot, Chromium via Playwright; simulated storage; local URL navigation blocked. External URLs not fetched; no hosting or human testing claimed.\n',encoding='utf-8')
