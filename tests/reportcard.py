"""Report Card Maker: import (CSV and xlsx), validation, maths, PDF/ZIP output."""
import zipfile, io, re, os, sys
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
fails = []
def check(n, ok, d=''):
    print(('ok   ' if ok else 'FAIL ') + n, d if not ok else '')
    if not ok: fails.append(n)
XLSX = os.environ.get('RC_XLSX', '')
with sync_playwright() as p:
    b = p.chromium.launch(); c = b.new_context(accept_downloads=True, viewport={'width': 1280, 'height': 900}); c.add_init_script("localStorage.setItem('aop-consent','declined')")
    pg = c.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('http://127.0.0.1:8765/tools/report-card-maker/'); pg.wait_for_timeout(700)
    pg.evaluate('localStorage.clear()'); pg.reload(); pg.wait_for_timeout(600)
    check('h1 once', pg.locator('h1').count() == 1)
    pg.fill('#sName', 'Sunrise Public School'); pg.fill('#sYear', '2026-27')
    pg.click('#loadDemo'); pg.wait_for_timeout(500)
    check('6 sample students', pg.locator('#grid tbody tr').count() == 6)
    check('validation clean', 'look correct' in pg.inner_text('#issues'), pg.inner_text('#issues'))
    check('preview shows school', 'Sunrise Public School' in pg.inner_text('#prevBox'))
    # maths: set known marks
    pg.evaluate("""()=>{}""")
    r = pg.evaluate("""()=>{const RC=AOPReportCard,cfg=RC.defaults();cfg.subjects=[{name:'A',max:100},{name:'B',max:50}];
      const s=[{cls:'8',sec:'A',marks:{A:'90',B:'40'}},{cls:'8',sec:'A',marks:{A:'30',B:'45'}},{cls:'8',sec:'B',marks:{A:'90',B:'40'}},{cls:'8',sec:'A',marks:{A:'AB',B:'10'}}];
      const c=RC.compute(s,cfg);return c.map(x=>[x.total,x.maxTotal,Math.round(x.pct*10)/10,x.grade,x.result,x.rank])}""")
    check('totals and pct', r[0][:3] == [130, 150, 86.7] and r[0][3] == 'A' and r[0][4] == 'PASS', r)
    check('fail if a subject below pass', r[1][4] == 'FAIL' and r[3][4] == 'FAIL', r)
    check('rank within section', r[0][5] == 1 and r[2][5] == 1, r)
    # validation catches problems
    pg.fill('#grid tbody tr:nth-child(1) input[data-m="Mathematics"]', '150')
    pg.fill('#grid tbody tr:nth-child(2) input[data-k="roll"]', '1'); pg.wait_for_timeout(600)
    txt = pg.inner_text('#issues')
    check('marks above max flagged', 'must be between 0 and 100' in txt, txt)
    check('duplicate roll flagged', 'repeated' in txt, txt)
    check('download disabled with errors', pg.is_disabled('#dlAll') and pg.is_disabled('#dlZip'))
    pg.fill('#grid tbody tr:nth-child(1) input[data-m="Mathematics"]', '88'); pg.fill('#grid tbody tr:nth-child(2) input[data-k="roll"]', '2'); pg.wait_for_timeout(600)
    check('errors cleared', not pg.is_disabled('#dlAll'))
    # CSV import with mapping
    csv = 'Student,Roll,Class,Sec,English,Mathematics,Science,Social Science,Hindi,Computer\nLina Fox,1,7,C,80,70,60,50,40,90\nMax Pane,2,7,C,AB,x,60,50,40,90\n'
    pg.set_input_files('#upFile', files=[{'name': 'm.csv', 'mimeType': 'text/csv', 'buffer': csv.encode()}]); pg.wait_for_timeout(500)
    check('mapping panel shown', pg.locator('#mapBox select[data-mi]').count() == 10)
    check('auto-matched name', pg.input_value('#mapBox select[data-mi="0"]') == 'f:name')
    pg.click('#impGo'); pg.wait_for_timeout(600)
    check('imported 2', pg.locator('#grid tbody tr').count() == 2)
    check('bad mark flagged', 'not a number' in pg.inner_text('#issues'), pg.inner_text('#issues'))
    # xlsx import
    if XLSX and os.path.exists(XLSX):
        pg.set_input_files('#upFile', XLSX); pg.wait_for_timeout(800)
        check('xlsx read', pg.locator('#mapBox select[data-mi]').count() == 7, pg.inner_text('#impMsg'))
        pg.select_option('#mapBox select[data-mi="4"]', 'n'); pg.select_option('#mapBox select[data-mi="5"]', 'n'); pg.select_option('#mapBox select[data-mi="6"]', 'n')
        pg.click('#impGo'); pg.wait_for_timeout(600)
        check('xlsx students imported', pg.locator('#grid tbody tr').count() == 3 and 'AB' in pg.eval_on_selector_all('#grid input', 'els=>els.map(e=>e.value).join(",")'))
    # fix to clean demo data then outputs
    pg.click('#clearStu', ) if False else None
    pg.once('dialog', lambda d: d.accept()); pg.click('#loadDemo'); pg.wait_for_timeout(600)
    with pg.expect_download(timeout=90000) as d:
        pg.click('#dlZip')
    z = zipfile.ZipFile(d.value.path())
    names = z.namelist()
    check('zip has 6 pdfs', len(names) == 6 and all(n.endswith('.pdf') for n in names), names)
    pdf = z.read(names[0])
    check('pdf header and eof', pdf.startswith(b'%PDF-1.4') and pdf.rstrip().endswith(b'%%EOF'), pdf[:10])
    check('pdf has jpeg image', b'/DCTDecode' in pdf and len(pdf) > 40000, len(pdf))
    # a validity check on the jpeg inside: starts with FFD8
    i = pdf.find(b'stream\n', pdf.find(b'/DCTDecode')) + 7
    check('embedded jpeg valid', pdf[i:i+2] == b'\xff\xd8', pdf[i:i+4])
    check('no js errors', not errs, errs)
    # logo upload
    png = bytes.fromhex('89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4890000000d49444154789c6360f8cf00000301010018dd8db00000000049454e44ae426082')
    pg.set_input_files('#logoFile', files=[{'name': 'l.png', 'mimeType': 'image/png', 'buffer': png}]); pg.wait_for_timeout(500)
    check('logo shown on card', pg.locator('#prevBox .rc-logo').count() == 1)
    pg.set_viewport_size({'width': 390, 'height': 800}); pg.reload(); pg.wait_for_timeout(800)
    check('no overflow on mobile', pg.evaluate('document.documentElement.scrollWidth') <= 392, pg.evaluate('document.documentElement.scrollWidth'))
    b.close()
print('FAILS:', fails) if fails else print('done')
