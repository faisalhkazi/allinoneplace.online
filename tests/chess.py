"""Chess: move generation (perft), rules, computer opponent, UI."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8765/gaming/chess/'; F=[]
def chk(n,c,d=''):
    print(('ok   ' if c else 'FAIL ')+n,'' if c else d)
    if not c: F.append(n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1280,'height':1100}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B); pg.wait_for_selector('.ch-sq .pc')
    # published perft node counts
    for nm,fen,d,n in [('start','rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq -',4,197281),
        ('castling/pins','r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq -',3,97862),
        ('en passant','8/2p5/3p4/KP5r/1R3p1k/8/4P1P1/8 w - -',4,43238),
        ('promotion','rnbq1k1r/pp1Pbppp/2p5/8/2B5/8/PPP1NnPP/RNBQK2R w KQ -',3,62379)]:
        got=pg.evaluate('a=>CHESS.perft(CHESS.fromFen(a[0]),a[1])',[fen,d]); chk('perft '+nm,got==n,(got,n))
    def sq(s): pg.click('.ch-sq[data-sq=%s]'%s)
    def st(): return pg.evaluate('CHESS.state()')
    pg.click('#mode [data-v=two]')
    for a,c in [('f2','f3'),('e7','e5'),('g2','g4'),('d8','h4')]: sq(a); sq(c)
    s=st(); chk("fool's mate",s['over']=='Checkmate. Black wins.' and s['moves'][-1]=='Qh4#',s)
    pg.click('#chUndo'); chk('undo after mate',st()['over']=='' and len(st()['moves'])==3)
    pg.click('#chNew'); sq('e2'); sq('e5'); chk('illegal move refused',st()['moves']==[])
    pg.evaluate("CHESS.load('7k/5Q2/6K1/8/8/8/8/8 b - - 0 1')"); chk('stalemate',st()['over']=='Stalemate. Draw.')
    pg.evaluate("CHESS.load('7k/8/6K1/8/8/8/8/8 w - - 0 1')"); chk('bare kings draw','Draw' in st()['over'])
    pg.click('#chNew')
    for a,c in [('g1','f3'),('g8','f6'),('f3','g1'),('f6','g8')]*2: sq(a); sq(c)
    chk('threefold repetition','threefold' in st()['over'],st()['over'])
    pg.evaluate("CHESS.load('8/P6k/8/8/8/8/7K/8 w - - 0 1')"); sq('a7'); sq('a8'); chk('promotion chooser',pg.is_visible('#chPromo'))
    pg.click('#chPromo [data-p=n]'); chk('underpromotion',st()['moves']==['a8=N'],st()['moves'])
    for l in (2,3,4):
        m=pg.evaluate("CHESS.think('6k1/5ppp/8/8/8/8/5PPP/4R1K1 w - - 0 1',%d)"%l)
        chk('level %d finds mate in one'%l,m=='e1e8',m)
    pg.click('#mode [data-v=cpu]'); pg.click('#level [data-v="4"]'); sq('e2'); sq('e4')
    pg.wait_for_function('CHESS.state().moves.length===2',timeout=12000); chk('computer replies',True)
    pg.click('#chUndo'); chk('undo takes back both',st()['moves']==[])
    pg.click('#side [data-v=b]'); pg.wait_for_function('CHESS.state().moves.length===1',timeout=12000); chk('computer opens as White',st()['turn']=='b')
    pg.screenshot(path='/tmp/claude-1000/-home-faisal-website/3330c40a-9675-4d01-a6a8-4d7d96a67d83/scratchpad/chess.png')
    pg.set_viewport_size({'width':390,'height':800}); chk('mobile no overflow',pg.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    chk('no errors',not errs,errs); b.close()
print('FAILS',F)
