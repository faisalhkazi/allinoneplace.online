"""A simple bot plays every Pixel Platformer level (invulnerable, so it checks the geometry only)."""
from playwright.sync_api import sync_playwright
BOT = """
window.__bot = setInterval(function(){
  var d=GG.dbg(); if(d.state!=='run'){return}
  var p=d.p,L=d.L,T=32; GG.dbgInv(999);
  function sol(c,r){return c<0||c>=L.w?true:(r<0||r>=12?false:L.t[r][c]>0)}
  var cx=p.x+p.w,row=Math.floor((p.y+p.h-1)/T),right=true,jump=false;
  var ac=Math.floor((cx+8)/T);
  if(p.on&&(sol(ac,row)||sol(ac,row-1)))jump=true;
  var gc=Math.floor((cx+4)/T),gap=p.on&&!sol(gc,10)&&!d.riding&&row>=8;
  var mv=L.mv.filter(function(m){return cx>m.x0-120&&p.x<m.x0+7*T-14});
  var m=mv[0];
  if(m){
    var gs=m.x0,ge=m.x0+7*T;
    if(d.riding){right=(m.x>=m.x0+m.range-8)}
    else if(p.x<gs){ if(gap){right=(m.x<=gs+10)} ; if(gap&&m.x<=gs+10)jump=true }
    else if(p.x>=gs&&p.y>9*T-30&&!p.on){right=true}
  } else if(gap)jump=true;
  L.sp.forEach(function(s){var sx=s.c*T;if(sx-cx<46&&sx-cx>-4&&p.on)jump=true});
  L.en.forEach(function(e){if(e.alive&&e.x-cx<70&&e.x-cx>-10&&Math.abs(e.y-p.y)<40&&p.on)jump=true});
  if(jump&&p.on)window.__hold=true; if(p.on&&!jump)window.__hold=false; if(!p.on&&!d.riding&&window.__hold)jump=true;
  if(p.on&&window.__wasAir){jump=false}
  window.__wasAir=!p.on;
  GG.dbgKeys(false,right,jump);
},16);
"""
fails = []
with sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context()
    for lv in (1, 2, 3, 4):
        pg = ctx.new_page(); pg.goto('http://127.0.0.1:8765/gaming/pixel-platformer/')
        pg.evaluate("localStorage.setItem('gm-plat-unlocked-v1','4')"); pg.reload(); pg.wait_for_timeout(300)
        pg.select_option('#lvl', str(lv)); pg.click('#gbar [data-a=start]'); pg.wait_for_timeout(200)
        w = pg.evaluate('GG.dbg().L.w'); pg.evaluate(BOT)
        ok = False; why = ''; tries = 0; falls = []
        for i in range(900):
            pg.wait_for_timeout(100); d = pg.evaluate('GG.dbg()')
            if d['level'] != lv or d['state'] == 'over': ok = True; break
            if d['p']['y'] > 400:
                falls.append(int(d['p']['x'] // 32)); tries += 1
                if tries >= 4: why = 'fell 4 times, at columns %s' % falls; break
                pg.click('#gbar [data-a=restart]'); pg.wait_for_timeout(150); pg.evaluate("window.__lj=false")
        if not ok and not why: why = 'timeout at x=%d of %d' % (pg.evaluate('GG.dbg().p.x'), w * 32)
        if ok and falls: print('  (needed retries, fell at columns %s)' % falls)
        print('level', lv, 'OK' if ok else 'FAIL ' + why); 
        if not ok: fails.append((lv, why))
        pg.close()
    b.close()
print('FAILS', fails)
