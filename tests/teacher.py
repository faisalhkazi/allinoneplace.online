"""Teacher Toolkit tools: each loads without errors and does its core job."""
import io, zipfile
from playwright.sync_api import sync_playwright
fails = []; B = 'http://127.0.0.1:8765/tools/'
def chk(name, ok, info=''):
    print(('ok   ' if ok else 'FAIL ') + name, '' if ok else info)
    if not ok: fails.append(name)
NAMES = 'Aisha Khan\nRahul Patil\nSara Shaikh\nVikram Rao\nMeena Iyer\nJohn Dsouza'
with sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(accept_downloads=True); ctx.add_init_script("localStorage.setItem('aop-consent','declined')")
    errs = []
    def page(slug):
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(slug + ': ' + str(e)))
        pg.on('dialog', lambda d: d.accept())
        pg.goto(B + slug + '/'); pg.wait_for_timeout(500); return pg
    def roster(pg):
        pg.fill('#ros_t', NAMES); pg.click('#ros_s'); pg.wait_for_timeout(200)
    # attendance
    pg = page('attendance-register'); roster(pg)
    pg.click('[data-all="1"]'); pg.click('[data-n="0"][data-d="2"]'); pg.click('[data-n="1"][data-d="2"]'); pg.click('[data-n="1"][data-d="2"]')
    t = pg.inner_text('#tbl'); chk('attendance rows', 'Aisha Khan' in t and 'Rahul Patil' in t)
    r1 = pg.locator('#tbl tr').nth(1).inner_text().replace('\n', ' ')
    chk('attendance percent', '100%' in r1 or '100' in r1, r1[-30:])
    with pg.expect_download() as d: pg.click('#csv')
    chk('attendance csv', d.value.suggested_filename.startswith('attendance-'))
    # marks
    pg = page('marks-grade-calculator'); roster(pg)
    pg.fill('#subs', 'Maths, English'); pg.fill('#max', '100')
    pg.fill('[data-n="0"][data-s="0"]', '90'); pg.fill('[data-n="0"][data-s="1"]', '80')
    pg.fill('[data-n="1"][data-s="0"]', '50'); pg.fill('[data-n="1"][data-s="1"]', '20')
    pg.fill('[data-n="2"][data-s="0"]', '70'); pg.fill('[data-n="2"][data-s="1"]', 'AB')
    r = [pg.locator('#tbl tr').nth(i).inner_text().replace('\n', ' ') for i in (1, 2, 3)]
    chk('marks pass+grade', '170' in r[0] and '85.0' in r[0] and 'A2' in r[0] and 'Pass' in r[0] and r[0].rstrip().endswith('1'), r[0])
    chk('marks fail', 'Fail' in r[1], r[1]); chk('marks absent', 'Incomplete' in r[2], r[2])
    # timetable
    pg = page('timetable-maker'); pg.fill('[data-c="0_0"]', 'Maths')
    pg.check('[data-b="3"]'); pg.wait_for_timeout(200)
    chk('timetable cell + break', pg.input_value('[data-c="0_0"]') == 'Maths' and 'Break' in pg.inner_text('#tbl'))
    with pg.expect_download() as d: pg.click('#csv')
    chk('timetable csv', d.value.path() is not None)
    # seating
    pg = page('seating-chart-maker'); roster(pg); pg.click('#shuf'); pg.wait_for_timeout(200)
    seated = pg.evaluate("[].map.call(document.querySelectorAll('#room select'),s=>s.value).filter(Boolean)")
    chk('seating all seated uniquely', len(seated) == 6 and len(set(seated)) == 6, seated)
    first = pg.evaluate("document.querySelector('#room select').value")
    pg.check('#room input[type=checkbox]:not([disabled]) >> nth=0'); pg.click('#shuf'); pg.wait_for_timeout(200)
    chk('seating lock keeps seat', pg.evaluate("document.querySelector('#room select').value") == first)
    # picker
    pg = page('random-student-picker'); roster(pg)
    got = []
    for _ in range(6):
        pg.click('#go'); pg.wait_for_timeout(1300); got.append(pg.inner_text('#who'))
    chk('picker no repeats in a round', len(set(got)) == 6, got)
    pg.click('[data-m=team]'); pg.fill('#nt', '3'); pg.click('#mk')
    chk('teams of two', pg.locator('#teams .tt-card').count() == 3 and pg.locator('#teams li').count() == 6)
    # timer
    pg = page('classroom-timer'); pg.fill('#mm', '0'); pg.fill('#ss', '2'); pg.click('#go'); pg.wait_for_timeout(2600)
    chk('timer reaches zero', 'up' in pg.inner_text('#state').lower() and pg.inner_text('#disp') == '00:00', pg.inner_text('#disp'))
    pg.click('[data-m=up]'); pg.click('#go'); pg.wait_for_timeout(1300); pg.click('#go')
    chk('stopwatch counts', pg.inner_text('#disp') in ('00:01', '00:02'), pg.inner_text('#disp'))
    # certificate
    pg = page('certificate-maker'); roster(pg); pg.fill('#sch', 'Test School')
    chk('certificate preview', 'Aisha Khan' in pg.inner_text('#pv'))
    with pg.expect_download(timeout=60000) as d: pg.click('#zip')
    z = zipfile.ZipFile(d.value.path()); nm = z.namelist()
    chk('certificate zip', len(nm) == 6 and all(z.read(n)[:5] == b'%PDF-' for n in nm), nm)
    # fee receipt
    pg = page('fee-receipt-maker'); pg.fill('[data-k=a][data-i="0"]', '12500'); pg.fill('[data-k=a][data-i="1"]', '1,234.50'); pg.wait_for_timeout(200)
    t = pg.inner_text('#pv'); chk('fee words', 'Thirteen Thousand Seven Hundred Thirty Four' in t and 'Fifty Paise' in t, t[-200:])
    chk('fee indian format', '13,734.50' in t, t[-200:])
    pg.fill('#no', '7'); pg.click('#nxt'); chk('fee next number', pg.input_value('#no') == '8')
    # rubric
    pg = page('rubric-maker'); pg.click('[data-pk="0_0"]'); pg.click('[data-pk="1_1"]')
    chk('rubric total', pg.inner_text('#sum').replace('\n', ' ').startswith('7 / 12'), pg.inner_text('#sum'))
    # word search + crossword
    pg = page('word-search-maker'); pg.fill('#words', 'PLANET\nORBIT\nGRAVITY\nSUN\nMOON'); pg.click('#mk'); pg.wait_for_timeout(200)
    grid = pg.evaluate("[].map.call(document.querySelectorAll('#pv table td'),t=>t.textContent).join('')")
    chk('wordsearch built', len(grid) == 144 and 'placed' in pg.inner_text('#msg'), pg.inner_text('#msg'))
    pg.click('[data-m=cw]'); pg.fill('#words', 'PLANET - A body that orbits a star\nORBIT - Path around the sun\nSUN - Our star\nMOON - Earth satellite'); pg.click('#mk'); pg.wait_for_timeout(200)
    chk('crossword built', pg.locator('#pv li').count() >= 3 and 'placed' in pg.inner_text('#msg'), pg.inner_text('#msg'))
    # progress
    pg = page('student-progress-tracker'); roster(pg); pg.fill('#tn', 'T1'); pg.fill('#tm', '20'); pg.click('#addT'); pg.fill('#tn', 'T2'); pg.click('#addT')
    ids = pg.evaluate("[].map.call(document.querySelectorAll('[data-n=\"0\"]'),i=>i.dataset.t)")
    pg.fill('[data-n="0"][data-t="%s"]' % ids[0], '10'); pg.fill('[data-n="0"][data-t="%s"]' % ids[1], '19')
    r = pg.locator('#tbl tr').nth(1).inner_text().replace('\n', ' ')
    chk('progress avg/change', '72.5%' in r and '+45.0' in r and 'On track' in r, r)
    # lesson plan
    pg = page('lesson-plan-template'); pg.fill('#top', 'Fractions'); pg.fill('#obj', 'Add fractions\nCompare fractions')
    chk('lesson total', '40 minutes' in pg.inner_text('#tot'))
    with pg.expect_download() as d: pg.click('#doc')
    z = zipfile.ZipFile(d.value.path()); chk('lesson docx', 'Add fractions' in z.read('word/document.xml').decode())
    # parent messages
    pg = page('parent-message-templates'); pg.fill('[data-k=student]', 'Aisha'); pg.wait_for_timeout(100)
    chk('message filled', 'Aisha' in pg.input_value('#msg') and '[Class]' in pg.input_value('#msg'))
    pg.select_option('#lng', 'hi'); chk('hindi', 'आदरणीय' in pg.input_value('#msg'))
    chk('whatsapp link', pg.get_attribute('#wa', 'href').startswith('https://wa.me/?text='))
    # worksheet
    pg = page('worksheet-quiz-maker'); pg.click('[data-add=mcq]'); pg.fill('[data-i="0"] textarea', 'Capital of India?')
    for j, v in enumerate(['Mumbai', 'Delhi', 'Pune', 'Goa']): pg.fill('[data-o="%d"]' % j, v)
    pg.select_option('[data-i="0"] select', '1'); pg.click('[data-add=fib]'); pg.fill('[data-i="1"] textarea', '2 + 2 = ____'); pg.fill('[data-i="1"] input[data-k=a]', '4')
    chk('worksheet marks', pg.inner_text('#sum').replace('\n', ' ').startswith('2 Questions'), pg.inner_text('#sum'))
    with pg.expect_download() as d: pg.click('#doc')
    x = zipfile.ZipFile(d.value.path()).read('word/document.xml').decode(); chk('worksheet docx', 'Capital of India?' in x and 'Delhi' in x)
    b.close()
if errs: fails.append('js errors: %s' % errs[:3]); print(errs[:5])
print('FAILS:', fails) if fails else print('done')
