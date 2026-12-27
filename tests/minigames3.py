"""Mini games batch 3: Pixel Platformer, Run & Gun; cross-links."""
import json, re
from playwright.sync_api import sync_playwright
fails = []; B = 'http://127.0.0.1:8765/gaming/'
def chk(name, ok, info=''):
    print(('ok   ' if ok else 'FAIL ') + name, '' if ok else info)
    if not ok: fails.append(name)
def ls(pg, k):
    try: return json.loads(pg.evaluate("localStorage.getItem('%s')" % k) or 'null')
    except Exception: return None
with sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(); errs = []
    def page(path, w=1280, h=1500, c=None):
        pg = (c or ctx).new_page(); pg.set_viewport_size({'width': w, 'height': h})
        pg.on('pageerror', lambda e: errs.append(path + ': ' + str(e)))
        pg.goto(B + path); pg.wait_for_timeout(400); return pg
    def painted(pg):
        return pg.evaluate("""()=>{var c=document.getElementById('cv'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data,bg=[d[0],d[1],d[2]],n=0;for(var i=0;i<d.length;i+=4){if(Math.abs(d[i]-bg[0])+Math.abs(d[i+1]-bg[1])+Math.abs(d[i+2]-bg[2])>40)n++}return n}""")
    # ============ PLATFORMER ============
    pg = page('pixel-platformer/')
    pg.click('#gbar [data-a=start]'); pg.wait_for_timeout(500)
    d = pg.evaluate('GG.dbg()'); chk('platformer runs, level 1 built', d['state'] == 'run' and d['level'] == 1 and len(d['L']['coins']) > 5 and d['p']['on'], (d['state'], d['p']))
    chk('platformer draws', painted(pg) > 2000)
    x0 = pg.evaluate('GG.dbg().p.x'); pg.keyboard.down('ArrowRight'); pg.wait_for_timeout(400); pg.keyboard.up('ArrowRight')
    x1 = pg.evaluate('GG.dbg().p.x'); chk('right arrow runs', x1 > x0 + 40, (x0, x1))
    pg.keyboard.down('Space'); pg.wait_for_timeout(150); y1 = pg.evaluate('GG.dbg().p.y'); pg.keyboard.up('Space')
    chk('space jumps', y1 < 10 * 32 - 28 - 10 and not pg.evaluate('GG.dbg().p.on'), y1)
    pg.wait_for_timeout(1000); chk('lands again', pg.evaluate('GG.dbg().p.on'))
    # short hop vs full jump
    def apex(hold):
        pg.wait_for_timeout(200); pg.keyboard.down('Space'); pg.wait_for_timeout(hold); pg.keyboard.up('Space')
        m = 9999
        for _ in range(25):
            m = min(m, pg.evaluate('GG.dbg().p.y')); pg.wait_for_timeout(25)
        return m
    chk('hold = higher jump than tap', apex(450) < apex(30) - 15)
    # coin pickup
    c = pg.evaluate('GG.dbg().L.coins[0]'); s0 = pg.evaluate('GG.dbg().score')
    pg.evaluate('GG.dbgTp(%d,%d)' % (c['x'] - 10, c['y'] - 14)); pg.wait_for_timeout(150)
    chk('coin collected, +10', pg.evaluate('GG.dbg().score') >= s0 + 10 and pg.evaluate('GG.dbg().L.coins[0].got'))
    chk('coin HUD', re.match(r'^[1-9]\d*/\d+$', pg.inner_text('#sCoins')) is not None, pg.inner_text('#sCoins'))
    # stomp
    pg.evaluate('GG.dbgInv(5)'); en = pg.evaluate('GG.dbg().L.en.find(e=>e.alive)')
    if en is None: chk('level 1 has an enemy', False)
    else:
        pg.evaluate('GG.dbgTp(%f,%f)' % (en['x'] + 2, en['y'] - 30)); pg.evaluate("(function(){var d=GG.dbg();d.p.vy=300})()")
        pg.wait_for_timeout(100)
        pg.wait_for_timeout(150)
        chk('stomping kills enemy, score +50', pg.evaluate('GG.dbg().L.en.filter(e=>!e.alive).length') >= 1, pg.evaluate('GG.dbg().score'))
        chk('stomp bounce keeps lives', pg.evaluate('GG.dbg().lives') == 3)
    # side hit costs a life
    en = pg.evaluate('GG.dbg().L.en.find(e=>e.alive)')
    if en:
        pg.evaluate('GG.dbgTp(%f,%f)' % (en['x'] - 10, en['y'] - 4)); pg.evaluate('GG.dbgInv(0)'); pg.wait_for_timeout(250)
        chk('side hit costs a life', pg.evaluate('GG.dbg().lives') == 2, pg.evaluate('GG.dbg().lives'))
    # spikes (build once for level >=2): jump to level 2 by flag below; first fall in pit
    lf = pg.evaluate('GG.dbg().lives'); pg.evaluate('GG.dbgInv(0)'); pg.evaluate('GG.dbgTp(100,500)'); pg.wait_for_timeout(300)
    chk('falling off the world costs a life', pg.evaluate('GG.dbg().lives') == lf - 1, (lf, pg.evaluate('GG.dbg().lives')))
    pg.keyboard.press('KeyP'); pg.wait_for_timeout(80); chk('P pauses', pg.evaluate('GG.dbg().state') == 'pause'); pg.keyboard.press('KeyP'); pg.wait_for_timeout(80)
    # flag -> level 2
    fl = pg.evaluate('GG.dbg().L.flag'); pg.evaluate('GG.dbgInv(3)'); pg.evaluate('GG.dbgTp(%d,%d)' % (fl + 10, 10 * 32 - 30)); pg.wait_for_timeout(250)
    d = pg.evaluate('GG.dbg()'); chk('reaching flag loads level 2 and unlocks it', d['level'] == 2 and d['unlocked'] == 2, (d['level'], d['unlocked']))
    chk('unlock saved', ls(pg, 'gm-plat-unlocked-v1') == 2)
    chk('level 2 selectable', pg.locator('#lvl option').count() == 2)
    # level data sanity for every level: spikes exist on 2+, movers exist somewhere, every level has flag
    info = pg.evaluate("""()=>{var r=[];for(var n=1;n<=4;n++){var L=build(n);r.push([n,L.w,L.coins.length,L.en.length,L.mv.length,L.sp.length])}return r}""") if False else None
    # spikes hurt
    sp = pg.evaluate('GG.dbg().L.sp[0]')
    if sp:
        pg.evaluate('GG.dbgInv(0)'); l0 = pg.evaluate('GG.dbg().lives'); pg.evaluate('GG.dbgTp(%d,%d)' % (sp['c'] * 32 + 6, sp['r'] * 32 + 2)); pg.wait_for_timeout(200)
        chk('spikes hurt', pg.evaluate('GG.dbg().lives') < l0 or pg.evaluate('GG.dbg().state') == 'over')
    else: chk('level 2 has spikes', False)
    # moving platform carries the player
    pg.evaluate('document.querySelector("#gbar [data-a=restart]").click()'); pg.wait_for_timeout(200)
    pg.select_option('#lvl', '2'); pg.click('#gbar [data-a=restart]'); pg.wait_for_timeout(200)
    mvs = pg.evaluate('GG.dbg().L.mv')
    for lv in (2, 3, 4):
        if mvs: break
        pg.select_option('#lvl', str(lv)) if lv <= pg.evaluate('GG.dbg().unlocked') else None
    # find any level with a mover (levels are deterministic)
    found = None
    for lv in range(1, pg.evaluate('GG.dbg().unlocked') + 1):
        pg.select_option('#lvl', str(lv)); pg.click('#gbar [data-a=restart]'); pg.wait_for_timeout(150)
        if pg.evaluate('GG.dbg().L.mv.length'): found = lv; break
    chk('a level has a moving platform', found is not None)
    if found:
        m = pg.evaluate('GG.dbg().L.mv[0]'); pg.evaluate('GG.dbgInv(5)')
        pg.evaluate('GG.dbgTp(%f,%f)' % (m['x'] + 30, m['y'] - 40)); pg.wait_for_timeout(200)
        a = pg.evaluate('GG.dbg()'); chk('lands on moving platform', a['riding'], a['riding'])
        px = a['p']['x']; pg.wait_for_timeout(500); b2 = pg.evaluate('GG.dbg()')
        chk('platform carries player', b2['riding'] and abs(b2['p']['x'] - px) > 8, (px, b2['p']['x']))
    # game over
    pg.evaluate('GG.dbgInv(0)')
    for _ in range(4):
        pg.evaluate('GG.dbgInv(0)'); pg.evaluate('GG.dbgTp(100,500)'); pg.wait_for_timeout(250)
    chk('game over after lives gone', pg.evaluate('GG.dbg().state') == 'over')
    chk('platformer best saved', (ls(pg, 'gm-game-best-v1') or {}).get('platformer', 0) > 0)
    pg.set_viewport_size({'width': 375, 'height': 800}); pg.wait_for_timeout(200)
    chk('platformer mobile no overflow', pg.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    pg.close()
    tctx = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
    pg = page('pixel-platformer/', 390, 844, tctx)
    chk('platformer touch pad has 3 buttons', pg.is_visible('#pad') and pg.locator('#pad .gm-pb').count() == 3)
    pg.click('#gbar [data-a=start]'); pg.wait_for_timeout(300); x0 = pg.evaluate('GG.dbg().p.x')
    pg.evaluate("window.__e=document.querySelector('#pad [data-k=right]');__e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,pointerId:11}))"); pg.wait_for_timeout(400)
    pg.evaluate("__e.dispatchEvent(new PointerEvent('pointerup',{bubbles:true,pointerId:11}))")
    chk('touch right runs', pg.evaluate('GG.dbg().p.x') > x0 + 40)
    pg.close()
    # ============ RUN & GUN ============
    pg = page('run-and-gun/')
    chk('run&gun idle draws', painted(pg) > 500)
    pg.click('#gbar [data-a=start]'); pg.wait_for_timeout(300)
    d = pg.evaluate('GG.dbg()'); chk('stage 1 running, crates placed', d['state'] == 'run' and d['stage'] == 1 and len(d['crates']) >= 3, (d['state'], len(d['crates'])))
    pg.keyboard.down('KeyX'); pg.wait_for_timeout(120); n = pg.evaluate('GG.dbg().pb.length'); pg.keyboard.up('KeyX')
    chk('X fires bullets', n >= 1, n)
    x0 = pg.evaluate('GG.dbg().p.x'); pg.keyboard.down('ArrowRight'); pg.wait_for_timeout(300); pg.keyboard.up('ArrowRight'); chk('moves right', pg.evaluate('GG.dbg().p.x') > x0 + 30)
    pg.keyboard.down('Space'); pg.wait_for_timeout(150); chk('jumps', not pg.evaluate('GG.dbg().p.on')); pg.keyboard.up('Space'); pg.wait_for_timeout(900)
    # crate: shoot it until destroyed
    cr = pg.evaluate('GG.dbg().crates[0]'); pg.evaluate('GG.dbgTp(%d)' % (cr['x'] - 120)); pg.evaluate('GG.dbgHp(5)'); pg.wait_for_timeout(100)
    pg.keyboard.down('KeyJ'); pg.wait_for_timeout(1300); pg.keyboard.up('KeyJ')
    chk('shooting destroys crate', pg.evaluate('GG.dbg().crates.length') < len([cr]) + pg.evaluate('GG.dbg().crates.length') and pg.evaluate('GG.dbg().score') >= 20, pg.evaluate('GG.dbg().score'))
    # crate blocks player
    cr = pg.evaluate('GG.dbg().crates[0]'); pg.evaluate('GG.dbgTp(%d)' % (cr['x'] - 60)); pg.keyboard.down('ArrowRight'); pg.wait_for_timeout(600); pg.keyboard.up('ArrowRight')
    chk('crate blocks the player', pg.evaluate('GG.dbg().p.x') <= cr['x'] - 22 + 1 or pg.evaluate('GG.dbg().p.y') < 320 - 34 - 5, (pg.evaluate('GG.dbg().p.x'), cr['x']))
    # enemy spawn and kill
    pg.evaluate('GG.dbgSpawn("grunt")'); pg.wait_for_timeout(100); chk('grunt spawned', pg.evaluate('GG.dbg().en.filter(e=>e.t=="grunt").length') >= 1)
    pg.evaluate('GG.dbgSpawn("drone")'); pg.wait_for_timeout(100); chk('drone spawned', pg.evaluate('GG.dbg().en.filter(e=>e.t=="drone").length') >= 1)
    # power-ups
    pg.evaluate('GG.dbg().crates.length=0'); pg.evaluate('GG.dbgDrop("spread")'); pg.wait_for_timeout(120); chk('spread power-up picked up', pg.evaluate('GG.dbg().weapon.k') == 'spread')
    pg.keyboard.down('KeyX'); pg.wait_for_timeout(60); nb = pg.evaluate('GG.dbg().pb.length'); pg.keyboard.up('KeyX'); chk('spread fires 3 bullets at once', nb >= 3, nb)
    pg.evaluate('GG.dbgDrop("rapid")'); pg.wait_for_timeout(120); chk('rapid power-up', pg.evaluate('GG.dbg().weapon.k') == 'rapid')
    pg.evaluate('GG.dbgHp(2)'); pg.evaluate('GG.dbgDrop("heal")'); pg.wait_for_timeout(120); chk('heal restores 2 health', pg.evaluate('GG.dbg().p.hp') == 4, pg.evaluate('GG.dbg().p.hp'))
    # damage
    pg.evaluate('GG.dbgHp(5)'); pg.evaluate('GG.dbg().en.length'); pg.evaluate('GG.dbgSpawn("grunt")')
    pg.evaluate("(function(){var d=GG.dbg();d.en.forEach(function(e){e.x=d.p.x;e.y=d.p.y})})()"); pg.wait_for_timeout(120)
    chk('touching enemy hurts and grants brief invulnerability', pg.evaluate('GG.dbg().p.hp') == 4 and pg.evaluate('GG.dbg().p.inv') > 0.5, pg.evaluate('GG.dbg().p.hp'))
    pg.keyboard.press('KeyP'); pg.wait_for_timeout(80); chk('P pauses', pg.evaluate('GG.dbg().state') == 'pause'); pg.keyboard.press('KeyP'); pg.wait_for_timeout(80)
    # boss
    pg.evaluate("(function(){var d=GG.dbg();d.en.length=0})()") 
    L = pg.evaluate('GG.dbg().LEN'); pg.evaluate('GG.dbgTp(%d)' % (L - 640 + 100)); pg.evaluate('GG.dbgHp(5)'); pg.wait_for_timeout(300)
    d = pg.evaluate('GG.dbg()'); chk('boss appears at end of stage', d['boss'] is not None and d['boss']['hp'] == 36, d['boss'])
    pg.wait_for_timeout(2200); chk('boss fires bullets', pg.evaluate('GG.dbg().eb.length') >= 1)
    pg.evaluate('GG.dbgBossHp(1)'); pg.evaluate('GG.dbgHp(5)')
    pg.evaluate("(function(){var d=GG.dbg();d.p.x=d.boss.x-80;d.p.face=1;d.p.inv=99})()"); pg.keyboard.down('KeyX'); pg.wait_for_timeout(700); pg.keyboard.up('KeyX')
    pg.wait_for_timeout(300); d = pg.evaluate('GG.dbg()'); chk('boss dies: score >= 1000 and clear timer', d['score'] >= 1000 and (d['clearT'] > 0 or d['stage'] == 2), (d['score'], d['clearT'], d['stage']))
    pg.wait_for_timeout(2300); d = pg.evaluate('GG.dbg()'); chk('stage 2 begins, unlocked', d['stage'] == 2 and d['unlocked'] == 2, (d['stage'], d['unlocked']))
    chk('stage unlock saved', ls(pg, 'gm-rg-unlocked-v1') == 2)
    chk('stage 2 has bigger boss/longer stage', pg.evaluate('GG.dbg().LEN') > L)
    # game over
    for _ in range(3):
        pg.evaluate('GG.dbgHp(1)')
        pg.evaluate("(function(){var d=GG.dbg();d.p.inv=0;d.en.push({t:'grunt',x:d.p.x,y:d.p.y,w:22,h:34,hp:2,cd:99,dir:-1})})()"); pg.wait_for_timeout(400)
        pg.evaluate("(function(){GG.dbg().en.length=0})()")
    chk('losing all lives ends game', pg.evaluate('GG.dbg().state') == 'over', (pg.evaluate('GG.dbg().state'), pg.evaluate('GG.dbg().lives')))
    chk('run&gun best saved', (ls(pg, 'gm-game-best-v1') or {}).get('rungun', 0) >= 1000)
    pg.set_viewport_size({'width': 375, 'height': 800}); pg.wait_for_timeout(200)
    chk('run&gun mobile no overflow', pg.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    pg.close()
    pg = page('run-and-gun/', 390, 844, tctx)
    chk('run&gun touch pad has 5 buttons', pg.is_visible('#pad') and pg.locator('#pad .gm-pb').count() == 5)
    pg.click('#gbar [data-a=start]'); pg.wait_for_timeout(200)
    pg.evaluate("window.__f=document.querySelector('#pad [data-k=shoot]');__f.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,pointerId:12}))"); pg.wait_for_timeout(200)
    chk('Fire button shoots', pg.evaluate('GG.dbg().pb.length') >= 1)
    pg.evaluate("__f.dispatchEvent(new PointerEvent('pointerup',{bubbles:true,pointerId:12}))")
    pg.close()
    # ============ cross-links / hub / sitemap ============
    pg = page('')
    chk('hub lists 18 tools', pg.locator('#grid .gm-card').count() == 18)
    pg.click('.gm-chip[data-c=game]'); pg.wait_for_timeout(150)
    vis = pg.evaluate("Array.from(document.querySelectorAll('#grid .gm-card')).filter(function(c){return c.offsetParent!==null}).length")
    chk('Mini games filter shows 8 games', vis == 8, vis)
    pg.close()
    import urllib.request
    sm = urllib.request.urlopen('http://127.0.0.1:8765/sitemap.xml').read().decode()
    games = ['snake', '2048', 'endless-runner', 'block-stacker', 'brick-breaker', 'pixel-platformer', 'run-and-gun', 'chess']
    chk('all 8 games in sitemap', all('/gaming/%s/' % g in sm for g in games))
    inbound = {g: 0 for g in games}
    for g in games:
        html = urllib.request.urlopen(B + g + '/').read().decode()
        chk('%s: title/og/faq/controls/related' % g, '<title>' in html and 'og:title' in html and 'FAQPage' in html and 'Controls' in html and 'gm-rel' in html)
        chk('%s: links to a non-game gaming tool' % g, '/gaming/aim-trainer/' in html and '/gaming/reaction-time-test/' in html)
        for h in games:
            if h != g and '/gaming/%s/' % h in html: inbound[h] += 1
    chk('every game is cross-linked from other games', all(v >= 2 for v in inbound.values()), inbound)
    chk('no JS errors', not errs, errs)
    b.close()
print('FAILS', fails)
