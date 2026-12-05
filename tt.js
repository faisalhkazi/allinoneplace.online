/* Teacher Toolkit shared helpers. Needs school-lib.js (window.AOPSchool). */
(function(){'use strict';
var S=window.AOPSchool,TT={};
TT.S=S;TT.$=S.$;TT.esc=S.esc;
TT.uid=function(){return Math.random().toString(36).slice(2,9)};
TT.num=function(v){var n=parseFloat(String(v).replace(/,/g,''));return isNaN(n)?null:n};
TT.pad=function(n){return n<10?'0'+n:''+n};
TT.todayISO=function(){var d=new Date();return d.getFullYear()+'-'+TT.pad(d.getMonth()+1)+'-'+TT.pad(d.getDate())};
TT.fmtDate=function(iso){if(!iso)return '';var p=iso.split('-');return p.length===3?p[2]+'/'+p[1]+'/'+p[0]:iso};
TT.shuffle=function(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a};
TT.opts=function(arr,sel){return arr.map(function(o){var v=Array.isArray(o)?o[0]:o,l=Array.isArray(o)?o[1]:o;return '<option value="'+TT.esc(v)+'"'+(String(v)===String(sel)?' selected':'')+'>'+TT.esc(l)+'</option>'}).join('')};
TT.save=function(k,v){S.store.set(k,v)};TT.load=function(k,d){return S.store.get(k,d)};
TT.download=function(text,name,mime){S.download(new Blob([text],{type:mime||'text/plain'}),name)};
TT.csv=function(rows,name){TT.download('﻿'+S.csvStringify(rows),name,'text/csv;charset=utf-8')};
TT.print=function(title,css,body,pageCss){S.printHtml(title,css,body,pageCss)};
/* shared class list, kept on this device */
var RK='aop-roster-v1';
TT.roster={get:function(){var r=TT.load(RK,[]);return Array.isArray(r)?r:[]},set:function(a){TT.save(RK,a)}};
TT.parseNames=function(t){var seen={},out=[];String(t||'').split(/\r?\n/).forEach(function(l){l=l.trim();if(!l)return;var k=l.toLowerCase();if(seen[k])return;seen[k]=1;out.push(l)});return out};
/* roster box: textarea + file import. cb(names) fires on every change */
TT.rosterBox=function(id,cb,title){
  var el=TT.$(id);
  el.innerHTML='<div class="tt-roster"><strong>'+TT.esc(title||'Your class list')+'</strong><p class="tt-note" style="margin:4px 0 0">One student name per line. Saved on this device and shared with the other Teacher Toolkit tools.</p>'+
  '<label class="tt-f"><span>Students</span><textarea id="'+id+'_t" placeholder="Aisha Khan&#10;Rahul Patil&#10;..."></textarea></label>'+
  '<div class="tt-btns"><button type="button" class="tt-btn pri" id="'+id+'_s">Use this list</button><label class="tt-btn" style="display:inline-flex;align-items:center;cursor:pointer">Import from Excel or CSV<input type="file" id="'+id+'_f" accept=".csv,.xlsx,.txt" hidden></label><span class="tt-note" id="'+id+'_m"></span></div></div>';
  var ta=TT.$(id+'_t'),msg=TT.$(id+'_m');
  ta.value=TT.roster.get().join('\n');
  function apply(){var n=TT.parseNames(ta.value);TT.roster.set(n);msg.textContent=n.length+' student'+(n.length===1?'':'s')+' saved.';cb(n)}
  TT.$(id+'_s').onclick=apply;
  TT.$(id+'_f').onchange=function(e){var f=e.target.files[0];if(!f)return;
    S.readTable(f).then(function(rows){
      if(!rows||!rows.length){msg.textContent='That file looks empty.';return}
      var head=rows[0].map(function(c){return String(c||'').toLowerCase()}),ci=-1;
      head.forEach(function(h,i){if(ci<0&&/name/.test(h))ci=i});
      var start=ci>=0?1:0;if(ci<0)ci=0;
      var names=[];for(var i=start;i<rows.length;i++){var v=String(rows[i][ci]||'').trim();if(v)names.push(v)}
      ta.value=names.join('\n');apply();
    }).catch(function(){msg.textContent='Could not read that file.'});
    e.target.value='';
  };
  cb(TT.roster.get());
};

/* minimal DOCX: blocks = [{h:'Heading'},{p:'text',b:true},{li:'bullet'},{table:[[cells]],head:true}] */
TT.docx=function(blocks,title){
  var W='xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"',H='<?xml version="1.0" encoding="UTF-8" standalone="yes"?>';
  function xe(t){return String(t==null?'':t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]}).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g,'')}
  function run(t,o){o=o||{};var parts=String(t==null?'':t).split(/\n/);return parts.map(function(x,i){return '<w:r><w:rPr>'+(o.b?'<w:b/>':'')+(o.sz?'<w:sz w:val="'+o.sz+'"/>':'')+'</w:rPr>'+(i?'<w:br/>':'')+'<w:t xml:space="preserve">'+xe(x)+'</w:t></w:r>'}).join('')}
  function para(t,o){o=o||{};return '<w:p><w:pPr><w:spacing w:before="'+(o.before||0)+'" w:after="'+(o.after==null?80:o.after)+'"/>'+(o.num?'<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>':'')+'</w:pPr>'+run(t,o)+'</w:p>'}
  var body=blocks.map(function(b){
    if(b.h!=null)return para(b.h,{b:1,sz:b.sz||28,before:160,after:80});
    if(b.li!=null)return para(b.li,{num:1});
    if(b.table){var brd='<w:tblBorders>'+['top','left','bottom','right','insideH','insideV'].map(function(k){return '<w:'+k+' w:val="single" w:sz="4" w:space="0" w:color="888888"/>'}).join('')+'</w:tblBorders>';
      return '<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/>'+brd+'</w:tblPr>'+b.table.map(function(r,i){return '<w:tr>'+r.map(function(c){return '<w:tc><w:tcPr><w:tcW w:w="0" w:type="auto"/>'+(b.head&&i===0?'<w:shd w:val="clear" w:color="auto" w:fill="E8ECF3"/>':'')+'</w:tcPr>'+para(c,{b:b.head&&i===0,after:40})+'</w:tc>'}).join('')+'</w:tr>'}).join('')+'</w:tbl>'+para('',{after:60})}
    return para(b.p,{b:b.b});
  }).join('');
  return S.zip([
   {name:'[Content_Types].xml',data:H+'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/><Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/></Types>'},
   {name:'_rels/.rels',data:H+'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>'},
   {name:'word/_rels/document.xml.rels',data:H+'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/></Relationships>'},
   {name:'word/styles.xml',data:H+'<w:styles '+W+'><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:spacing w:after="80" w:line="264" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults><w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style></w:styles>'},
   {name:'word/numbering.xml',data:H+'<w:numbering '+W+'><w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="hybridMultilevel"/><w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="&#8226;"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="360" w:hanging="260"/></w:pPr></w:lvl></w:abstractNum><w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num></w:numbering>'},
   {name:'word/document.xml',data:H+'<w:document '+W+'><w:body>'+body+'<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="900" w:right="900" w:bottom="900" w:left="900" w:header="360" w:footer="360" w:gutter="0"/></w:sectPr></w:body></w:document>'}
  ],'application/vnd.openxmlformats-officedocument.wordprocessingml.document');
};
/* logo upload helper: calls cb(dataURL or '') */
TT.logoBox=function(id,cb,key){
  var el=TT.$(id);el.innerHTML='<div style="display:flex;align-items:center;gap:14px;margin-top:12px"><img id="'+id+'_i" alt="" hidden style="width:72px;height:72px;object-fit:contain;border:1px dashed var(--line);border-radius:10px;background:#fff"><label class="tt-btn" style="display:inline-flex;align-items:center;cursor:pointer">Upload school logo<input type="file" id="'+id+'_f" accept="image/png,image/jpeg,image/webp" hidden></label><button type="button" class="tt-btn" id="'+id+'_x" hidden>Remove logo</button></div>';
  var img=TT.$(id+'_i'),x=TT.$(id+'_x'),cur='';
  function set(u){cur=u||'';img.hidden=x.hidden=!cur;if(cur)img.src=cur;cb(cur)}
  TT.$(id+'_f').onchange=function(e){var f=e.target.files[0];if(!f)return;S.resizeImage(f,400,400,'image/png',0.92).then(set).catch(function(er){alert(er.message)});e.target.value=''};
  x.onclick=function(){set('')};
};
window.TT=TT;
})();
