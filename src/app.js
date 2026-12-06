'use strict';
const LANG_KEY='portfolio-language';
const supported=['en','kk','ru'];
const groups=['experienceCards','educationCards','subjectCards','projectCards','activityCards'];
function makeTile([kicker,title,body]) {
  const article=document.createElement('article');article.className='tile';
  const k=document.createElement('p');k.className='kicker';k.textContent=kicker;
  const h=document.createElement('h3');h.textContent=title;
  const p=document.createElement('p');p.textContent=body;
  article.append(k,h,p);return article;
}
function setLanguage(lang) {
  if(!supported.includes(lang)) lang='en';
  const copy=CONTENT[lang];
  document.documentElement.lang=lang;document.title=copy.title;
  document.querySelector('meta[name="description"]').content=copy.description;
  document.querySelector('#nav').setAttribute('aria-label',copy.navLabel);
  document.querySelector('.languages').setAttribute('aria-label',copy.langLabel);
  document.querySelectorAll('[data-copy]').forEach(el=>{el.textContent=copy[el.dataset.copy]});
  groups.forEach(id=>document.getElementById(id).replaceChildren(...copy[id].map(makeTile)));
  document.querySelectorAll('[data-testid^="lang-"]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.testid==='lang-'+lang)));
  try{localStorage.setItem(LANG_KEY,lang)}catch(e){/* Preference is optional. */}
}
document.querySelectorAll('[data-testid^="lang-"]').forEach(b=>b.addEventListener('click',()=>setLanguage(b.dataset.testid.slice(5))));
let initial='en';try{initial=localStorage.getItem(LANG_KEY)||'en'}catch(e){/* Use default. */}
setLanguage(initial);

const privacyDialog=document.getElementById('privacy-dialog');
const privacyLink=document.getElementById('privacy-link');
privacyLink.addEventListener('click',event=>{
  if(typeof privacyDialog.showModal==='function'){
    event.preventDefault();privacyDialog.showModal();
  }
});
document.getElementById('privacy-close').addEventListener('click',()=>privacyDialog.close());
privacyDialog.addEventListener('close',()=>privacyLink.focus({preventScroll:true}));
