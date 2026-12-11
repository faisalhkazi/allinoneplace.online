"""Career tools batch: CTC calculator, HRA and gratuity, typing test."""
from playwright.sync_api import sync_playwright
B = 'http://127.0.0.1:8765/tools/'
fails = []
def chk(n, c, info=''):
    print(('PASS ' if c else 'FAIL ') + n + ('' if c else ' -> ' + str(info)))
    if not c: fails.append(n)
with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1100, 'height': 1000}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    def go(s): pg.goto(B + s + '/'); pg.wait_for_timeout(250)
    def setv(sel, v): pg.fill(sel, str(v)); pg.dispatch_event(sel, 'input')
    txt = lambda s: pg.inner_text(s)
    # ---- CTC
    go('ctc-to-in-hand-salary-calculator')
    t = txt('#out'); chk('ctc default PT 2500: 96,192 a month', '96,192' in t, t[:120]); pg.select_option('#pt', '0'); t = txt('#out'); chk('ctc 12L new regime: 96,400 a month, zero tax', '96,400' in t and '₹0' in t, t[:300])
    setv('#ctc', 2000000); t = txt('#out'); chk('ctc 20L new: 1,47,408', '1,47,408' in t, t[:200]); chk('ctc 20L tax 1,87,907', '1,87,907' in t)
    pg.click('#reg button[data-r=old]'); t = txt('#out'); chk('ctc 20L old: 1,29,740', '1,29,740' in t, t[:200])
    chk('old deductions box visible', pg.is_visible('#oldbox'))
    chk('compare note present', 'regime your monthly in-hand would be' in txt('#out'))
    # old regime with deductions lowers tax
    setv('#c80', 150000); setv('#d80', 25000); t2 = txt('#out'); chk('deductions change result', t2 != t)
    pg.click('#reg button[data-r=new]'); setv('#var', 300000); t = txt('#out'); chk('variable shown separately', 'Variable after tax' in t and 'average take-home' in t, t[:200])
    setv('#basicp', 90); setv('#hrap', 90); chk('too-high basic+HRA error', 'add up to more' in txt('#err'), txt('#err'))
    setv('#basicp', 40); setv('#hrap', 50); setv('#var', 3000000); chk('variable > CTC error', 'cannot be more' in txt('#err'))
    setv('#var', 0); setv('#ctc', 0); chk('empty ctc error', 'Enter your annual CTC' in txt('#err'))
    # ---- HRA / gratuity
    go('hra-exemption-gratuity-calculator')
    t = txt('#out'); chk('hra metro 13,000 a month', '₹13,000' in t and '1,56,000' in t, t[:300])
    pg.select_option('#hc', '0.4'); t = txt('#out'); chk('hra non-metro same (rent rule)', '₹13,000' in t)
    setv('#hr', 40000); t = txt('#out'); chk('hra capped by 40% of basic: 20,000 (actual HRA)', '₹20,000' in t)
    setv('#hh', 30000); t = txt('#out'); chk('hra capped by 40%: 20,000', 'limited by 40% of basic' in t, t[-200:])
    pg.click('#mode button[data-m=grat]'); t = txt('#out'); chk('gratuity 8y3m: 2,30,769', '2,30,769' in t, t[:200])
    setv('#gm', 7); t = txt('#out'); chk('gratuity 8y7m rounds up to 9: 2,59,615', '2,59,615' in t, t[:200])
    setv('#gy', 3); t = txt('#out'); chk('3 years not eligible', 'Not yet eligible' in t)
    pg.check('#gx'); t = txt('#out'); chk('fixed-term exception eligible', 'Not yet eligible' not in t)
    pg.uncheck('#gx'); setv('#gy', 8); setv('#gm', 0); pg.select_option('#gc', 'no'); t = txt('#out'); chk('not covered 15/30: 2,00,000', '2,00,000' in t, t[:200])
    setv('#gb', 500000); pg.select_option('#gc', 'yes'); setv('#gy', 30); t = txt('#out'); chk('gratuity capped at 20 lakh', '20,00,000' in t and 'statutory ceiling' in t, t[:300])
    # ---- Typing test
    pg.close()
    pg = b.new_page(viewport={'width': 1100, 'height': 1000}); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.clock.install()
    pg.goto(B + 'typing-speed-test/'); pg.wait_for_timeout(250)
    words = [w.strip() for w in txt('#words').split() if w.strip()]
    chk('typing text loaded', len(words) > 150, len(words))
    pg.click('#inp')
    sample = words[:10] + ['wrongxx']
    pg.keyboard.type(' '.join(sample))
    chk('word highlight ok/bad', pg.locator('.tw.ok').count() == 10 and pg.locator('.tw.cur').count() == 1)
    pg.clock.fast_forward(61000); pg.wait_for_timeout(200)
    t = txt('#out'); typed = ' '.join(sample)
    gross = len(typed) / 5; net = gross - 1
    chk('typing result net WPM', ('%.1f WPM' % net) in t, t[:200]); chk('gross WPM', ('%.1f' % gross) in t)
    chk('typing disabled after finish', pg.is_disabled('#inp'))
    chk('wrong word listed', 'wrongxx' in txt('#out') or pg.locator('#out details').count() == 1)
    # restart + exam mode
    pg.click('#again'); chk('restart enables input', not pg.is_disabled('#inp'))
    pg.check('#exam'); chk('exam options visible', pg.is_visible('#exbox'))
    pg.click('#inp'); pg.keyboard.type('abc '); pg.keyboard.press('Backspace')
    chk('backspace locked after finished word', pg.input_value('#inp') == 'abc ', pg.input_value('#inp'))
    pg.keyboard.type('de'); pg.keyboard.press('Backspace'); chk('backspace allowed inside current word', pg.input_value('#inp') == 'abc d')
    pg.click('#again'); pg.click('#inp')
    w0 = words[0]; half = w0.upper() if w0.upper() != w0 else w0.lower()
    pg.keyboard.type(half + ' ' + words[1]); pg.clock.fast_forward(61000); pg.wait_for_timeout(200)
    t = txt('#out'); chk('exam: half mistake counted', '1 half mistakes' in t and '0 full' in t, t[:400])
    chk('exam: pass/target line', 'against your targets' in t)
    pg.close()
    chk('no page errors', not errs, errs)
    b.close()
print('FAILS', fails)
