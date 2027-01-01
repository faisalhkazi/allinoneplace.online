"""Online chess flow with two players. Firebase is replaced by a stand-in shared through localStorage,
so this checks the page's behaviour, not Firebase or database.rules.json."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8765/gaming/chess/'; F=[]
def chk(n,c,d=''):
    print(('ok   ' if c else 'FAIL ')+n,'' if c else d)
    if not c: F.append(n)
APP="export function initializeApp(){return {}}"
AUTH="""export function getAuth(){return {}}
export function signInAnonymously(){let u=sessionStorage.getItem('uid');if(!u){u='u'+Math.random().toString(36).slice(2,10);sessionStorage.setItem('uid',u)}return Promise.resolve({user:{uid:u}})}"""
DB="""
const K='fakedb',subs=[],offs=[];
const load=()=>JSON.parse(localStorage.getItem(K)||'{}');
const parts=p=>p.split('/').filter(Boolean);
const read=p=>parts(p).reduce((o,k)=>o&&o[k]!==undefined?o[k]:null,load());
const snap=p=>({val:()=>p==='.info/serverTimeOffset'?0:p==='.info/connected'?true:read(p)});
const emit=()=>subs.forEach(s=>{const j=JSON.stringify(snap(s.p).val());if(j!==s.j){s.j=j;s.cb(snap(s.p))}});
addEventListener('storage',emit);
const fill=v=>v&&v.__ts?Date.now():v&&typeof v==='object'?Object.fromEntries(Object.entries(v).map(([k,x])=>[k,fill(x)])):v;
function write(p,v){const d=load(),a=parts(p);let o=d;for(const k of a.slice(0,-1))o=o[k]=o[k]||{};if(v===null)delete o[a.at(-1)];else o[a.at(-1)]=fill(v);localStorage.setItem(K,JSON.stringify(d));setTimeout(emit,0)}
export function getDatabase(){return {}}
export function ref(db,p){return {p}}
export function push(){return {key:'g'+Date.now().toString(36)+Math.random().toString(36).slice(2,6)}}
export function serverTimestamp(){return {__ts:1}}
export function set(r,v){if(/\\/(guest|end|next|m\\d+)$/.test(r.p)&&read(r.p)!==null)return Promise.reject(new Error('denied'));write(r.p,v);return Promise.resolve()}
export function remove(r){const g=/^games\\/[^/]+$/.test(r.p)&&read(r.p);if(g&&g.guest)return Promise.reject(new Error('denied'));write(r.p,null);return Promise.resolve()}
export function get(r){return Promise.resolve(snap(r.p))}
export function onValue(r,cb){const s={p:r.p,cb,j:undefined};subs.push(s);setTimeout(()=>{if(subs.includes(s)){s.j=JSON.stringify(snap(s.p).val());cb(snap(s.p))}},0);return()=>{const i=subs.indexOf(s);if(i>=0)subs.splice(i,1)}}
export function onDisconnect(r){return {set:v=>offs.push([r.p,v]),remove:()=>offs.push([r.p,null])}}
addEventListener('pagehide',()=>offs.forEach(([p,v])=>write(p,v)));
"""
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':1280,'height':1000}); errs=[]; fetched=[]
    def sdk(route):
        u=route.request.url; fetched.append(u)
        body=APP if u.endswith('-app.js') else AUTH if u.endswith('-auth.js') else DB
        route.fulfill(status=200,content_type='text/javascript',body=body,headers={'Access-Control-Allow-Origin':'*'})
    ctx.route('https://www.gstatic.com/firebasejs/**',sdk)
    def page(url=B):
        pg=ctx.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('dialog',lambda d:d.accept())
        pg.goto(url); pg.wait_for_selector('.ch-sq .pc'); return pg
    def sq(pg,s): pg.click('.ch-sq[data-sq=%s]'%s)
    def moved(pg,n): pg.wait_for_function('CHESS.state().moves.length===%d'%n,timeout=5000)
    def status(pg): return pg.inner_text('#chStatus')
    def until(pg,text): pg.wait_for_function('t=>document.getElementById("chStatus").textContent.includes(t)',arg=text,timeout=8000)
    a=page(); a.wait_for_timeout(500); chk('no Firebase load before choosing online',not fetched,fetched)
    c=page(); 
    for pg in (a,c): pg.click('#mode [data-v=online]'); pg.wait_for_selector('#chOnline [data-a=play]')
    a.click('[data-tc="3"]'); a.click('[data-a=play]'); until(a,'Looking') if False else None
    a.wait_for_selector('[data-a=cancel]'); a.wait_for_timeout(300)
    c.click('[data-tc="3"]'); c.click('[data-a=play]')
    for pg in (a,c): pg.wait_for_selector('[data-a=resign]',state='visible')
    chk('two players matched',True)
    white,black=(a,c) if a.locator('.ch-sq').first.get_attribute('data-sq')=='a8' else (c,a)
    chk('boards face each player',black.locator('.ch-sq').first.get_attribute('data-sq')=='h1')
    chk('clocks show 3:00',white.locator('.ch-clock').all_inner_texts()==['3:00','3:00'],white.locator('.ch-clock').all_inner_texts())
    sq(black,'e7'); sq(black,'e5'); black.wait_for_timeout(300); chk('cannot move out of turn',black.evaluate('CHESS.state().moves.length')==0)
    sq(white,'f2'); sq(white,'f3'); moved(black,1)
    black.wait_for_timeout(1500); chk('running clock counts down',black.locator('#chBot .ch-clock').inner_text()!='3:00')
    sq(black,'e7'); sq(black,'e5'); moved(white,2)
    sq(white,'g2'); sq(white,'g4'); moved(black,3); sq(black,'d8'); sq(black,'h4'); moved(white,4)
    for pg in (white,black): until(pg,'Checkmate. Black wins.')
    chk('checkmate shown to both',True)
    white.click('[data-a=rematch]'); black.wait_for_function("document.querySelector('[data-a=rematch]').textContent==='Accept rematch'"); black.click('[data-a=rematch]')
    for pg in (white,black): pg.wait_for_selector('[data-a=resign]',state='visible')
    chk('rematch swaps colours',black.locator('.ch-sq').first.get_attribute('data-sq')=='a8')
    white,black=black,white
    sq(white,'e2'); sq(white,'e4'); moved(black,1); sq(black,'e7'); sq(black,'e5'); moved(white,2)
    white.click('[data-a=draw]'); black.wait_for_function("document.querySelector('[data-a=draw]').textContent==='Accept draw'"); black.click('[data-a=draw]')
    for pg in (white,black): until(pg,'Draw agreed')
    chk('draw by agreement',True)
    # invite link + resign + reload
    white.click('[data-a=friend]'); white.wait_for_selector('.ch-invite input',state='visible'); link=white.input_value('.ch-invite input'); chk('invite link',('?game=' in link),link)
    black.close(); d=page(link)
    for pg in (white,d): pg.wait_for_selector('[data-a=resign]',state='visible')
    w2,b2=(white,d) if white.locator('.ch-sq').first.get_attribute('data-sq')=='a8' else (d,white)
    sq(w2,'d2'); sq(w2,'d4'); moved(b2,1); sq(b2,'d7'); sq(b2,'d5'); moved(w2,2)
    b2.reload(); b2.wait_for_selector('.ch-sq .pc')
    if not b2.is_visible('#chOnline'): b2.click('#mode [data-v=online]')
    moved(b2,2); chk('reload resumes the game',True)
    b2.click('[data-a=resign]'); until(w2,'White wins by resignation'); chk('resign ends game',True)
    w2.click('#mode [data-v=cpu]'); chk('back to bots',not w2.is_visible('#chOnline') and w2.is_visible('#chNew'))
    m=page(); m.set_viewport_size({'width':390,'height':800}); m.click('#mode [data-v=online]'); m.wait_for_selector('#chOnline [data-a=play]')
    chk('mobile no overflow',m.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    chk('no errors',not errs,errs); b.close()
print('FAILS',F)
