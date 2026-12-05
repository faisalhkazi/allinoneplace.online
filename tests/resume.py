"""Resume builder: 100 unique templates, live preview, ATS-safe markup, DOCX/TXT export, persistence."""
import sys, zipfile, io, re
from playwright.sync_api import sync_playwright
fails = []
def check(n, ok, d=''):
    print(('ok   ' if ok else 'FAIL ') + n, d if not ok else '')
    if not ok: fails.append(n)
with sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(accept_downloads=True, viewport={'width': 1280, 'height': 900}); pg = ctx.new_page()
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('http://127.0.0.1:8765/resume-builder.html'); pg.wait_for_timeout(800)
    check('no JS errors', not errs, errs)
    check('h1 once', pg.locator('h1').count() == 1)
    check('100 templates', pg.evaluate('AOPResume.TEMPLATES.length') == 100)
    check('templates unique', pg.evaluate('new Set(AOPResume.TEMPLATES.map(t=>t.layout+t.color+t.font)).size') == 100)
    check('preview has name', 'alex morgan' in pg.inner_text('#pv').lower())
    # ATS-safe markup in every template
    bad = pg.evaluate('''()=>{const bad=[];AOPResume.TEMPLATES.forEach(t=>{const h=AOPResume.render(AOPResume.SAMPLE,t);
      if(/<(table|img|svg|canvas|input|iframe)\\b/i.test(h))bad.push(t.n)});return bad}''')
    check('no tables/images/icons in any template', not bad, bad)
    # live edit
    pg.fill('#f_name', 'Zed Tester'); pg.wait_for_timeout(300)
    check('live preview updates', 'zed tester' in pg.inner_text('#pv').lower())
    pg.select_option('#tplSel', '37'); pg.wait_for_timeout(200)
    check('template switch', pg.evaluate("document.querySelector('#pv .rs').getAttribute('data-h')") is not None)
    # persistence
    pg.reload(); pg.wait_for_timeout(600)
    check('data persists', 'zed tester' in pg.inner_text('#pv').lower() and pg.input_value('#tplSel') == '37')
    # add / remove job
    pg.click('[data-add="experience"]'); check('add job', pg.locator('[data-rm^="experience."]').count() == 3)
    pg.click('[data-rm="experience.2"]'); check('remove job', pg.locator('[data-rm^="experience."]').count() == 2)
    # downloads
    with pg.expect_download() as d: pg.click('#dlDocx')
    path = d.value.path(); z = zipfile.ZipFile(path)
    check('docx zip valid', z.testzip() is None and 'word/document.xml' in z.namelist())
    import xml.dom.minidom as m
    ok = True
    for n in z.namelist():
        try: m.parseString(z.read(n))
        except Exception as e: ok = False; print(n, e)
    check('docx xml well-formed', ok)
    check('docx has text', 'zed tester' in z.read('word/document.xml').decode().lower())
    with pg.expect_download() as d: pg.click('#dlTxt')
    check('txt content', 'ZED TESTER' not in open(d.value.path()).read() and 'Zed Tester' in open(d.value.path()).read())
    # every template builds a valid docx
    res = pg.evaluate('''async()=>{let bad=[];for(const t of AOPResume.TEMPLATES){const b=AOPResume.docxBlob(AOPResume.SAMPLE,t);if(!b||b.size<1500)bad.push(t.n)}return bad}''')
    check('all docx build', not res, res)
    # gallery
    pg.evaluate("document.getElementById('templates').scrollIntoView()"); pg.wait_for_timeout(800)
    check('gallery renders thumbnails', pg.locator('.rb-tw .rs').count() >= 6, pg.locator('.rb-tw .rs').count())
    pg.click('#more'); check('show more', pg.locator('.rb-t').count() == 24)
    pg.click('.chip[data-l="tech"]'); check('layout filter', pg.locator('.rb-t').count() == 9 or pg.locator('.rb-t').count() == 8, pg.locator('.rb-t').count())
    pg.click('.rb-t [data-use]'); pg.wait_for_timeout(300)
    check('use template', pg.input_value('#tplSel') != '37')
    # mobile
    pg.set_viewport_size({'width': 390, 'height': 800}); pg.reload(); pg.wait_for_timeout(700)
    check('no horizontal overflow (mobile)', pg.evaluate('document.documentElement.scrollWidth') <= 392, pg.evaluate('document.documentElement.scrollWidth'))
    b.close()
print('FAILS:', fails) if fails else print('done')
