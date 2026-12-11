from tool_specs import SPECS

_WAV_JS = r'''
function encodeWav(chs,rate){
  const nc=chs.length,len=chs[0].length,buf=new ArrayBuffer(44+len*nc*2),v=new DataView(buf);
  const ws=(o,s)=>{for(let i=0;i<s.length;i++)v.setUint8(o+i,s.charCodeAt(i))};
  ws(0,'RIFF');v.setUint32(4,36+len*nc*2,true);ws(8,'WAVE');ws(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,nc,true);
  v.setUint32(24,rate,true);v.setUint32(28,rate*nc*2,true);v.setUint16(32,nc*2,true);v.setUint16(34,16,true);ws(36,'data');v.setUint32(40,len*nc*2,true);
  let o=44;for(let i=0;i<len;i++)for(let c=0;c<nc;c++){const s=Math.max(-1,Math.min(1,chs[c][i]));v.setInt16(o,s<0?s*0x8000:s*0x7fff,true);o+=2}
  return new Blob([buf],{type:'audio/wav'});
}
function saveBlob(name,blob){const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),1500)}
const decode=(c,ab)=>new Promise((ok,no)=>{const pr=c.decodeAudioData(ab,ok,no);if(pr&&pr.catch)pr.catch(()=>{})});
const tfmt=s=>{s=Math.max(0,s);const m=Math.floor(s/60);return m+':'+(s-m*60).toFixed(2).padStart(5,'0')};
'''

# ------------------------------------------------------------ Audio trimmer
SPECS.append(dict(
    slug='audio-trimmer-ringtone-cutter', cat='media', name='Audio Trimmer & Ringtone Cutter',
    title='Audio Trimmer & Ringtone Cutter: Cut MP3, WAV Online (Free)',
    h1='Audio Trimmer & Ringtone Cutter',
    desc='Cut MP3, WAV, M4A and OGG audio in your browser. See the waveform, drag the start and end handles, preview the clip, add a fade and save it as a WAV file. Nothing is uploaded.',
    lede='Open an audio file from your device, drag the handles on the waveform to choose the part you want, preview it, and save the clip. The file never leaves your device.',
    ui=r'''<div class="field"><label for="file">Choose an audio file (MP3, WAV, M4A, OGG, FLAC, AAC)</label><input id="file" type="file" accept="audio/*,.mp3,.wav,.m4a,.ogg,.aac,.flac,.opus"></div>
<div id="work" hidden>
<div class="stat-grid"><div class="stat"><b id="dur">0:00.00</b><span>total length</span></div><div class="stat"><b id="sel">0:00.00</b><span>selected clip</span></div><div class="stat"><b id="info">-</b><span>decoded sample rate, channels</span></div></div>
<canvas id="wave" style="width:100%;height:150px;border-radius:12px;background:var(--bg-alt);touch-action:none;margin-top:14px;cursor:ew-resize" aria-label="Audio waveform. Drag the left and right handles to choose the clip."></canvas>
<div class="field-row" style="margin-top:12px">
<div class="field"><label for="st">Start (seconds)</label><input id="st" type="number" min="0" step="0.01" value="0" inputmode="decimal"></div>
<div class="field"><label for="en">End (seconds)</label><input id="en" type="number" min="0" step="0.01" value="0" inputmode="decimal"></div>
</div>
<div class="field-row">
<div class="field"><label for="fi">Fade in (seconds)</label><input id="fi" type="number" min="0" step="0.1" value="0" inputmode="decimal"></div>
<div class="field"><label for="fo">Fade out (seconds)</label><input id="fo" type="number" min="0" step="0.1" value="0" inputmode="decimal"></div>
</div>
<div class="toggle-row" id="quick"><button type="button" data-l="15">Clip of 15 s</button><button type="button" data-l="30">Ringtone of 30 s</button><button type="button" data-l="40">Clip of 40 s</button></div>
<div class="action-row"><button type="button" class="primary-btn" id="play">Play selection</button><button type="button" class="secondary-btn" id="dl">Download WAV</button></div>
</div>
<div class="err" id="err" role="alert"></div><div class="mini-note" id="msg" role="status"></div>''',
    js=_WAV_JS + r'''
let buf=null,name='audio',ac=null,src=null,startedAt=0,raf=0,st=0,en=0,drag=null,playing=false;
const cv=$('wave'),cx=cv.getContext('2d');
function getAC(){if(!ac)ac=new (window.AudioContext||window.webkitAudioContext)();return ac}
$('file').addEventListener('change',async()=>{
  const f=$('file').files[0];if(!f)return;
  $('err').textContent='';$('msg').textContent='Reading the file...';stop();
  try{
    if(f.size>200*1024*1024)throw new Error('big');
    const ab=await f.arrayBuffer();buf=await decode(getAC(),ab);
  }catch(e){buf=null;$('work').hidden=true;$('msg').textContent='';$('err').textContent='That file could not be opened. Try an MP3, WAV, M4A or OGG file under 200 MB.';return}
  name=f.name.replace(/\.[^.]+$/,'')||'audio';st=0;en=buf.duration;$('work').hidden=false;$('msg').textContent='';
  $('dur').textContent=tfmt(buf.duration);$('info').textContent=(buf.sampleRate/1000).toFixed(1)+' kHz, '+(buf.numberOfChannels===1?'mono':buf.numberOfChannels+' ch');
  peaks();syncInputs();draw();
});
let PK=null;
function peaks(){
  const W=Math.max(300,Math.floor(cv.clientWidth)||600);cv.width=W*(window.devicePixelRatio||1);cv.height=150*(window.devicePixelRatio||1);
  const d=buf.getChannelData(0),step=Math.max(1,Math.floor(d.length/W));PK=new Float32Array(W);
  for(let x=0;x<W;x++){let m=0;const a=x*step,b=Math.min(d.length,a+step);for(let i=a;i<b;i+=Math.max(1,Math.floor(step/200)))m=Math.max(m,Math.abs(d[i]));PK[x]=m}
}
const tx=t=>t/buf.duration*cv.width,xt=x=>Math.max(0,Math.min(buf.duration,x/cv.width*buf.duration));
function draw(ph){
  if(!buf)return;const W=cv.width,H=cv.height,dpr=window.devicePixelRatio||1;
  cx.clearRect(0,0,W,H);const css=getComputedStyle(document.body);
  const a=tx(st),b=tx(en);
  cx.fillStyle='rgba(10,132,255,.16)';cx.fillRect(a,0,b-a,H);
  cx.fillStyle='#0a84ff';const n=PK.length;
  for(let x=0;x<n;x++){const h=Math.max(1,PK[x]*H*.46),px=x/n*W;cx.globalAlpha=(px>=a&&px<=b)?1:.35;cx.fillRect(px,H/2-h,Math.max(1,W/n),h*2)}
  cx.globalAlpha=1;cx.fillStyle='#f59e0b';cx.fillRect(a-1.5*dpr,0,3*dpr,H);cx.fillRect(b-1.5*dpr,0,3*dpr,H);
  cx.beginPath();cx.arc(a,H-12*dpr,7*dpr,0,7);cx.arc(b,H-12*dpr,7*dpr,0,7);cx.fill();
  if(ph!==undefined){cx.fillStyle='#ef4444';cx.fillRect(tx(ph)-1*dpr,0,2*dpr,H)}
}
function syncInputs(){$('st').value=st.toFixed(2);$('en').value=en.toFixed(2);$('sel').textContent=tfmt(en-st)}
function setSel(a,b,fromInput){
  if(!buf)return;a=Math.max(0,Math.min(a,buf.duration));b=Math.max(0,Math.min(b,buf.duration));
  if(b-a<0.05){if(drag==='s')a=b-0.05;else b=a+0.05;if(a<0){a=0;b=.05}if(b>buf.duration){b=buf.duration;a=b-.05}}
  st=a;en=b;if(!fromInput)syncInputs();else $('sel').textContent=tfmt(en-st);draw();
}
function pos(e){const r=cv.getBoundingClientRect();return xt((e.clientX-r.left)/r.width*cv.width)}
cv.addEventListener('pointerdown',e=>{if(!buf)return;const t=pos(e),ds=Math.abs(t-st),de=Math.abs(t-en);drag=ds<=de?'s':'e';cv.setPointerCapture(e.pointerId);move(e)});
function move(e){if(!drag)return;const t=pos(e);if(drag==='s')setSel(t,en);else setSel(st,t)}
cv.addEventListener('pointermove',move);
cv.addEventListener('pointerup',()=>{drag=null});cv.addEventListener('pointercancel',()=>{drag=null});
$('st').addEventListener('input',()=>{drag='s';setSel(parseFloat($('st').value)||0,en,true);drag=null});
$('en').addEventListener('input',()=>{drag='e';setSel(st,parseFloat($('en').value)||0,true);drag=null});
document.querySelectorAll('#quick button').forEach(b=>b.addEventListener('click',()=>{if(!buf)return;const l=+b.dataset.l;drag='e';setSel(st,Math.min(buf.duration,st+l));drag=null}));
function stop(){if(src){try{src.onended=null;src.stop()}catch(e){}src=null}cancelAnimationFrame(raf);playing=false;$('play').textContent='Play selection';if(buf)draw()}
$('play').addEventListener('click',async()=>{
  if(!buf)return;if(playing){stop();return}
  const c=getAC();if(c.state==='suspended')await c.resume();
  src=c.createBufferSource();src.buffer=buf;src.connect(c.destination);const len=en-st;src.start(0,st,len);startedAt=c.currentTime;playing=true;$('play').textContent='Stop';
  src.onended=()=>{stop()};
  (function loop(){if(!playing)return;draw(st+(c.currentTime-startedAt));raf=requestAnimationFrame(loop)})();
});
$('dl').addEventListener('click',()=>{
  if(!buf)return;const rate=buf.sampleRate,a=Math.floor(st*rate),b=Math.min(buf.length,Math.floor(en*rate)),n=b-a;
  if(n<=0){$('err').textContent='The selection is empty.';return}
  const fi=Math.max(0,parseFloat($('fi').value)||0)*rate,fo=Math.max(0,parseFloat($('fo').value)||0)*rate,chs=[];
  for(let c=0;c<buf.numberOfChannels;c++){
    const out=new Float32Array(n);out.set(buf.getChannelData(c).subarray(a,b));
    for(let i=0;i<n;i++){let g=1;if(fi>0&&i<fi)g=i/fi;if(fo>0&&i>n-fo)g=Math.min(g,(n-i)/fo);out[i]*=g}
    chs.push(out);
  }
  $('err').textContent='';saveBlob(name+'-clip.wav',encodeWav(chs,rate));$('msg').textContent='Saved '+tfmt(n/rate)+' as '+name+'-clip.wav';
});
window.addEventListener('resize',()=>{if(buf){peaks();draw()}});
''',
    about='''<p>Choose an audio file and the page decodes it in your browser and draws its waveform. Drag the amber handles to pick the start and end of the clip, or type exact times. Press Play selection to hear only that part, add a short fade in or fade out if you want a smoother start or ending, and save the result.</p>
<p>The clip is saved as a WAV file, which keeps the full quality and plays on every phone, computer and editing app. For a ringtone, use the 30 second button, then copy the file to your phone and choose it in the sound settings. Some phones need a specific format: Android accepts WAV, while an iPhone needs an .m4r file, which you can make by converting the WAV in a free app. Your audio is processed only on your device and is never uploaded.</p>''',
    faq=[('Which file types can I open?', 'Anything your browser can play: usually MP3, WAV, M4A, AAC, OGG, OPUS and FLAC. If a format fails, your browser does not support it.'),
         ('Why is the saved file a WAV and not an MP3?', 'WAV can be written exactly and instantly in the browser. It is larger than an MP3, but it keeps all of the quality and works in all players.'),
         ('How do I make a ringtone?', 'Open your song, drag the handles around the part you like (the 30 second button helps), add a fade out, and download the WAV. Then copy it to your phone and select it as your ringtone. iPhones need an .m4r file, so convert it first.'),
         ('Is there a size limit?', 'Files up to 200 MB are accepted, but very long files use a lot of memory because the whole track is decoded.'),
         ('Is my audio uploaded?', 'No. Everything happens in your browser. Close the tab and it is gone.')]))

# ------------------------------------------------------------ Video to GIF and frame extractor
SPECS.append(dict(
    slug='video-to-gif-frame-extractor', cat='media', name='Video to GIF & Frame Extractor',
    title='Video to GIF Converter & Frame Extractor (MP4, WebM) - Free, Private',
    h1='Video to GIF & Frame Extractor',
    desc='Turn a short MP4 or WebM video into a GIF (up to 10 seconds) or save any frame as a PNG. Scrub to the exact moment. Everything runs in your browser and nothing is uploaded.',
    lede='Open a short video from your device, scrub to any moment to save a crisp PNG frame, or choose a clip of up to 10 seconds and export it as a GIF. It all happens on your device.',
    ui=r'''<div class="field"><label for="file">Choose a video (MP4, WebM or MOV)</label><input id="file" type="file" accept="video/*,.mp4,.webm,.mov,.m4v"></div>
<div id="work" hidden>
<video id="vid" playsinline muted preload="auto" style="width:100%;max-height:420px;background:#000;border-radius:12px" aria-label="Video preview"></video>
<div class="field" style="margin-top:10px"><label for="scrub">Scrub to a moment <span id="tl" style="float:right;font-variant-numeric:tabular-nums">0:00.00</span></label><input id="scrub" type="range" min="0" max="1" step="0.01" value="0" style="width:100%"></div>
<div class="action-row"><button type="button" class="secondary-btn" id="back">&larr; 1 frame</button><button type="button" class="secondary-btn" id="fwd">1 frame &rarr;</button><button type="button" class="primary-btn" id="png">Save frame as PNG</button></div>
<h2 style="font-size:18px;margin:20px 0 6px">Make a GIF</h2>
<div class="field-row">
<div class="field"><label for="gs">GIF start (seconds)</label><input id="gs" type="number" min="0" step="0.1" value="0" inputmode="decimal"></div>
<div class="field"><label for="ge">GIF end (seconds, up to 10 after start)</label><input id="ge" type="number" min="0" step="0.1" value="3" inputmode="decimal"></div>
</div>
<div class="field-row">
<div class="field"><label for="gw">Width</label><select id="gw"><option value="240">240 px (small)</option><option value="320" selected>320 px</option><option value="480">480 px</option><option value="640">640 px (large file)</option></select></div>
<div class="field"><label for="gf">Frames per second</label><select id="gf"><option value="5">5</option><option value="10" selected>10</option><option value="15">15</option></select></div>
</div>
<div class="action-row"><button type="button" class="secondary-btn" id="usecur">Set start to current moment</button><button type="button" class="primary-btn" id="mk">Create GIF</button></div>
<progress id="prog" max="100" value="0" hidden style="width:100%"></progress>
<div id="gifout"></div>
</div>
<div class="err" id="err" role="alert"></div><div class="mini-note" id="msg" role="status"></div>''',
    js=_WAV_JS + r'''
const vid=$('vid');let url='',name='video',dur=0,busy=false;
function once(ev){return new Promise(r=>vid.addEventListener(ev,r,{once:true}))}
$('file').addEventListener('change',async()=>{
  const f=$('file').files[0];if(!f)return;$('err').textContent='';$('gifout').innerHTML='';
  if(url)URL.revokeObjectURL(url);url=URL.createObjectURL(f);name=f.name.replace(/\.[^.]+$/,'')||'video';
  vid.src=url;$('msg').textContent='Loading the video...';
  try{await Promise.race([once('loadedmetadata'),new Promise((_,no)=>{vid.onerror=()=>no(new Error('x'));setTimeout(()=>no(new Error('t')),15000)})])}
  catch(e){$('work').hidden=true;$('msg').textContent='';$('err').textContent='That video could not be opened. Try an MP4 or WebM file, or one from a different source.';return}
  dur=vid.duration;
  if(!Number.isFinite(dur)){vid.currentTime=1e7;await once('seeked');dur=vid.duration;vid.currentTime=0;await once('seeked')}
  if(!Number.isFinite(dur)||dur<=0){$('err').textContent='The length of this video could not be read.';return}
  $('work').hidden=false;$('msg').textContent='';$('scrub').max=dur;$('scrub').value=0;$('gs').value='0';$('ge').value=Math.min(3,dur).toFixed(1);vid.currentTime=0;lab();
});
function lab(){$('tl').textContent=tfmt(vid.currentTime)+' / '+tfmt(dur)}
$('scrub').addEventListener('input',()=>{vid.currentTime=parseFloat($('scrub').value);});
vid.addEventListener('seeked',lab);vid.addEventListener('timeupdate',()=>{$('scrub').value=vid.currentTime});
const FRAME=1/30;
$('back').addEventListener('click',()=>{vid.pause();vid.currentTime=Math.max(0,vid.currentTime-FRAME)});
$('fwd').addEventListener('click',()=>{vid.pause();vid.currentTime=Math.min(dur,vid.currentTime+FRAME)});
vid.addEventListener('click',()=>{vid.paused?vid.play():vid.pause()});
$('png').addEventListener('click',()=>{
  if(!vid.videoWidth)return;const c=document.createElement('canvas');c.width=vid.videoWidth;c.height=vid.videoHeight;c.getContext('2d').drawImage(vid,0,0);
  c.toBlob(b=>saveBlob(name+'-'+vid.currentTime.toFixed(2)+'s.png',b),'image/png');
});
$('usecur').addEventListener('click',()=>{const s=vid.currentTime;$('gs').value=s.toFixed(1);$('ge').value=Math.min(dur,s+3).toFixed(1)});
/* ---- GIF encoder: median-cut palette, LZW ---- */
function medianCut(px,n){ /* px: Uint8Array of RGB triples */
  let boxes=[{p:Array.from({length:px.length/3},(_,i)=>i)}];
  const rng=b=>{let mn=[255,255,255],mx=[0,0,0];for(const i of b.p){for(let c=0;c<3;c++){const v=px[i*3+c];if(v<mn[c])mn[c]=v;if(v>mx[c])mx[c]=v}}b.mn=mn;b.mx=mx;b.r=[mx[0]-mn[0],mx[1]-mn[1],mx[2]-mn[2]]};
  boxes.forEach(rng);
  while(boxes.length<n){
    let bi=-1,bs=0;boxes.forEach((b,i)=>{const s=Math.max(...b.r)*Math.sqrt(b.p.length);if(b.p.length>1&&s>bs){bs=s;bi=i}});if(bi<0)break;
    const b=boxes[bi],ch=b.r.indexOf(Math.max(...b.r));b.p.sort((x,y)=>px[x*3+ch]-px[y*3+ch]);const h=b.p.length>>1;
    const a={p:b.p.slice(0,h)},c={p:b.p.slice(h)};rng(a);rng(c);boxes.splice(bi,1,a,c);
  }
  const pal=new Uint8Array(768);boxes.forEach((b,k)=>{let r=0,g=0,bl=0;for(const i of b.p){r+=px[i*3];g+=px[i*3+1];bl+=px[i*3+2]}const m=b.p.length||1;pal[k*3]=r/m;pal[k*3+1]=g/m;pal[k*3+2]=bl/m});
  return pal;
}
function lzw(idx){
  const out=[];let cur=0,nb=0,size=9,next=258;const CLEAR=256,EOI=257;let dict=new Map();
  const emit=c=>{cur|=c<<nb;nb+=size;while(nb>=8){out.push(cur&255);cur>>>=8;nb-=8}};
  emit(CLEAR);let pre=idx[0];
  for(let i=1;i<idx.length;i++){
    const k=idx[i],key=(pre<<8)|k,v=dict.get(key);
    if(v!==undefined){pre=v;continue}
    emit(pre);
    if(next===4096){emit(CLEAR);next=258;size=9;dict=new Map()}
    else{if(next>=(1<<size))size++;dict.set(key,next++)}
    pre=k;
  }
  emit(pre);emit(EOI);if(nb>0)out.push(cur&255);
  return out;
}
function buildGif(w,h,pal,frames,delayCs){
  const o=[],u16=n=>o.push(n&255,(n>>8)&255);
  'GIF89a'.split('').forEach(c=>o.push(c.charCodeAt(0)));u16(w);u16(h);o.push(0xF7,0,0);for(let i=0;i<768;i++)o.push(pal[i]);
  o.push(0x21,0xFF,0x0B);'NETSCAPE2.0'.split('').forEach(c=>o.push(c.charCodeAt(0)));o.push(3,1,0,0,0);
  frames.forEach(f=>{
    o.push(0x21,0xF9,4,4);u16(delayCs);o.push(0,0);o.push(0x2C);u16(0);u16(0);u16(w);u16(h);o.push(0,8);
    const d=lzw(f);for(let i=0;i<d.length;i+=255){const n=Math.min(255,d.length-i);o.push(n);for(let j=0;j<n;j++)o.push(d[i+j])}o.push(0);
  });
  o.push(0x3B);return new Uint8Array(o);
}
const tick=()=>new Promise(r=>setTimeout(r,0));
$('mk').addEventListener('click',async()=>{
  if(busy||!vid.videoWidth)return;$('err').textContent='';
  let s=parseFloat($('gs').value),e=parseFloat($('ge').value);
  if(!Number.isFinite(s)||!Number.isFinite(e)||s<0||e<=s){$('err').textContent='Enter a start and an end, with the end after the start.';return}
  if(e>dur)e=dur;if(e-s>10){$('err').textContent='A GIF can be up to 10 seconds. Shorten the range.';return}
  const W=Math.min(+$('gw').value,vid.videoWidth),H=Math.max(1,Math.round(W*vid.videoHeight/vid.videoWidth)),fps=+$('gf').value,N=Math.max(1,Math.round((e-s)*fps));
  busy=true;vid.pause();$('mk').disabled=true;const prog=$('prog');prog.hidden=false;prog.value=0;$('gifout').innerHTML='';
  try{
    const c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d',{willReadFrequently:true}),imgs=[];
    for(let i=0;i<N;i++){
      const t=Math.min(dur-0.001,s+i/fps);vid.currentTime=t;await once('seeked');x.drawImage(vid,0,0,W,H);imgs.push(x.getImageData(0,0,W,H).data);
      prog.value=Math.round((i+1)/N*60);if(i%4===0)await tick();
    }
    const sample=[],per=Math.max(1,Math.floor(W*H*N/60000));let k=0;
    imgs.forEach(d=>{for(let i=0;i<W*H;i++,k++)if(k%per===0)sample.push(d[i*4],d[i*4+1],d[i*4+2])});
    const pal=medianCut(new Uint8Array(sample),256),cache=new Int16Array(32768).fill(-1),frames=[];
    const near=(r,g,b)=>{const key=((r>>3)<<10)|((g>>3)<<5)|(b>>3);let v=cache[key];if(v>=0)return v;let best=0,bd=1e9;for(let i=0;i<256;i++){const dr=pal[i*3]-r,dg=pal[i*3+1]-g,db=pal[i*3+2]-b,d=dr*dr+dg*dg+db*db;if(d<bd){bd=d;best=i}}cache[key]=best;return best};
    for(let i=0;i<N;i++){const d=imgs[i],ix=new Uint8Array(W*H);for(let p=0;p<W*H;p++)ix[p]=near(d[p*4],d[p*4+1],d[p*4+2]);frames.push(ix);prog.value=60+Math.round((i+1)/N*20);if(i%3===0)await tick()}
    prog.value=85;await tick();
    const data=buildGif(W,H,pal,frames,Math.round(100/fps));prog.value=100;
    const blob=new Blob([data],{type:'image/gif'}),u=URL.createObjectURL(blob);
    $('gifout').innerHTML='<img src="'+u+'" alt="Your GIF" id="gifimg" style="max-width:100%;border-radius:12px;margin-top:12px"><p class="mini-note">'+W+' &times; '+H+' px, '+N+' frames, '+(data.length/1024).toFixed(0)+' KB</p><div class="action-row"><button type="button" class="primary-btn" id="gdl">Download GIF</button></div>';
    $('gdl').addEventListener('click',()=>saveBlob(name+'.gif',blob));
  }catch(err){$('err').textContent='The GIF could not be created. Try a smaller width or a shorter range.'}
  busy=false;$('mk').disabled=false;prog.hidden=true;
});
''',
    about='''<p><strong>Save a frame.</strong> Open a video and drag the slider to the moment you want. Use the 1 frame buttons to step precisely, then Save frame as PNG for a full-resolution still.</p>
<p><strong>Make a GIF.</strong> Choose a start and an end (up to 10 seconds), a width and a frame rate, and press Create GIF. The page grabs each frame, builds a 256 colour palette from the whole clip and writes a standard looping GIF, all on your device. GIFs are limited to 256 colours, so gradients can look banded. A smaller width and a lower frame rate keep the file small, which matters for sharing in chat apps. If a video does not open, your browser may not support its codec: MP4 (H.264) and WebM work in most browsers.</p>''',
    faq=[('How long can the GIF be?', 'Up to 10 seconds. Longer clips make very large GIFs, so this tool limits the range.'),
         ('Why is my GIF big?', 'GIF is an old format that stores every frame as a picture. Choose a smaller width such as 240 or 320 px and 10 frames per second to reduce the size a lot.'),
         ('Why does my video not load?', 'Your browser has to be able to play it. MP4 with H.264 and WebM work almost everywhere. Some phone formats, such as HEVC .mov files, only play in Safari.'),
         ('Can I get a frame at an exact time?', 'Yes. Drag the slider, then step with the 1 frame buttons. Frames are saved at the full resolution of the video.'),
         ('Is my video uploaded?', 'No. The video is played and converted in your browser and never leaves your device.')]))

# ------------------------------------------------------------ Screen and webcam recorder
SPECS.append(dict(
    slug='screen-webcam-recorder', cat='media', name='Browser Screen & Webcam Recorder',
    title='Free Online Screen Recorder & Webcam Recorder (No Download)',
    h1='Browser Screen & Webcam Recorder',
    desc='Record your screen, a window, a tab or your webcam with microphone right in your browser. Pause and resume, then download the video. Nothing is uploaded.',
    lede='Record your screen, a window or a browser tab, or record yourself with the webcam and microphone. Pause and resume while you record, then download the video straight to your device.',
    ui=r'''<div class="field-row">
<div class="field"><label for="src">What do you want to record?</label><select id="src"><option value="screen">Screen, window or tab</option><option value="screenmic">Screen and microphone</option><option value="cam">Webcam and microphone</option></select></div>
<div class="field"><label for="q">Quality</label><select id="q"><option value="2500000">Standard (2.5 Mbps)</option><option value="5000000" selected>High (5 Mbps)</option><option value="1200000">Small file (1.2 Mbps)</option></select></div>
</div>
<label style="display:flex;gap:8px;align-items:center;margin-bottom:10px" id="sysrow"><input type="checkbox" id="sys" checked> Also capture tab or system audio, if the browser offers it</label>
<div class="action-row"><button type="button" class="primary-btn" id="go">Start recording</button><button type="button" class="secondary-btn" id="pause" disabled>Pause</button><button type="button" class="secondary-btn" id="stop" disabled>Stop</button></div>
<div class="stat-grid"><div class="stat"><b id="timer">0:00</b><span id="state">Ready</span></div></div>
<video id="live" muted playsinline hidden style="width:100%;max-height:420px;background:#000;border-radius:12px;margin-top:12px" aria-label="Live preview"></video>
<div id="result"></div>
<div class="err" id="err" role="alert"></div><div class="mini-note" id="msg" role="status"></div>''',
    js=_WAV_JS + r'''
let rec=null,streams=[],chunks=[],t0=0,acc=0,tm=0,paused=false,mixCtx=null,url='';
const mt=()=>['video/webm;codecs=vp9,opus','video/webm;codecs=vp8,opus','video/webm','video/mp4'].filter(t=>window.MediaRecorder&&MediaRecorder.isTypeSupported(t))[0]||'';
const hm=s=>{s=Math.floor(s);const h=Math.floor(s/3600),m=Math.floor(s%3600/60);return (h?h+':'+String(m).padStart(2,'0'):m)+':'+String(s%60).padStart(2,'0')};
function elapsed(){return acc+(paused?0:(performance.now()-t0)/1000)}
function setUi(s){$('go').disabled=s!=='idle';$('pause').disabled=s==='idle';$('stop').disabled=s==='idle';$('src').disabled=s!=='idle';$('state').textContent={idle:'Ready',rec:'Recording',pause:'Paused'}[s]}
function cleanup(){streams.forEach(s=>s.getTracks().forEach(t=>t.stop()));streams=[];if(mixCtx){try{mixCtx.close()}catch(e){}mixCtx=null}clearInterval(tm);$('live').srcObject=null;$('live').hidden=true}
async function start(){
  $('err').textContent='';$('msg').textContent='';$('result').innerHTML='';
  if(!window.MediaRecorder||!navigator.mediaDevices){$('err').textContent='This browser cannot record. Try a recent Chrome, Edge, Firefox or Safari on a computer.';return}
  const mode=$('src').value;let video=null,audios=[];
  try{
    if(mode==='cam'){const s=await navigator.mediaDevices.getUserMedia({video:{width:{ideal:1280},height:{ideal:720}},audio:{echoCancellation:true,noiseSuppression:true}});streams.push(s);video=s.getVideoTracks()[0];audios=s.getAudioTracks()}
    else{
      if(!navigator.mediaDevices.getDisplayMedia){$('err').textContent='Screen recording is not available in this browser. Phones usually cannot record the screen from a web page.';return}
      const d=await navigator.mediaDevices.getDisplayMedia({video:{frameRate:{ideal:30}},audio:$('sys').checked});streams.push(d);video=d.getVideoTracks()[0];audios=d.getAudioTracks();
      if(mode==='screenmic'){try{const m=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true,noiseSuppression:true}});streams.push(m);audios=audios.concat(m.getAudioTracks())}catch(e){$('msg').textContent='The microphone was not available, so only the screen is recorded.'}}
    }
  }catch(e){cleanup();$('err').textContent=(e&&e.name==='NotAllowedError')?'Permission was not given, so recording did not start. Allow access when your browser asks, and choose a screen or window to share.':'Recording could not start: '+((e&&e.message)||'unknown error')+'.';return}
  let tracks=[video];
  if(audios.length===1)tracks.push(audios[0]);
  else if(audios.length>1){mixCtx=new (window.AudioContext||window.webkitAudioContext)();const dest=mixCtx.createMediaStreamDestination();audios.forEach(a=>mixCtx.createMediaStreamSource(new MediaStream([a])).connect(dest));tracks.push(dest.stream.getAudioTracks()[0])}
  const out=new MediaStream(tracks),type=mt();
  try{rec=new MediaRecorder(out,Object.assign({videoBitsPerSecond:+$('q').value},type?{mimeType:type}:{}))}catch(e){cleanup();$('err').textContent='This browser could not create a recorder for that source.';return}
  chunks=[];rec.ondataavailable=e=>{if(e.data&&e.data.size)chunks.push(e.data)};
  rec.onstop=()=>finish(type);
  video.addEventListener('ended',()=>{if(rec&&rec.state!=='inactive')rec.stop()});
  const live=$('live');live.srcObject=new MediaStream([video]);live.hidden=false;live.play().catch(()=>{});
  rec.start(1000);acc=0;t0=performance.now();paused=false;setUi('rec');$('timer').textContent='0:00';tm=setInterval(()=>{$('timer').textContent=hm(elapsed())},250);
}
function finish(type){
  const secs=elapsed();cleanup();setUi('idle');
  const mime=(rec&&rec.mimeType)||type||'video/webm',ext=/mp4/.test(mime)?'mp4':'webm',blob=new Blob(chunks,{type:mime});
  if(url)URL.revokeObjectURL(url);url=URL.createObjectURL(blob);
  if(!blob.size){$('err').textContent='Nothing was recorded.';return}
  const nm='recording-'+new Date().toISOString().slice(0,19).replace(/[:T]/g,'-')+'.'+ext;
  $('result').innerHTML='<h2 style="font-size:18px;margin:18px 0 8px">Your recording</h2><video id="play" controls playsinline src="'+url+'" style="width:100%;max-height:420px;background:#000;border-radius:12px"></video><p class="mini-note">'+hm(secs)+' long, '+(blob.size/1048576).toFixed(1)+' MB, '+ext.toUpperCase()+'</p><div class="action-row"><button type="button" class="primary-btn" id="dlv">Download '+ext.toUpperCase()+'</button></div>';
  $('dlv').addEventListener('click',()=>saveBlob(nm,blob));
  $('state').textContent='Saved in memory';
}
$('go').addEventListener('click',start);
$('pause').addEventListener('click',()=>{
  if(!rec)return;
  if(!paused){rec.pause();acc+=(performance.now()-t0)/1000;paused=true;$('pause').textContent='Resume';setUi('pause');$('pause').disabled=false}
  else{rec.resume();t0=performance.now();paused=false;$('pause').textContent='Pause';setUi('rec')}
});
$('stop').addEventListener('click',()=>{if(rec&&rec.state!=='inactive'){if(paused)acc+=0;rec.stop()}});
$('src').addEventListener('change',()=>{$('sysrow').hidden=$('src').value==='cam'});
window.addEventListener('beforeunload',e=>{if(rec&&rec.state!=='inactive'){e.preventDefault();e.returnValue=''}});
''',
    about='''<p>Pick what to record and press Start. For a screen recording your browser shows its own picker, where you choose the whole screen, a single window or a browser tab. Tick the audio box to include sound from a tab where the browser allows it. Choose Screen and microphone to add your voice, or Webcam and microphone to record yourself.</p>
<p>The recording is made by your browser's built-in MediaRecorder and stays in your device's memory until you download it, usually as a WebM file that plays in Chrome, Firefox, VLC and most editors. Nothing is uploaded. Long recordings use a lot of memory, so for sessions over an hour record in parts. Screen recording works in desktop browsers; most phone browsers do not allow it, but the webcam recorder usually works.</p>''',
    faq=[('Can I record audio from my computer?', 'In Chrome and Edge on Windows you can share a tab or the entire screen with audio. Other systems and browsers may only offer tab audio or none. The microphone option always records your voice.'),
         ('What format is the video?', 'Usually WebM, or MP4 in Safari. WebM plays in most browsers and in VLC. If an app does not open it, convert it with a free video converter.'),
         ('Is there a time limit?', 'There is no fixed limit, but the video is held in memory, so very long recordings may slow down or fail. Record in parts for long sessions.'),
         ('Why does my browser ask for permission?', 'Browsers require your approval before any page can see your screen, camera or microphone. The page cannot record without it, and you can stop sharing at any time.'),
         ('Is my recording uploaded?', 'No. It is created and stored in your browser and goes nowhere unless you save it and share it yourself.')]))

# ------------------------------------------------------------ Voice recorder and mic tester
SPECS.append(dict(
    slug='voice-recorder-mic-tester', cat='media', name='Voice Recorder & Mic Tester',
    title='Online Voice Recorder & Microphone Test (Level Meter, Free)',
    h1='Voice Recorder & Mic Tester',
    desc='Test your microphone with a live level meter and waveform, then record your voice and download it as WAV or the original file. Nothing is uploaded.',
    lede='Check that your microphone works with a live level meter, then record your voice, play it back and download it. It all happens in your browser.',
    ui=r'''<div class="field-row">
<div class="field"><label for="dev">Microphone</label><select id="dev"><option value="">Default microphone</option></select></div>
<div class="field"><label>Options</label>
<label style="display:flex;gap:8px;align-items:center;margin:4px 0"><input type="checkbox" id="ns" checked> Noise suppression</label>
<label style="display:flex;gap:8px;align-items:center;margin:4px 0"><input type="checkbox" id="ec" checked> Echo cancellation</label></div>
</div>
<div class="action-row"><button type="button" class="primary-btn" id="test">Start mic test</button><button type="button" class="secondary-btn" id="rec" disabled>Start recording</button><button type="button" class="secondary-btn" id="pause" disabled>Pause</button></div>
<div id="meterbox" hidden>
<div style="margin-top:14px"><div style="display:flex;justify-content:space-between;font-size:14px"><span>Level</span><span id="db">-inf dB</span></div><div role="meter" aria-label="Microphone level" aria-valuemin="-60" aria-valuemax="0" aria-valuenow="-60" id="meter" style="height:16px;border-radius:8px;background:var(--bg-alt);overflow:hidden;margin-top:5px"><div id="bar" style="height:100%;width:0;background:linear-gradient(90deg,#22c55e,#f59e0b,#ef4444);transition:width .06s"></div></div></div>
<canvas id="scope" style="width:100%;height:90px;border-radius:12px;background:var(--bg-alt);margin-top:12px" aria-label="Live waveform"></canvas>
<div class="stat-grid"><div class="stat"><b id="peak">-</b><span>peak (dB)</span></div><div class="stat"><b id="timer">0:00</b><span id="state">Listening</span></div></div>
<div class="mini-note" id="verdict" role="status"></div>
<label style="display:flex;gap:8px;align-items:center;margin-top:8px"><input type="checkbox" id="mon"> Play my voice through the speakers (use headphones to avoid echo)</label>
</div>
<div id="result"></div>
<div class="err" id="err" role="alert"></div>''',
    js=_WAV_JS + r'''
let stream=null,ac=null,an=null,srcN=null,monG=null,raf=0,rec=null,chunks=[],t0=0,acc=0,paused=false,peakMax=-100,heard=false,startT=0,url='',tmr=0;
const buf=new Float32Array(2048);
const cv=$('scope'),cx=cv.getContext('2d');
const mt=()=>['audio/webm;codecs=opus','audio/ogg;codecs=opus','audio/mp4','audio/webm'].filter(t=>window.MediaRecorder&&MediaRecorder.isTypeSupported(t))[0]||'';
const hm=s=>{s=Math.floor(s);return Math.floor(s/60)+':'+String(s%60).padStart(2,'0')};
const dbOf=v=>v<=1e-5?-100:20*Math.log10(v);
async function devices(){
  try{const l=(await navigator.mediaDevices.enumerateDevices()).filter(d=>d.kind==='audioinput'),cur=$('dev').value;
    $('dev').innerHTML='<option value="">Default microphone</option>'+l.map((d,i)=>'<option value="'+esc(d.deviceId)+'">'+esc(d.label||('Microphone '+(i+1)))+'</option>').join('');$('dev').value=cur}catch(e){}
}
async function openMic(){
  $('err').textContent='';
  if(!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia){$('err').textContent='This browser does not allow microphone access on this page. Use a recent browser over HTTPS.';return false}
  try{stream=await navigator.mediaDevices.getUserMedia({audio:{deviceId:$('dev').value?{exact:$('dev').value}:undefined,noiseSuppression:$('ns').checked,echoCancellation:$('ec').checked}})}
  catch(e){$('err').textContent=(e&&e.name==='NotAllowedError')?'The microphone is blocked. Allow access in your browser\'s address bar and try again.':((e&&e.name==='NotFoundError')?'No microphone was found. Plug one in and try again.':'The microphone could not be opened.');return false}
  ac=new (window.AudioContext||window.webkitAudioContext)();an=ac.createAnalyser();an.fftSize=2048;srcN=ac.createMediaStreamSource(stream);srcN.connect(an);
  monG=ac.createGain();monG.gain.value=0;srcN.connect(monG);monG.connect(ac.destination);
  await devices();return true;
}
function loop(){
  an.getFloatTimeDomainData(buf);let sum=0,pk=0;for(let i=0;i<buf.length;i++){const a=Math.abs(buf[i]);sum+=a*a;if(a>pk)pk=a}
  const rms=Math.sqrt(sum/buf.length),db=dbOf(rms),pdb=dbOf(pk);if(pdb>peakMax)peakMax=pdb;
  const pct=Math.max(0,Math.min(100,(db+60)/60*100));$('bar').style.width=pct+'%';$('meter').setAttribute('aria-valuenow',Math.round(Math.max(-60,db)));
  $('db').textContent=db<=-99?'-inf dB':db.toFixed(1)+' dB';$('peak').textContent=peakMax<=-99?'-':peakMax.toFixed(1);
  if(pdb>-45)heard=true;
  const el=(performance.now()-startT)/1000;
  $('verdict').textContent=heard?(peakMax>-3?'Working, but the level is very loud and may distort. Move back or lower the input volume.':peakMax<-30?'Working, but quiet. Speak closer to the microphone or raise the input volume.':'Your microphone is working well.'):(el>3?'No sound detected yet. Check that the microphone is not muted, that the right device is selected and that your browser is allowed to use it.':'Say something...');
  const dpr=window.devicePixelRatio||1,W=cv.width=cv.clientWidth*dpr,H=cv.height=90*dpr;cx.clearRect(0,0,W,H);cx.strokeStyle='#0a84ff';cx.lineWidth=2*dpr;cx.beginPath();
  for(let i=0;i<buf.length;i+=4){const x=i/buf.length*W,y=H/2+buf[i]*H*.45;i?cx.lineTo(x,y):cx.moveTo(x,y)}cx.stroke();
  raf=requestAnimationFrame(loop);
}
async function startTest(){
  if(!(await openMic()))return;
  $('meterbox').hidden=false;peakMax=-100;heard=false;startT=performance.now();$('test').textContent='Stop mic test';$('rec').disabled=false;$('state').textContent='Listening';loop();
}
function stopTest(){cancelAnimationFrame(raf);clearInterval(tmr);if(stream)stream.getTracks().forEach(t=>t.stop());stream=null;if(ac){try{ac.close()}catch(e){}ac=null}$('test').textContent='Start mic test';$('rec').disabled=true;$('rec').textContent='Start recording';$('pause').disabled=true;$('meterbox').hidden=true;rec=null}
$('test').addEventListener('click',()=>{stream?stopTest():startTest()});
$('mon').addEventListener('input',()=>{if(monG)monG.gain.value=$('mon').checked?1:0});
$('dev').addEventListener('change',async()=>{if(stream){stopTest();await startTest()}});
const el=()=>acc+(paused?0:(performance.now()-t0)/1000);
$('rec').addEventListener('click',()=>{
  if(!stream)return;
  if(rec&&rec.state!=='inactive'){rec.stop();return}
  if(!window.MediaRecorder){$('err').textContent='Recording is not supported in this browser.';return}
  const type=mt();chunks=[];rec=new MediaRecorder(stream,type?{mimeType:type}:{});
  rec.ondataavailable=e=>{if(e.data&&e.data.size)chunks.push(e.data)};
  rec.onstop=async()=>{
    clearInterval(tmr);const secs=el(),mime=rec.mimeType||type||'audio/webm',ext=/mp4/.test(mime)?'m4a':/ogg/.test(mime)?'ogg':'webm',blob=new Blob(chunks,{type:mime});
    $('rec').textContent='Start recording';$('pause').disabled=true;$('state').textContent='Listening';
    if(url)URL.revokeObjectURL(url);url=URL.createObjectURL(blob);
    const nm='voice-'+new Date().toISOString().slice(0,19).replace(/[:T]/g,'-');
    $('result').innerHTML='<h2 style="font-size:18px;margin:18px 0 8px">Your recording</h2><audio id="play" controls src="'+url+'" style="width:100%"></audio><p class="mini-note">'+hm(secs)+' long, '+(blob.size/1024).toFixed(0)+' KB, '+ext.toUpperCase()+'</p><div class="action-row"><button type="button" class="primary-btn" id="dlo">Download '+ext.toUpperCase()+'</button><button type="button" class="secondary-btn" id="dlw">Download WAV</button></div>';
    $('dlo').addEventListener('click',()=>saveBlob(nm+'.'+ext,blob));
    $('dlw').addEventListener('click',async()=>{try{const ab=await blob.arrayBuffer(),c=new (window.AudioContext||window.webkitAudioContext)(),b=await decode(c,ab);const chs=[];for(let i=0;i<b.numberOfChannels;i++)chs.push(b.getChannelData(i));saveBlob(nm+'.wav',encodeWav(chs,b.sampleRate));c.close()}catch(e){$('err').textContent='This recording could not be converted to WAV. Download the original file instead.'}});
  };
  rec.start(500);acc=0;t0=performance.now();paused=false;$('rec').textContent='Stop recording';$('pause').disabled=false;$('result').innerHTML='';$('state').textContent='Recording';
  tmr=setInterval(()=>{$('timer').textContent=hm(el())},250);
});
$('pause').addEventListener('click',()=>{
  if(!rec||rec.state==='inactive')return;
  if(!paused){rec.pause();acc+=(performance.now()-t0)/1000;paused=true;$('pause').textContent='Resume';$('state').textContent='Paused'}
  else{rec.resume();t0=performance.now();paused=false;$('pause').textContent='Pause';$('state').textContent='Recording'}
});
window.addEventListener('beforeunload',()=>{if(stream)stream.getTracks().forEach(t=>t.stop())});
''',
    about='''<p>Press Start mic test and allow microphone access. The level bar and waveform move as you speak, and the page tells you whether your microphone is working, too quiet or too loud. Aim for a level that peaks between about -18 and -6 dB. If nothing moves, check that the microphone is not muted, choose the right device in the list, and make sure your browser is allowed to use it.</p>
<p>To record, press Start recording while the test is running, then Stop. You can play the recording right away and download it either in the format your browser records (WebM, OGG or M4A) or as a WAV file, which opens in every audio app. Noise suppression and echo cancellation make speech clearer but can change the sound of music or instruments, so switch them off for those. Nothing is uploaded: the audio stays in your browser until you save it.</p>''',
    faq=[('Why does the browser ask for microphone permission?', 'A web page cannot hear your microphone unless you allow it. The permission is only used while this page is open, and you can revoke it in the address bar at any time.'),
         ('My mic test shows no sound. What should I check?', 'Make sure the microphone is plugged in and not muted, pick the right device in the list, check the input volume in your system sound settings, and confirm the browser has permission for this site.'),
         ('What is a good microphone level?', 'Speech that peaks between -18 and -6 dB is clear without distortion. Peaks near 0 dB can clip and sound harsh.'),
         ('Can I record without headphones?', 'Yes, but do not turn on Play my voice through the speakers without headphones, because the sound will feed back into the microphone.'),
         ('Is my voice recording uploaded?', 'No. It is recorded and stored in your browser and is only saved to your device if you press Download.')]))
