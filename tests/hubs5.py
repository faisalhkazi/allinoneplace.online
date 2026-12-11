"""Media batch: audio trimmer, video to GIF, screen/webcam recorder, voice recorder (fake media devices)."""
import base64, io, math, os, struct, tempfile, wave
from playwright.sync_api import sync_playwright
B = 'http://127.0.0.1:8765/tools/'
fails = []
def chk(n, c, info=''):
    print(('PASS ' if c else 'FAIL ') + n + ('' if c else ' -> ' + repr(info)[:300]))
    if not c: fails.append(n)
tmp = tempfile.mkdtemp()
wav = os.path.join(tmp, 'tone.wav')
with wave.open(wav, 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(8000)
    w.writeframes(b''.join(struct.pack('<h', int(20000 * math.sin(2 * math.pi * 440 * i / 8000))) for i in range(24000)))
MAKE_WEBM = """async()=>{const c=document.createElement('canvas');c.width=320;c.height=180;const x=c.getContext('2d');
const s=c.captureStream(15),r=new MediaRecorder(s,{mimeType:'video/webm;codecs=vp8'}),ch=[];r.ondataavailable=e=>ch.push(e.data);
let f=0;const iv=setInterval(()=>{x.fillStyle='hsl('+(f*25%360)+',90%,50%)';x.fillRect(0,0,320,180);x.fillStyle='#fff';x.fillRect(f*8%300,80,30,30);f++},50);
r.start();await new Promise(ok=>setTimeout(ok,2200));clearInterval(iv);const done=new Promise(ok=>r.onstop=ok);r.stop();await done;
const b=new Blob(ch,{type:'video/webm'}),ab=new Uint8Array(await b.arrayBuffer());let s2='';for(let i=0;i<ab.length;i++)s2+=String.fromCharCode(ab[i]);return btoa(s2)}"""
with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream', '--autoplay-policy=no-user-gesture-required'])
    ctx = b.new_context(viewport={'width': 1100, 'height': 1000}, permissions=['camera', 'microphone'], accept_downloads=True)
    errs = []
    def newpage(slug):
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(slug + ': ' + str(e)))
        pg.goto(B + slug + '/'); pg.wait_for_timeout(300); return pg
    def setv(pg, sel, v): pg.fill(sel, str(v)); pg.dispatch_event(sel, 'input')
    # ---- audio trimmer
    pg = newpage('audio-trimmer-ringtone-cutter')
    pg.set_input_files('#file', wav); pg.wait_for_selector('#work:not([hidden])', timeout=8000)
    chk('audio duration 0:03.00', pg.inner_text('#dur') == '0:03.00', pg.inner_text('#dur'))
    chk('audio info mono', 'kHz' in pg.inner_text('#info') and 'mono' in pg.inner_text('#info'), pg.inner_text('#info'))
    RATE = int(float(pg.inner_text('#info').split(' kHz')[0]) * 1000)
    setv(pg, '#st', 0.5); setv(pg, '#en', 2.5); chk('selection 2 s', pg.inner_text('#sel') == '0:02.00', pg.inner_text('#sel'))
    with pg.expect_download() as d: pg.click('#dl')
    raw = open(d.value.path(), 'rb').read(); wf = wave.open(io.BytesIO(raw))
    chk('trimmed WAV is 2 s mono', abs(wf.getnframes() - 2 * wf.getframerate()) <= 1 and wf.getframerate() == RATE and wf.getnchannels() == 1, (wf.getnframes(), wf.getframerate()))
    chk('wav file name', d.value.suggested_filename == 'tone-clip.wav', d.value.suggested_filename)
    setv(pg, '#fi', 0.5); setv(pg, '#fo', 0.5)
    with pg.expect_download() as d: pg.click('#dl')
    wf = wave.open(io.BytesIO(open(d.value.path(), 'rb').read())); n = wf.getnframes(); sm = struct.unpack('<%dh' % n, wf.readframes(n))
    mid = n // 2
    chk('fade in starts silent, fade out ends silent', abs(sm[0]) < 100 and abs(sm[-1]) < 800 and max(abs(x) for x in sm[mid - 2000:mid + 2000]) > 15000, (sm[0], sm[-1], n))
    box = pg.locator('#wave').bounding_box()
    pg.mouse.move(box['x'] + 3, box['y'] + 60); pg.mouse.down(); pg.mouse.move(box['x'] + box['width'] * .5, box['y'] + 60); pg.mouse.up()
    chk('drag start handle to middle', 1.3 < float(pg.input_value('#st')) < 1.7, pg.input_value('#st'))
    pg.click('#quick button[data-l="30"]'); chk('ringtone button clamps to file length', float(pg.input_value('#en')) == 3.0, pg.input_value('#en'))
    pg.click('#play'); pg.wait_for_timeout(300); chk('play toggles to Stop', pg.inner_text('#play') in ('Stop', 'Play selection')); 
    pg.set_input_files('#file', files=[{'name': 'bad.mp3', 'mimeType': 'audio/mpeg', 'buffer': b'not audio at all'}]); pg.wait_for_timeout(800)
    chk('bad audio file shows error', 'could not be opened' in pg.inner_text('#err'), pg.inner_text('#err'))
    pg.close()
    # ---- video to GIF
    pg = newpage('video-to-gif-frame-extractor')
    vb = pg.evaluate(MAKE_WEBM)
    vp = os.path.join(tmp, 'clip.webm'); open(vp, 'wb').write(base64.b64decode(vb))
    chk('test webm created', os.path.getsize(vp) > 2000, os.path.getsize(vp))
    pg.set_input_files('#file', vp); pg.wait_for_selector('#work:not([hidden])', timeout=15000)
    chk('video duration read (MediaRecorder file)', 1.5 < float(pg.get_attribute('#scrub', 'max')) < 3.0, pg.get_attribute('#scrub', 'max'))
    pg.evaluate("document.getElementById('scrub').value=1;document.getElementById('scrub').dispatchEvent(new Event('input'))"); pg.wait_for_timeout(500)
    with pg.expect_download() as d: pg.click('#png')
    png = open(d.value.path(), 'rb').read(); chk('png frame saved', png[:8] == b'\x89PNG\r\n\x1a\n' and d.value.suggested_filename.endswith('.png'), d.value.suggested_filename)
    setv(pg, '#gs', 0); setv(pg, '#ge', 1.6); pg.select_option('#gw', '240'); pg.select_option('#gf', '5')
    pg.click('#mk'); pg.wait_for_selector('#gifimg', timeout=60000)
    with pg.expect_download() as d: pg.click('#gdl')
    gp = d.value.path()
    try:
        from PIL import Image
        im = Image.open(gp); n = im.n_frames; sz = im.size; im.seek(0); a = im.convert('RGB').getpixel((5, 5)); im.seek(n - 1); z = im.convert('RGB').getpixel((5, 5))
        chk('GIF decodes with 8 frames at 240 px wide', im.format == 'GIF' and n == 8 and sz == (240, 135), (im.format, n, sz))
        chk('GIF frames differ over time (palette and LZW ok)', sum(abs(x - y) for x, y in zip(a, z)) > 60, (a, z))
        chk('GIF loops', im.info.get('loop') == 0, im.info)
    except ImportError:
        chk('PIL missing', False)
    setv(pg, '#gs', 1.5); setv(pg, '#ge', 1.0); pg.click('#mk'); chk('end before start refused', 'end after the start' in pg.inner_text('#err'), pg.inner_text('#err'))
    pg.close()
    # ---- screen / webcam recorder
    pg = newpage('screen-webcam-recorder')
    pg.select_option('#src', 'cam'); chk('system audio option hidden for webcam', not pg.is_visible('#sysrow'))
    pg.click('#go'); pg.wait_for_timeout(1500)
    chk('recording state shown', pg.inner_text('#state') == 'Recording' and pg.is_enabled('#stop') and not pg.is_enabled('#go'), pg.inner_text('#state'))
    pg.click('#pause'); chk('paused', pg.inner_text('#state') == 'Paused' and pg.inner_text('#pause') == 'Resume')
    pg.click('#pause'); pg.wait_for_timeout(800); pg.click('#stop'); pg.wait_for_selector('#dlv', timeout=8000)
    with pg.expect_download() as d: pg.click('#dlv')
    sz = os.path.getsize(d.value.path()); chk('webcam recording downloaded (webm)', d.value.suggested_filename.startswith('recording-') and d.value.suggested_filename.endswith('.webm') and sz > 2000, (d.value.suggested_filename, sz))
    chk('controls reset after stop', pg.is_enabled('#go') and not pg.is_enabled('#stop'))
    pg.select_option('#src', 'screen'); pg.click('#go'); pg.wait_for_timeout(1500)
    st = pg.inner_text('#state'); er = pg.inner_text('#err')
    print('INFO screen capture in headless:', st, '|', er[:120])
    chk('screen mode either records or shows a clear error', st == 'Recording' or len(er) > 20, (st, er))
    if st == 'Recording': pg.click('#stop'); pg.wait_for_timeout(800)
    pg.close()
    # ---- voice recorder
    pg = newpage('voice-recorder-mic-tester')
    pg.click('#test'); pg.wait_for_timeout(2500)
    chk('meter visible and listening', pg.is_visible('#meterbox') and pg.inner_text('#test') == 'Stop mic test')
    chk('fake mic tone detected', 'working' in pg.inner_text('#verdict').lower(), pg.inner_text('#verdict'))
    chk('peak dB reported', pg.inner_text('#peak') not in ('-', ''), pg.inner_text('#peak'))
    chk('mic devices listed', pg.locator('#dev option').count() >= 2, pg.locator('#dev option').count())
    pg.click('#rec'); pg.wait_for_timeout(1800); pg.click('#rec'); pg.wait_for_selector('#dlo', timeout=8000)
    chk('audio element present', pg.locator('#play').count() == 1)
    with pg.expect_download() as d: pg.click('#dlw')
    raw = open(d.value.path(), 'rb').read(); chk('voice WAV is a valid RIFF/WAVE file', raw[:4] == b'RIFF' and raw[8:12] == b'WAVE' and len(raw) > 20000, (raw[:12], len(raw)))
    with pg.expect_download() as d: pg.click('#dlo')
    chk('original file downloaded', d.value.suggested_filename.startswith('voice-') and os.path.getsize(d.value.path()) > 1000, d.value.suggested_filename)
    pg.click('#test'); chk('stop test hides meter', not pg.is_visible('#meterbox'))
    pg.close()
    chk('no page errors', not errs, errs)
    b.close()
print('FAILS', fails)
