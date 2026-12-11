"""Turn the Claude-artifact Stock Desk (index.html) into the installable web app (site/index.html)."""
import re,sys
src=open(sys.argv[1] if len(sys.argv)>1 else '/home/claude/stockdesk/index.html').read()
s=src
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep('<p class="note" id="note"></p>','<div class="note" id="note"></div>')
# head: manifest, icons, theme color
rep('<title>Stock Desk</title>','''<title>Stock Desk</title>
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png">
<link rel="apple-touch-icon" href="icon-192.png">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#10191e" media="(prefers-color-scheme: dark)">''')
s=re.sub(r'<meta name="claude:search"[^>]*>\n','',s)
# settings button next to refresh
rep('<button class="rf" id="rf" aria-label="Refresh">','<button class="rf" id="cfg" aria-label="Data link settings"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/></svg></button>\n  <button class="rf" id="rf" aria-label="Refresh">')
rep('.brand{font-family:','.brand{white-space:nowrap;font-family:')
rep('.fresh{margin-left:auto;font-size:12px;','.fresh{margin-left:auto;font-size:11px;')
# setup panel styles
rep('.trs{font-size:13px;margin-top:12px}','''.setup{padding:6px 4px;font-size:14px;line-height:1.45}.setup b{display:block;font-size:16px;margin-bottom:6px}
.setup input{width:100%;box-sizing:border-box;margin:10px 0;padding:11px 12px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font:inherit;font-size:14px}
.setup button{padding:10px 16px;border-radius:10px;border:0;background:var(--sl);color:#fff;font:inherit;font-weight:600}.setup .err{color:var(--dn);margin-top:8px;font-weight:600}
.trs{font-size:13px;margin-top:12px}''')
# replace the Claude connector loader with a fetch loader
a=s.index('function errMsg(e){')
b=s.index('})();\n}\n</script>')
loader=r'''const FEED='sd-feed';
const feedUrl=()=>{try{return localStorage.getItem(FEED)||''}catch(e){return''}};
let busy=false,lastW=0;
function apply(j){if(!j||!j.ok||!j.data)return;for(const[k,v]of Object.entries(j.data))if(Array.isArray(v))D[k]=v;
  stored=Math.max(stored,new Date(j.at).getTime()||Date.now());render()}
async function pull(part,url){url=url||feedUrl();if(!url)throw new Error('nolink');
  const r=await fetch(url+(url.includes('?')?'&':'?')+'part='+part+'&t='+Date.now(),{cache:'no-store',redirect:'follow'});
  const j=await r.json();if(!j.ok)throw new Error(j.error||'bad');
  try{localStorage.setItem('sd-cache-'+part,JSON.stringify(j))}catch(e){}
  apply(j);if(part==='w')lastW=Date.now();return j}
async function refresh(force){if(busy||!feedUrl())return;busy=true;$('rf').classList.add('spin');
  try{await pull('f');if(force||Date.now()-lastW>30*60e3)await pull('w');$('note').textContent=''}
  catch(e){$('note').textContent=e.message==='denied'?'The data link was refused. Tap the gear and paste the link again.':(stored?'Offline or the data could not load. Showing the last data.':'The data could not load. Check your connection, then tap refresh.')}
  finally{busy=false;$('rf').classList.remove('spin')}}
function setup(msg){
  $('note').innerHTML=`<div class="setup"><b>Connect your data</b>Paste the Stock Desk Feed link (the Apps Script web app link ending in <span class="num">?key=…</span>). It is saved on this phone only.
    <input id="su-u" type="url" inputmode="url" autocomplete="off" spellcheck="false" placeholder="https://script.google.com/macros/s/…/exec?key=…" value="${esc(feedUrl())}">
    <button id="su-b">Save and load</button> ${feedUrl()?'<button id="su-c" style="background:transparent;color:var(--ink)">Cancel</button>':''}<div class="err" id="su-e">${esc(msg||'')}</div></div>`;
  $('su-b').onclick=async()=>{const u=$('su-u').value.trim();if(!/^https:\/\/script\.google(usercontent)?\.com\//.test(u)||!/[?&]key=/.test(u)){$('su-e').textContent='That does not look like the feed link. It starts with https://script.google.com/ and ends with ?key=…';return}
    $('su-b').textContent='Loading…';try{await pull('f',u);try{localStorage.setItem(FEED,u)}catch(e){}$('note').textContent='';pull('w').catch(()=>{})}
    catch(e){$('su-b').textContent='Save and load';$('su-e').textContent=e.message==='denied'?'The feed refused that password. Copy the whole link again.':'Could not reach the feed. Check the link and your connection.'}};
  if($('su-c'))$('su-c').onclick=()=>{$('note').textContent=''};
  $('su-u').focus();}
$('rf').addEventListener('click',()=>refresh(true));
$('cfg').addEventListener('click',()=>setup());
$('v-paper').addEventListener('click',e=>{const b=e.target.closest('.lk');if(b)openStock(b.dataset.s)});
(()=>{
  for(const p of['w','f']){try{const c=localStorage.getItem('sd-cache-'+p);if(c)apply(JSON.parse(c))}catch(e){}}
  if(!feedUrl()){$('fresh').textContent='Not connected';setup();return}
  refresh(true);
  setInterval(()=>{if(document.visibilityState==='visible')refresh()},120e3);
  document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')refresh()});
  if('serviceWorker'in navigator)navigator.serviceWorker.register('sw.js').catch(()=>{});
'''
s=s[:a]+loader+s[b:]
assert 'window.claude' not in s and 'mcp.' not in s.replace('mcp=null','')
s=s.replace("const D={};let stored=0,mcp=null;","const D={};let stored=0;")
open('site/index.html','w').write(s)
print('ok',len(s))
