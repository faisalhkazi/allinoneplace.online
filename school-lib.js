/* All in One Place: shared helpers for the Teacher Toolkit.
   CSV and Excel (.xlsx) reading, ZIP and PDF writing, printing, image resizing and safe local storage.
   Everything runs in the browser. Nothing is uploaded. */
(function(){
'use strict';
var L={};
L.esc=function(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})};
L.$=function(id){return document.getElementById(id)};
L.store={
  get:function(k,d){try{var v=localStorage.getItem(k);return v==null?d:JSON.parse(v)}catch(e){return d}},
  set:function(k,v){try{localStorage.setItem(k,JSON.stringify(v));return true}catch(e){return false}}
};
L.slug=function(s){return String(s||'file').trim().replace(/[^A-Za-z0-9ऀ-ॿ؀-ۿ]+/g,'-').replace(/^-+|-+$/g,'')||'file'};
L.download=function(blob,name){var a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},1000)};

/* ---------- CSV ---------- */
L.csvParse=function(text){
  text=String(text).replace(/^﻿/,'');
  var first=text.split(/\r?\n/)[0]||'',delim=',';
  var c={',':(first.match(/,/g)||[]).length,';':(first.match(/;/g)||[]).length,'\t':(first.match(/\t/g)||[]).length};
  if(c[';']>c[delim])delim=';';if(c['\t']>c[delim])delim='\t';
  var rows=[],row=[],cur='',q=false;
  for(var i=0;i<text.length;i++){
    var ch=text[i];
    if(q){if(ch==='"'){if(text[i+1]==='"'){cur+='"';i++}else q=false}else cur+=ch}
    else if(ch==='"')q=true;
    else if(ch===delim){row.push(cur);cur=''}
    else if(ch==='\n'||ch==='\r'){if(ch==='\r'&&text[i+1]==='\n')i++;row.push(cur);rows.push(row);row=[];cur=''}
    else cur+=ch;
  }
  if(cur!==''||row.length){row.push(cur);rows.push(row)}
  return rows.filter(function(r){return r.some(function(x){return String(x).trim()!==''})});
};
L.csvStringify=function(rows){
  return '﻿'+rows.map(function(r){return r.map(function(v){v=String(v==null?'':v);return /[",\n\r]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v}).join(',')}).join('\r\n')+'\r\n';
};

/* ---------- ZIP read (for .xlsx) and write ---------- */
function u16(b,o){return b[o]|(b[o+1]<<8)}
function u32(b,o){return (b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24))>>>0}
function inflateRaw(u8){
  if(typeof DecompressionStream==='undefined')return Promise.reject(new Error('This browser cannot open Excel files. Save the sheet as CSV and upload that instead.'));
  var ds=new DecompressionStream('deflate-raw'),w=ds.writable.getWriter();w.write(u8);w.close();
  return new Response(ds.readable).arrayBuffer().then(function(b){return new Uint8Array(b)});
}
L.unzip=function(buf){
  var b=new Uint8Array(buf),eocd=-1;
  for(var i=b.length-22;i>=Math.max(0,b.length-70000);i--){if(u32(b,i)===0x06054b50){eocd=i;break}}
  if(eocd<0)return Promise.reject(new Error('Not a valid Excel (.xlsx) file.'));
  var n=u16(b,eocd+10),off=u32(b,eocd+16),files={},p=off;
  for(var k=0;k<n;k++){
    if(u32(b,p)!==0x02014b50)break;
    var method=u16(b,p+10),csize=u32(b,p+20),nl=u16(b,p+28),el=u16(b,p+30),cl=u16(b,p+32),lo=u32(b,p+42);
    var name=new TextDecoder().decode(b.subarray(p+46,p+46+nl));
    files[name]={method:method,csize:csize,lo:lo};p+=46+nl+el+cl;
  }
  return {files:files,read:function(name){
    var f=files[name];if(!f)return Promise.resolve(null);
    var lnl=u16(b,f.lo+26),lel=u16(b,f.lo+28),ds=f.lo+30+lnl+lel,data=b.subarray(ds,ds+f.csize);
    if(f.method===0)return Promise.resolve(new TextDecoder().decode(data));
    return inflateRaw(data).then(function(x){return new TextDecoder().decode(x)});
  }};
};
function colIndex(ref){var m=/^([A-Z]+)/.exec(ref)[1],n=0;for(var i=0;i<m.length;i++)n=n*26+(m.charCodeAt(i)-64);return n-1}
L.xlsxRead=function(buf){
  var z;
  try{z=L.unzip(buf)}catch(e){return Promise.reject(e)}
  if(z.then)return z;
  var doc=function(s){return new DOMParser().parseFromString(s,'application/xml')};
  return Promise.all([z.read('xl/sharedStrings.xml'),z.read('xl/worksheets/sheet1.xml')]).then(function(r){
    var shared=[];
    if(r[0]){doc(r[0]).querySelectorAll('si').forEach(function(si){shared.push(Array.prototype.map.call(si.querySelectorAll('t'),function(t){return t.textContent}).join(''))})}
    if(!r[1])throw new Error('Could not find the first sheet in this Excel file.');
    var rows=[];
    doc(r[1]).querySelectorAll('sheetData > row').forEach(function(row){
      var out=[];
      row.querySelectorAll('c').forEach(function(c){
        var i=colIndex(c.getAttribute('r')),t=c.getAttribute('t'),v=c.querySelector('v'),val='';
        if(t==='s'&&v)val=shared[+v.textContent]||'';
        else if(t==='inlineStr')val=Array.prototype.map.call(c.querySelectorAll('t'),function(x){return x.textContent}).join('');
        else if(v)val=v.textContent;
        out[i]=val;
      });
      for(var j=0;j<out.length;j++)if(out[j]==null)out[j]='';
      rows.push(out);
    });
    return rows.filter(function(r){return r.some(function(x){return String(x).trim()!==''})});
  });
};
L.readTable=function(file){
  if(/\.xlsx$/i.test(file.name))return file.arrayBuffer().then(L.xlsxRead);
  if(/\.xls$/i.test(file.name))return Promise.reject(new Error('Old .xls files are not supported. In Excel choose Save As and pick .xlsx or CSV.'));
  return file.text().then(L.csvParse);
};
L.excelDate=function(v){
  var n=Number(v);if(!isFinite(n)||n<10000||n>80000)return v;
  var d=new Date(Math.round((n-25569)*86400000));
  return ('0'+d.getUTCDate()).slice(-2)+'-'+('0'+(d.getUTCMonth()+1)).slice(-2)+'-'+d.getUTCFullYear();
};

/* ---------- ZIP write (stored) ---------- */
var CRC=null;
function crc32(u8){if(!CRC){CRC=[];for(var n=0;n<256;n++){var c=n;for(var k=0;k<8;k++)c=c&1?0xEDB88320^(c>>>1):c>>>1;CRC[n]=c>>>0}}
  var c2=0xFFFFFFFF;for(var i=0;i<u8.length;i++)c2=CRC[(c2^u8[i])&255]^(c2>>>8);return (c2^0xFFFFFFFF)>>>0}
function w16(n){return [n&255,(n>>8)&255]}function w32(n){return [n&255,(n>>8)&255,(n>>16)&255,(n>>>24)&255]}
L.zip=function(files,mime){
  var enc=new TextEncoder(),chunks=[],central=[],off=0;
  files.forEach(function(f){
    var name=enc.encode(f.name),data=typeof f.data==='string'?enc.encode(f.data):f.data,crc=crc32(data);
    var lh=[].concat(w32(0x04034b50),w16(20),w16(0x0800),w16(0),w16(0),w16(0x21),w32(crc),w32(data.length),w32(data.length),w16(name.length),w16(0));
    chunks.push(new Uint8Array(lh),name,data);central.push({name:name,crc:crc,len:data.length,off:off});off+=lh.length+name.length+data.length;
  });
  var cdStart=off,cdSize=0;
  central.forEach(function(c){
    var h=[].concat(w32(0x02014b50),w16(20),w16(20),w16(0x0800),w16(0),w16(0),w16(0x21),w32(c.crc),w32(c.len),w32(c.len),w16(c.name.length),w16(0),w16(0),w16(0),w16(0),w32(0),w32(c.off));
    chunks.push(new Uint8Array(h),c.name);cdSize+=h.length+c.name.length;
  });
  chunks.push(new Uint8Array([].concat(w32(0x06054b50),w16(0),w16(0),w16(central.length),w16(central.length),w32(cdSize),w32(cdStart),w16(0))));
  return new Blob(chunks,{type:mime||'application/zip'});
};

/* ---------- PDF (one JPEG per page) ---------- */
L.pdfFromJpegs=function(pages,pw,ph){
  /* pages: [{jpeg:Uint8Array,w:px,h:px}], pw/ph = page size in points (A4 = 595.28 x 841.89) */
  pw=pw||595.28;ph=ph||841.89;var enc=new TextEncoder(),parts=[],offs=[],len=0;
  function push(x){var u=typeof x==='string'?enc.encode(x):x;parts.push(u);len+=u.length}
  function obj(n,body){offs[n]=len;push(n+' 0 obj\n'+body+'\nendobj\n')}
  push('%PDF-1.4\n%âãÏÓ\n');
  var np=pages.length,kids=[],n=3;
  obj(1,'<< /Type /Catalog /Pages 2 0 R >>');
  var pageObjs=[];
  for(var i=0;i<np;i++){pageObjs.push({p:n,c:n+1,im:n+2});kids.push((n)+' 0 R');n+=3}
  obj(2,'<< /Type /Pages /Kids ['+kids.join(' ')+'] /Count '+np+' >>');
  pages.forEach(function(pg,i){
    var o=pageObjs[i];
    obj(o.p,'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 '+pw+' '+ph+'] /Resources << /XObject << /Im0 '+o.im+' 0 R >> >> /Contents '+o.c+' 0 R >>');
    var cs='q '+pw+' 0 0 '+ph+' 0 0 cm /Im0 Do Q';
    obj(o.c,'<< /Length '+cs.length+' >>\nstream\n'+cs+'\nendstream');
    offs[o.im]=len;push(o.im+' 0 obj\n<< /Type /XObject /Subtype /Image /Width '+pg.w+' /Height '+pg.h+' /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length '+pg.jpeg.length+' >>\nstream\n');
    push(pg.jpeg);push('\nendstream\nendobj\n');
  });
  var xref=len,total=n;
  var x='xref\n0 '+total+'\n0000000000 65535 f \n';
  for(var k=1;k<total;k++)x+=('0000000000'+offs[k]).slice(-10)+' 00000 n \n';
  push(x+'trailer\n<< /Size '+total+' /Root 1 0 R >>\nstartxref\n'+xref+'\n%%EOF');
  return new Blob(parts,{type:'application/pdf'});
};
L.htmlToJpeg=function(html,css,w,h,scale){
  /* Renders self-contained HTML to a JPEG via SVG foreignObject. Works for any language the device has fonts for. */
  scale=scale||2;
  var host=document.createElement('div');host.innerHTML=html;
  var xhtml=new XMLSerializer().serializeToString(host);
  var svg='<svg xmlns="http://www.w3.org/2000/svg" width="'+w*scale+'" height="'+h*scale+'" viewBox="0 0 '+w+' '+h+'"><foreignObject width="'+w+'" height="'+h+'"><div xmlns="http://www.w3.org/1999/xhtml"><style>'+css+'</style>'+xhtml.replace(/^<div[^>]*>|<\/div>$/g,'')+'</div></foreignObject></svg>';
  return new Promise(function(res,rej){
    var img=new Image();
    img.onload=function(){
      var c=document.createElement('canvas');c.width=w*scale;c.height=h*scale;var g=c.getContext('2d');
      g.fillStyle='#fff';g.fillRect(0,0,c.width,c.height);g.drawImage(img,0,0);
      c.toBlob(function(b){if(!b)return rej(new Error('Could not render a page.'));b.arrayBuffer().then(function(a){res(new Uint8Array(a))})},'image/jpeg',0.92);
    };
    img.onerror=function(){rej(new Error('Could not render a page.'))};
    img.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg);
  });
};

/* ---------- printing ---------- */
L.printHtml=function(title,css,bodyHtml,pageCss){
  var f=document.createElement('iframe');f.setAttribute('aria-hidden','true');f.style.cssText='position:fixed;right:0;bottom:0;width:0;height:0;border:0';
  document.body.appendChild(f);
  var d=f.contentWindow.document;d.open();
  d.write('<!doctype html><html><head><meta charset="utf-8"><title>'+L.esc(title)+'</title><style>@page{'+(pageCss||'size:A4;margin:0')+'}html,body{margin:0;background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}'+css+'</style></head><body>'+bodyHtml+'</body></html>');
  d.close();
  setTimeout(function(){try{f.contentWindow.focus();f.contentWindow.print()}catch(e){}setTimeout(function(){f.remove()},6000)},500);
};

/* ---------- images ---------- */
L.resizeImage=function(file,maxW,maxH,type,q){
  return new Promise(function(res,rej){
    if(!/^image\//.test(file.type||''))return rej(new Error('Please choose an image file (PNG or JPG).'));
    var r=new FileReader();
    r.onload=function(){var img=new Image();img.onload=function(){
      var s=Math.min(1,maxW/img.width,(maxH||maxW)/img.height),c=document.createElement('canvas');
      c.width=Math.max(1,Math.round(img.width*s));c.height=Math.max(1,Math.round(img.height*s));
      var g=c.getContext('2d');if(type==='image/jpeg'){g.fillStyle='#fff';g.fillRect(0,0,c.width,c.height)}
      g.drawImage(img,0,0,c.width,c.height);res(c.toDataURL(type||'image/png',q||.9));
    };img.onerror=function(){rej(new Error('That image could not be read.'))};img.src=r.result};
    r.onerror=function(){rej(new Error('That file could not be read.'))};r.readAsDataURL(file);
  });
};

/* ---------- misc ---------- */
L.norm=function(s){return String(s==null?'':s).toLowerCase().replace(/[^a-z0-9ऀ-ॿ؀-ۿ]+/g,'')};
L.A4={w:794,h:1123};
L.FONTS=[
  {n:'Arial',css:'Arial,Helvetica,sans-serif'},{n:'Georgia',css:'Georgia,"Times New Roman",serif'},
  {n:'Times New Roman',css:'"Times New Roman",Times,serif'},{n:'Verdana',css:'Verdana,Geneva,sans-serif'},
  {n:'Trebuchet MS',css:'"Trebuchet MS",Helvetica,Arial,sans-serif'},{n:'Palatino',css:'"Palatino Linotype",Palatino,"Book Antiqua",serif'}
];
L.COLORS=[['Navy','#1f3a68'],['Teal','#0f766e'],['Maroon','#7a1f3d'],['Forest','#2f6b3a'],['Indigo','#4338ca'],['Slate','#475569'],['Copper','#a0522d'],['Ocean','#0369a1'],['Plum','#6b2d7a'],['Charcoal','#2b2f36']];
window.AOPSchool=L;
})();
