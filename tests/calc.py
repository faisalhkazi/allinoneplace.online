"""Scientific calculator regression: multi-digit numbers and common functions."""
from playwright.sync_api import sync_playwright
fails = []
with sync_playwright() as p:
    b = p.chromium.launch(); c = b.new_context(); c.add_init_script("localStorage.setItem('aop-consent','declined')")
    pg = c.new_page(); pg.goto('http://127.0.0.1:8765/calculator.html'); pg.wait_for_timeout(500)
    B = lambda a, v=None: pg.locator('[data-action=%s]%s' % (a, '[data-value="%s"]' % v if v else '')).first.click()
    D = lambda s: [('digit', ch) if ch.isdigit() else ('decimal', None) for ch in s]
    T = [('12*34', D('12') + [('operator', '*')] + D('34'), '408'),
         ('sin(30)', [('function', 'sin')] + D('30') + [('insert', ')')], '0.5'),
         ('2sin(30)', D('2') + [('function', 'sin')] + D('30') + [('insert', ')')], '1'),
         ('(2+3)4', [('insert', '(')] + D('2') + [('operator', '+')] + D('3') + [('insert', ')')] + D('4'), '20'),
         ('100/8', D('100') + [('operator', '/')] + D('8'), '12.5'),
         ('5!', D('5') + [('factorial', None)], '120')]
    for name, seq, exp in T:
        B('clear')
        for a, v in seq: B(a, v)
        B('equals'); r = pg.inner_text('.calc-current')
        print(('ok   ' if r == exp else 'FAIL ') + name, r, '' if r == exp else 'want ' + exp)
        if r != exp: fails.append(name)
    b.close()
print('FAILS:', fails) if fails else print('done')
