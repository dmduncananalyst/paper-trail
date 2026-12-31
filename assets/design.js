(() => {
// A document base must not send a page's fragment links to the homepage.
document.querySelectorAll('a[href^="#"]').forEach(a=>{a.href=location.pathname+location.search+a.getAttribute('href')});
const fitPageWidth=()=>document.documentElement.style.setProperty('--page-width',document.documentElement.clientWidth+'px');fitPageWidth();addEventListener('resize',fitPageWidth);
const locales=window.PAPER_TRAIL_LOCALES||{},select=document.querySelector('#language'),supported=!!select&&select.closest('.header-tools,.page-language')!==null;
const staticLocale=document.documentElement.dataset.staticLocale;let language=staticLocale||'en';try{if(supported&&!staticLocale&&locales[localStorage.getItem('paper-trail-language')])language=localStorage.getItem('paper-trail-language')}catch{}
const english=new Map([...document.querySelectorAll('[data-i18n]')].map(e=>[e,e.innerHTML]));
const text=k=>locales[language]?.[k]||locales.en?.[k]||({copied:'Email address copied.'}[k])||k;
function render(next){language=locales[next]?next:'en';const rtl=language==='fa'||language==='ar';document.documentElement.lang=language;document.documentElement.dir='ltr';document.body.classList.toggle('rtl-content',rtl);if(select){select.value=language;select.setAttribute('aria-label',text('language'))}document.querySelectorAll('[data-i18n]').forEach(e=>{const value=locales[language]?.[e.dataset.i18n];if(value!==undefined){e.textContent=value}else if(english.has(e)){e.innerHTML=english.get(e)}});const credit=document.querySelector('[data-i18n=credit]');if(credit){const label=credit.textContent,brand='StartWeb7',at=label.indexOf(brand);if(at>=0){const mark=document.createElement('span');mark.className='credit-brand';mark.textContent=brand;credit.replaceChildren(document.createTextNode(label.slice(0,at)),mark,document.createTextNode(label.slice(at+brand.length)))}}const notice=document.querySelector('.translation-notice');if(notice)notice.hidden=!supported||language==='en';document.querySelectorAll('.article-language').forEach(e=>e.hidden=language==='en');document.documentElement.classList.remove('locale-loading');const v=document.querySelector('video'),b=document.querySelector('.video-toggle');if(v&&b)b.textContent=text(v.paused?'play':'pause');try{if(supported)localStorage.setItem('paper-trail-language',language)}catch{}document.dispatchEvent(new CustomEvent('preview-language',{detail:{language}}))}
if(!supported&&select)select.remove();
select?.addEventListener('change',()=>render(select.value));
const chat=document.querySelector('#conversation-dialog');
render(language);
function localizeChatControls(){if(!chat||(!supported&&!staticLocale))return;const reset=chat.querySelector('.chat-reset'),close=chat.querySelector('.chat-close'),send=chat.querySelector('.send-message'),mode=chat.querySelector('.chat-mode'),reply=chat.querySelector('#chat-reply');for(const [el,key] of [[reset,'chatReset'],[send,'chatSend']])if(el&&el.textContent!==text(key))el.textContent=text(key);close?.setAttribute('aria-label',text('chatClose'));send?.setAttribute('aria-label',text('chatSend'));if(mode){const label=mode.textContent;const question=label==='Continue preparing my note'||Object.values(locales).some(l=>l.chatContinue===label);const value=text(question?'chatContinue':'chatHelp');if(label!==value)mode.textContent=value}if(reply){reply.setAttribute('aria-label',text('chatReply'));if(reply.placeholder==='Write a reply…'||Object.values(locales).some(l=>l.chatReply===reply.placeholder))reply.placeholder=text('chatReply')}}
localizeChatControls();document.addEventListener('preview-language',localizeChatControls);if(chat&&(supported||staticLocale)){const observer=new MutationObserver(localizeChatControls);observer.observe(chat.querySelector('.chat-header'),{subtree:true,childList:true});observer.observe(chat.querySelector('.chat-footer'),{subtree:true,childList:true})}
const v=document.querySelector('video'),b=document.querySelector('.video-toggle');if(v&&b){const sync=()=>{b.textContent=text(v.paused?'play':'pause');b.setAttribute('aria-label',text(v.paused?'play':'pause'))};v.addEventListener('play',sync);v.addEventListener('pause',sync)}
// Header dropdown interactions are owned by navigation-ready.js.
const tabs=[...document.querySelectorAll('[role=tab]')];function activate(tab){tabs.forEach(t=>{const active=t===tab;t.setAttribute('aria-selected',String(active));t.tabIndex=active?0:-1;document.getElementById(t.getAttribute('aria-controls')).hidden=!active})}tabs.forEach((tab,i)=>{tab.tabIndex=i? -1:0;tab.addEventListener('click',()=>activate(tab));tab.addEventListener('keydown',e=>{let j;if(['ArrowDown','ArrowRight'].includes(e.key))j=(i+1)%tabs.length;if(['ArrowUp','ArrowLeft'].includes(e.key))j=(i+tabs.length-1)%tabs.length;if(e.key==='Home')j=0;if(e.key==='End')j=tabs.length-1;if(j!==undefined){e.preventDefault();activate(tabs[j]);tabs[j].focus()}})});
const email=document.querySelector('.email-dialog');let opener;document.querySelectorAll('[data-email]').forEach(b=>b.addEventListener('click',()=>{opener=b;email.querySelector('.email-status').textContent='';email.showModal()}));email.querySelector('.email-close').addEventListener('click',()=>email.close());email.addEventListener('close',()=>opener?.focus());email.addEventListener('click',e=>{if(e.target===email){const r=email.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)email.close()}});email.querySelector('.copy-email').addEventListener('click',async()=>{const address='bookkeeping@papertrailusa.com';try{await navigator.clipboard.writeText(address);email.querySelector('.email-status').textContent=text('copied')}catch{email.querySelector('.email-status').textContent=address}});
window.paperTrailUI={language:()=>language,localeGaps:()=>[...document.querySelectorAll('[data-i18n]')].map(e=>e.dataset.i18n).filter(k=>!locales[language]?.[k]),providerCalls:0};

function fitMobileServices(){const label=document.querySelector('.home-services .section-label');if(!label)return;const h=label.querySelector('h2'),button=label.querySelector('.action');if(!h||!button)return;label.classList.remove('mobile-stacked');const range=document.createRange();range.selectNodeContents(h);const titleBox=range.getBoundingClientRect(),buttonBox=button.getBoundingClientRect();const collides=titleBox.right+16>buttonBox.left&&titleBox.left<buttonBox.right+16;label.classList.toggle('mobile-stacked',matchMedia('(max-width:650px)').matches&&collides)}
addEventListener('resize',fitMobileServices);document.addEventListener('preview-language',()=>requestAnimationFrame(fitMobileServices));document.fonts.ready.then(fitMobileServices);requestAnimationFrame(fitMobileServices);
const phoneDialog=document.createElement('dialog');phoneDialog.className='phone-dialog';phoneDialog.setAttribute('aria-labelledby','phone-title');phoneDialog.innerHTML='<button type="button" class="phone-close" aria-label="Close call options">&#215;</button><h2 id="phone-title">Call Paper Trail</h2><p class="phone-number">818-934-0444</p><div class="phone-actions"><a class="action" href="tel:+18189340444">Open Calling App</a><button type="button" class="action quiet copy-phone">Copy Number</button></div><p class="phone-status" role="status"></p>';document.body.append(phoneDialog);
const savedText=value=>window.PAPER_TRAIL_CHAT_LOCALES?.[language]?.[value]||value;phoneDialog.querySelectorAll('h2,a,button').forEach(e=>{if(e.childElementCount===0)e.textContent=savedText(e.textContent);if(e.hasAttribute('aria-label'))e.setAttribute('aria-label',savedText(e.getAttribute('aria-label')))});let phoneOpener;
const mobilePhone=()=>matchMedia('(pointer:coarse)').matches||/Android|iPhone|iPad|iPod/i.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
document.querySelectorAll('a[href^="tel:"]').forEach(a=>{if(a.closest('.phone-dialog'))return;a.addEventListener('click',e=>{if(mobilePhone())return;e.preventDefault();phoneOpener=a;phoneDialog.querySelector('.phone-status').textContent='';phoneDialog.showModal()})});
phoneDialog.querySelector('.phone-close').addEventListener('click',()=>phoneDialog.close());phoneDialog.addEventListener('close',()=>phoneOpener?.focus({preventScroll:true}));phoneDialog.addEventListener('click',e=>{if(e.target===phoneDialog){const r=phoneDialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)phoneDialog.close()}});
phoneDialog.querySelector('.copy-phone').addEventListener('click',async()=>{const status=phoneDialog.querySelector('.phone-status');try{await navigator.clipboard.writeText('818-934-0444');status.textContent=savedText('Phone number copied.')}catch{const range=document.createRange();range.selectNodeContents(phoneDialog.querySelector('.phone-number'));const selection=getSelection();selection.removeAllRanges();selection.addRange(range);status.textContent=savedText('Number selected. Use your copy command.')}});
})();

// Shared business hours: preserve every existing footer link and legal notice.
(() => {
 const footer=document.querySelector('.pt-footer');
 if(!footer||footer.querySelector('.business-hours'))return;
 const section=document.createElement('section');section.className='business-hours';
 const title=document.createElement('h2');title.textContent='BUSINESS HOURS';
 const text=document.createElement('p');
 ['Monday through Friday: 8:00 AM to 5:00 PM PT','Saturday: 10:00 AM to 2:00 PM PT','Sunday: Closed'].forEach((line,i)=>{if(i)text.append(document.createElement('br'));text.append(document.createTextNode(line))});
 section.append(title,text);footer.querySelector('.footer-bottom').before(section);
})();

// Keep companion buttons as tall as the longest localized label in their group.
(() => {
  const main = document.querySelector('main');
  if (!main) return;
  const groups = new Map();
  const articles = main.querySelector('.reading-actions');
  const selector = '.action, .btn[data-open-chat], .quote-submit, .card-action';
  for (const button of main.querySelectorAll(selector)) {
    if (button.closest('nav, dialog')) continue;
    const group = (button.closest('.reading-actions, .home-conversation') && articles) ||
      button.closest('.consultation-choices, .service-inquiry-actions, .home-conversation') ||
      button.parentElement;
    if (!groups.has(group)) groups.set(group, []);
    groups.get(group).push(button);
  }
  const sets = [...groups.values()].filter(items => items.length > 1);
  if (!sets.length) return;
  function matchHeights() {
    for (const items of sets) {
      for (const button of items) button.style.removeProperty('--pt-button-height');
    }
    const heights = sets.map(items => Math.max(...items.map(button => button.getBoundingClientRect().height)));
    sets.forEach((items, i) => {
      if (heights[i] > 50.4) {
        for (const button of items) button.style.setProperty('--pt-button-height', heights[i] + 'px');
      }
    });
  }
  main.addEventListener('toggle', matchHeights, true);
  document.fonts.ready.then(matchHeights);
  window.addEventListener('resize', matchHeights);
})();


// Resolve relative to the shared script, including on nested and translated pages.
;(() => {
  const policy = new URL('../privacy-policy.html', document.currentScript.src);
  function addPrivacyLink() {
    const legal = document.querySelector('.pt-footer .footer-bottom');
    if (!legal || legal.querySelector('[data-privacy-link]')) return;
    const link = document.createElement('a');
    link.href = policy.href;
    link.lang = 'en';
    link.dataset.privacyLink = '';
    link.textContent = 'Privacy Policy';
    link.style.textDecoration = 'underline';
    legal.append(' ', link);
  }
  document.addEventListener('DOMContentLoaded', addPrivacyLink);
  window.addEventListener('load', addPrivacyLink);
})();
