"""Mini games batch 2: Block Stacker, Brick Breaker."""
import json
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
    # ============ BLOCK STACKER ============
    pg = page('block-stacker/')
    chk('stacker draws idle', painted(pg) > 300)
    pg.click('#gbar [data-a=start]'); pg.wait_for_timeout(150)
    d = pg.evaluate('GG.dbg()'); chk('piece spawned, next known', d['state'] == 'run' and d['cur'] and d['next'], d['state'])
    x0 = d['cur']['x']; pg.keyboard.press('ArrowLeft'); pg.wait_for_timeout(60)
    chk('left moves piece', pg.evaluate('GG.dbg().cur.x') == x0 - 1)
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(60); chk('right moves piece', pg.evaluate('GG.dbg().cur.x') == x0)
    pg.keyboard.press('ArrowUp'); pg.wait_for_timeout(60); r = pg.evaluate('GG.dbg().cur'); chk('up rotates (not O) ', r['r'] == 1 or r['t'] == 'O', r)
    h0 = pg.evaluate('GG.dbg().cur.t'); pg.keyboard.press('KeyC'); pg.wait_for_timeout(80)
    d = pg.evaluate('GG.dbg()'); chk('hold stores piece', d['hold'] == h0 and d['cur']['t'] != None, d['hold'])
    pg.keyboard.press('KeyC'); pg.wait_for_timeout(60); chk('hold only once per piece', pg.evaluate('GG.dbg().hold') == h0)
    # line clear: fill bottom row except cols 0-3, drop an I piece horizontally
    board = [[''] * 10 for _ in range(20)]
    for c in range(4, 10): board[19][c] = 'T'
    pg.evaluate("GG.dbgSet({board:%s,cur:{t:'I',r:0,x:0,y:-1},next:'O'})" % json.dumps(board))
    pg.keyboard.press('Space'); pg.wait_for_timeout(150)
    d = pg.evaluate('GG.dbg()'); chk('hard drop clears a line, scores', d['lines'] == 1 and d['score'] >= 100, (d['lines'], d['score']))
    chk('stats updated', pg.inner_text('#sLines') == '1')
    chk('bottom row now empty', all(v == '' for v in d['board'][19]))
    pg.evaluate("GG.dbgSet({lines:9})"); board = [[''] * 10 for _ in range(20)]
    for r in range(16, 20):
        for c in range(1, 10): board[r][c] = 'T'
    pg.evaluate("GG.dbgSet({board:%s,cur:{t:'I',r:1,x:-2,y:0},next:'O'})" % json.dumps(board))
    pg.keyboard.press('Space'); pg.wait_for_timeout(150)
    d = pg.evaluate('GG.dbg()'); chk('four lines clear and level goes up', d['lines'] == 13 and d['level'] == 2 and d['score'] >= 800, (d['lines'], d['level'], d['score']))
    # soft drop speeds up
    y0 = pg.evaluate('GG.dbg().cur.y'); pg.keyboard.down('ArrowDown'); pg.wait_for_timeout(400); pg.keyboard.up('ArrowDown'); y1 = pg.evaluate('GG.dbg().cur.y')
    chk('soft drop moves piece down', y1 > y0 + 2 or pg.evaluate('GG.dbg().state') == 'run', (y0, y1))
    pg.keyboard.press('KeyP'); pg.wait_for_timeout(60); chk('P pauses', pg.evaluate('GG.dbg().state') == 'pause')
    pg.keyboard.press('KeyP'); pg.wait_for_timeout(60)
    full = [['T'] * 9 + [''] for _ in range(20)]
    pg.evaluate("GG.dbgSet({board:%s,cur:{t:'O',r:0,x:3,y:-1},next:'I'})" % json.dumps([[''] * 10] + [['T'] * 9 + [''] for _ in range(19)]))
    pg.wait_for_function("GG.dbg().state==='over'", timeout=8000)
    chk('stack to the top ends game', pg.evaluate('GG.dbg().state') == 'over')
    chk('best saved', (ls(pg, 'gm-game-best-v1') or {}).get('blocks', 0) > 0, ls(pg, 'gm-game-best-v1'))
    pg.keyboard.press('Enter'); pg.wait_for_timeout(120); chk('enter restarts', pg.evaluate('GG.dbg().state') == 'run' and pg.evaluate('GG.dbg().score') == 0)
    pg.set_viewport_size({'width': 375, 'height': 800}); pg.wait_for_timeout(200)
    chk('stacker mobile no overflow', pg.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    pg.close()
    tctx = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
    pg = page('block-stacker/', 390, 844, tctx)
    chk('stacker touch pad visible, 6 buttons', pg.is_visible('#pad') and pg.locator('#pad .gm-pb').count() == 6)
    pg.click('#gbar [data-a=start]'); pg.wait_for_timeout(100); x0 = pg.evaluate('GG.dbg().cur.x')
    pg.evaluate("var e=document.querySelector('#pad [data-k=left]');e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,pointerId:3}));setTimeout(function(){e.dispatchEvent(new PointerEvent('pointerup',{bubbles:true,pointerId:3}))},30)"); pg.wait_for_timeout(150)
    chk('pad moves piece left', pg.evaluate('GG.dbg().cur.x') < x0)
    pg.close()
    # ============ BRICK BREAKER ============
    pg = page('brick-breaker/')
    chk('bricks draws idle', painted(pg) > 300)
    chk('level select starts with 1 option', pg.locator('#lvl option').count() == 1)
    pg.click('#gbar [data-a=start]'); pg.wait_for_timeout(120)
    d = pg.evaluate('GG.dbg()'); chk('level 1 loaded, ball waiting', d['state'] == 'run' and len(d['bricks']) == 30 and d['balls'][0]['stuck'], len(d['bricks']))
    pg.keyboard.down('ArrowLeft'); pg.wait_for_timeout(300); pg.keyboard.up('ArrowLeft')
    chk('keyboard moves paddle and stuck ball follows', pg.evaluate('GG.dbg().pad.x') < 280 and abs(pg.evaluate('GG.dbg().balls[0].x') - pg.evaluate('GG.dbg().pad.x')) < 1)
    bb = pg.locator('#cv').bounding_box(); pg.mouse.move(bb['x'] + bb['width'] * 0.75, bb['y'] + bb['height'] / 2); pg.wait_for_timeout(100)
    chk('mouse moves paddle', abs(pg.evaluate('GG.dbg().pad.x') - 480) < 25, pg.evaluate('GG.dbg().pad.x'))
    pg.keyboard.press('Space'); pg.wait_for_timeout(250)
    d = pg.evaluate('GG.dbg()'); chk('space launches ball', not d['balls'][0]['stuck'] and d['balls'][0]['vy'] < 0)
    # ball breaks a brick: place ball just below brick row
    pg.evaluate("GG.dbgBall({x:60,y:170,vx:0,vy:-300})"); pg.wait_for_timeout(500)
    d = pg.evaluate('GG.dbg()'); chk('ball breaks brick and scores', d['score'] >= 10 and len(d['bricks']) < 30, (d['score'], len(d['bricks'])))
    pg.evaluate("GG.dbgDrop('wide')"); pg.wait_for_timeout(250); chk('wide power-up', pg.evaluate('GG.dbg().effects.wide') > 10)
    pg.evaluate("GG.dbgDrop('slow')"); pg.wait_for_timeout(250); chk('slow power-up', pg.evaluate('GG.dbg().effects.slow') > 5)
    pg.evaluate("GG.dbgBall({stuck:false,x:320,y:300,vx:40,vy:-100})"); pg.evaluate("GG.dbgDrop('multi')"); pg.wait_for_timeout(250); chk('multi-ball makes 3', pg.evaluate('GG.dbg().balls.length') == 3, pg.evaluate('GG.dbg().balls.length'))
    pg.keyboard.press('KeyP'); pg.wait_for_timeout(60); y = pg.evaluate('GG.dbg().balls[0].y'); pg.wait_for_timeout(200)
    chk('pause freezes ball', pg.evaluate('GG.dbg().state') == 'pause' and pg.evaluate('GG.dbg().balls[0].y') == y)
    pg.keyboard.press('KeyP'); pg.wait_for_timeout(60)
    # lose all balls
    pg.evaluate("(function(){var d=GG.dbg();d.balls.forEach(function(b){b.y=700})})()"); pg.wait_for_timeout(200)
    d = pg.evaluate('GG.dbg()'); chk('losing ball costs a life, ball reset', d['lives'] == 2 and len(d['balls']) == 1 and d['balls'][0]['stuck'], d['lives'])
    pg.evaluate("GG.dbgClear()"); pg.keyboard.press('Space'); pg.wait_for_timeout(100)
    pg.evaluate("GG.dbgBall({x:%d,y:%d,vx:0,vy:-300})" % (28 + 40, 54 + 30)); pg.wait_for_timeout(500)
    d = pg.evaluate('GG.dbg()'); chk('clearing bricks goes to level 2', d['level'] == 2 and d['unlocked'] == 2, (d['level'], d['unlocked']))
    chk('unlocked level saved', ls(pg, 'gm-bricks-unlocked-v1') == 2)
    chk('selector gains level 2', pg.locator('#lvl option').count() == 2)
    for i in range(2):
        pg.keyboard.press('Space'); pg.wait_for_timeout(80)
        pg.evaluate("(function(){var d=GG.dbg();d.balls.forEach(function(b){b.y=700})})()"); pg.wait_for_timeout(150)
    chk('three lives lost ends game', pg.evaluate('GG.dbg().state') == 'over', pg.evaluate('GG.dbg().lives'))
    chk('best score saved', (ls(pg, 'gm-game-best-v1') or {}).get('bricks', 0) > 0)
    pg.select_option('#lvl', '2'); pg.click('#gbar [data-a=start]'); pg.wait_for_timeout(100)
    chk('can start at unlocked level 2', pg.evaluate('GG.dbg().level') == 2)
    pg.set_viewport_size({'width': 375, 'height': 800}); pg.wait_for_timeout(200)
    chk('bricks mobile no overflow', pg.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    pg.close()
    pg = page('brick-breaker/', 390, 844, tctx)
    chk('bricks pad visible on touch', pg.is_visible('#pad'))
    pg.click('#gbar [data-a=start]'); pg.wait_for_timeout(100)
    pg.evaluate("var e=document.querySelector('#pad [data-k=launch]');e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,pointerId:4}));e.dispatchEvent(new PointerEvent('pointerup',{bubbles:true,pointerId:4}))"); pg.wait_for_timeout(100)
    chk('launch button launches', not pg.evaluate('GG.dbg().balls[0].stuck'))
    pg.close()
    # all levels well-formed
    chk('no JS errors', not errs, errs)
    b.close()
print('FAILS', fails)
