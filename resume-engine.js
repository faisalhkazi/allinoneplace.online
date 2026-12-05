/* All in One Place: resume engine. 100 ATS-friendly templates, HTML render, print-to-PDF, DOCX and TXT export.
   Every template is single column real text (no tables, images or icons), standard headings and standard fonts. */
(function(){
'use strict';
var FONTS=[
  {n:'Arial',css:'Arial,Helvetica,sans-serif'},
  {n:'Georgia',css:'Georgia,"Times New Roman",serif'},
  {n:'Times New Roman',css:'"Times New Roman",Times,serif'},
  {n:'Verdana',css:'Verdana,Geneva,sans-serif'},
  {n:'Trebuchet MS',css:'"Trebuchet MS",Helvetica,Arial,sans-serif'}
];
var PALETTES=[['Navy','#1f3a68'],['Teal','#0f766e'],['Charcoal','#2b2f36'],['Burgundy','#7a1f3d'],['Forest','#2f6b3a'],['Indigo','#4338ca'],['Slate','#475569'],['Copper','#a0522d'],['Ocean','#0369a1'],['Plum','#6b2d7a']];
var ORDER=['summary','experience','education','skills','projects','certs','languages'];
var LAYOUTS=[
  {id:'classic',name:'Classic',head:'center',h:'underline',date:'right',nm:'caps'},
  {id:'modern',name:'Modern',head:'left',h:'bar',date:'right',nm:'accent'},
  {id:'executive',name:'Executive',head:'split',h:'topline',date:'right',nm:'caps'},
  {id:'minimal',name:'Minimal',head:'left',h:'plain',date:'inline',nm:'normal'},
  {id:'bold',name:'Bold',head:'left',h:'fill',date:'right',nm:'accent'},
  {id:'compact',name:'Compact',head:'center',h:'underline',date:'inline',nm:'normal',tight:1},
  {id:'elegant',name:'Elegant',head:'center',h:'centerline',date:'below',nm:'caps'},
  {id:'academic',name:'Academic',head:'left',h:'underline',date:'right',nm:'normal',order:['summary','education','experience','skills','projects','certs','languages']},
  {id:'tech',name:'Tech',head:'split',h:'bar',date:'below',nm:'accent',order:['summary','skills','experience','projects','education','certs','languages']},
  {id:'creative',name:'Creative',head:'left',h:'accent',date:'right',nm:'accent',topbar:1},
  {id:'professional',name:'Professional',head:'split',h:'tint',date:'right',nm:'normal'},
  {id:'simple',name:'Simple',head:'center',h:'boldplain',date:'below',nm:'normal'}
];
var TEMPLATES=[];
(function(){
  for(var i=0;i<100;i++){
    var L=LAYOUTS[i%12],r=Math.floor(i/12);
    var pal=PALETTES[(i*7+r*3)%10],font=FONTS[(i*3+r)%5];
    TEMPLATES.push({id:'t'+(i+1),n:i+1,layout:L.id,name:L.name+' '+pal[0],color:pal[1],colorName:pal[0],font:font.n,fontCss:font.css,
      size:(i%2?10:10.5),L:L});
  }
})();

var SAMPLE={
  name:'Alex Morgan',title:'Senior Project Manager',email:'alex.morgan@example.com',phone:'+1 555 010 2345',location:'Austin, TX',
  links:'linkedin.com/in/alexmorgan',
  summary:'Project manager with 8 years of experience delivering software and operations projects on time and within budget. Skilled at planning, stakeholder communication and building teams that ship.',
  experience:[
    {role:'Senior Project Manager',company:'Northwind Systems',location:'Austin, TX',start:'Jan 2021',end:'Present',bullets:'Led a team of 12 across 4 product releases, cutting average delivery time by 18%\nIntroduced weekly risk reviews that reduced late-stage defects\nManaged a $1.2M annual budget and reported progress to senior leadership'},
    {role:'Project Manager',company:'Contoso Logistics',location:'Dallas, TX',start:'Jun 2017',end:'Dec 2020',bullets:'Delivered 20+ projects for enterprise clients with a 95% on-time rate\nBuilt dashboards that gave clients real-time status and reduced status meetings\nMentored 5 junior coordinators'}
  ],
  education:[{degree:'B.S. in Business Administration',school:'University of Texas at Austin',location:'Austin, TX',year:'2017',details:''}],
  skills:'Project planning, Agile and Scrum, Risk management, Budgeting, Stakeholder communication, Jira, Microsoft Excel',
  projects:[{name:'Warehouse Tracking Rollout',desc:'Coordinated a 6-month rollout across 3 sites with zero downtime.'}],
  certs:'PMP, Project Management Institute\nCertified ScrumMaster',
  languages:'English (native), Spanish (professional)'
};
var BLANK={name:'',title:'',email:'',phone:'',location:'',links:'',summary:'',experience:[{role:'',company:'',location:'',start:'',end:'',bullets:''}],education:[{degree:'',school:'',location:'',year:'',details:''}],skills:'',projects:[],certs:'',languages:''};

function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function lines(s){return String(s||'').split(/\r?\n/).map(function(x){return x.replace(/^\s*[-•*●]\s*/,'').trim()}).filter(Boolean)}
function has(o){return Object.keys(o).some(function(k){return String(o[k]||'').trim()})}
function dates(e){var a=(e.start||'').trim(),b=(e.end||'').trim();return a&&b?a+' – '+b:(a||b)}
function contactItems(d){return [d.email,d.phone,d.location].concat(lines(d.links)).map(function(x){return String(x||'').trim()}).filter(Boolean)}
function secOrder(L){return L.order||ORDER}
var TITLES={summary:'Professional Summary',experience:'Work Experience',education:'Education',skills:'Skills',projects:'Projects',certs:'Certifications',languages:'Languages'};

var CSS=''+
'.rs{background:#fff;color:#161616;font-family:var(--ff);font-size:var(--fs);line-height:1.38;padding:40px 46px;width:794px;min-height:1123px;box-sizing:border-box;text-align:left}'+
'.rs *{box-sizing:border-box}.rs .rs-name,.rs h2,.rs p,.rs ul,.rs div{margin:0}'+
'.rs .rs-name{display:block;font-size:2.15em;line-height:1.1;font-weight:700;color:#111;letter-spacing:.01em}'+
'.rs[data-nm="caps"] .rs-name{text-transform:uppercase;letter-spacing:.08em;font-size:1.9em}'+
'.rs[data-nm="accent"] .rs-name{color:var(--ac)}'+
'.rs .rs-title{font-size:1.15em;color:var(--ac);margin-top:2px;font-weight:600}'+
'.rs .rs-contact{font-size:.95em;color:#333;margin-top:6px}'+
'.rs[data-head="center"] .rs-head{text-align:center}'+
'.rs[data-head="split"] .rs-head{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,46%);gap:0 24px;align-items:end}'+
'.rs[data-head="split"] .rs-contact{grid-column:2;grid-row:1/3;text-align:right;margin:0}'+
'.rs[data-top="1"]{border-top:10px solid var(--ac);padding-top:30px}'+
'.rs-head{margin-bottom:calc(var(--gap)*1.1)}'+
'.rs sec{display:block}.rs section{margin-top:var(--gap)}'+
'.rs h2{font-size:1.02em;font-weight:700;text-transform:uppercase;letter-spacing:.07em;color:var(--ac);margin-bottom:6px;padding-bottom:3px}'+
'.rs[data-h="underline"] h2{border-bottom:1.5px solid var(--ac)}'+
'.rs[data-h="topline"] h2{border-top:1.5px solid var(--ac);padding-top:5px;padding-bottom:0}'+
'.rs[data-h="bar"] h2{border-left:5px solid var(--ac);padding:1px 0 1px 9px}'+
'.rs[data-h="plain"] h2{color:#222;letter-spacing:.14em;font-size:.92em}'+
'.rs[data-h="boldplain"] h2{color:#111;font-size:1.05em;letter-spacing:.04em}'+
'.rs[data-h="fill"] h2{background:var(--ac);color:#fff;padding:3px 9px}'+
'.rs[data-h="tint"] h2{background:var(--tint);padding:4px 9px;border-left:3px solid var(--ac)}'+
'.rs[data-h="centerline"] h2{text-align:center;border-top:1px solid var(--ac);border-bottom:1px solid var(--ac);padding:3px 0;letter-spacing:.16em}'+
'.rs[data-h="accent"] h2{font-size:1.1em;letter-spacing:.1em}'+
'.rs-entry{display:grid;grid-template-columns:1fr auto;column-gap:14px;margin-top:8px;break-inside:avoid}'+
'.rs-entry:first-of-type{margin-top:2px}'+
'.rs .rs-role{grid-area:r;font-weight:700}'+
'.rs .rs-date{grid-area:d;white-space:nowrap;color:#444;font-size:.95em}'+
'.rs .rs-sub{grid-area:s;color:#333;font-style:italic}'+
'.rs p,.rs li,.rs strong,.rs span{color:#161616 !important;font-size:1em;max-width:none;line-height:inherit}.rs .rs-entry ul,.rs-entry p.rs-det{grid-column:1/-1}'+
'.rs-entry{grid-template-areas:"r d" "s s"}'+
'.rs[data-date="inline"] .rs-entry{grid-template-columns:auto auto 1fr;grid-template-areas:"r d ." "s s s"}'+
'.rs[data-date="inline"] .rs-date{margin-left:6px}.rs[data-date="inline"] .rs-date:before{content:"|  "}'+
'.rs[data-date="below"] .rs-entry{grid-template-columns:1fr;grid-template-areas:"r" "s" "d"}'+
'.rs .rs-title{color:var(--ac) !important}.rs .rs-contact{color:#333 !important}.rs .rs-date{color:#444 !important;font-size:.95em}.rs .rs-sub{color:#333 !important}.rs .rs-name{color:#111}.rs[data-nm="accent"] .rs-name{color:var(--ac)}.rs h2{color:var(--ac) !important}.rs[data-h="plain"] h2{color:#222 !important}.rs[data-h="boldplain"] h2{color:#111 !important}.rs[data-h="fill"] h2{color:#fff !important}.rs ul{padding-left:1.15em;margin-top:3px}.rs li{margin:1px 0}'+
'.rs p+p{margin-top:3px}'+
'.rs[data-tight="1"]{padding:30px 38px;line-height:1.28}.rs[data-tight="1"] section{margin-top:calc(var(--gap)*.8)}'+
'.rs-print .rs{width:auto;min-height:0;padding:0}.rs-print .rs[data-top="1"]{padding-top:18px}';

function render(d,t){
  var L=t.L,out=[];
  var st='--ac:'+t.color+';--tint:#'+tint(t.color)+';--ff:'+t.fontCss+';--fs:'+t.size+'pt;--gap:'+(L.tight?10:14)+'px';
  out.push('<div class="rs" data-head="'+L.head+'" data-h="'+L.h+'" data-nm="'+L.nm+'" data-date="'+L.date+'"'+(L.topbar?' data-top="1"':'')+(L.tight?' data-tight="1"':'')+' style="'+esc(st)+'">');
  out.push('<header class="rs-head"><div class="rs-name">'+esc(d.name||'Your Name')+'</div>'+(d.title?'<p class="rs-title">'+esc(d.title)+'</p>':'')+
    '<p class="rs-contact">'+contactItems(d).map(esc).join(' &nbsp;|&nbsp; ')+'</p></header>');
  secOrder(L).forEach(function(k){
    var body='';
    if(k==='summary'&&String(d.summary||'').trim())body='<p>'+esc(d.summary.trim())+'</p>';
    if(k==='experience'){body=(d.experience||[]).filter(has).map(function(e){
      var sub=[e.company,e.location].filter(function(x){return String(x||'').trim()}).join(', ');
      return '<div class="rs-entry"><strong class="rs-role">'+esc(e.role)+'</strong><span class="rs-date">'+esc(dates(e))+'</span>'+(sub?'<span class="rs-sub">'+esc(sub)+'</span>':'')+
        (lines(e.bullets).length?'<ul>'+lines(e.bullets).map(function(b){return '<li>'+esc(b)+'</li>'}).join('')+'</ul>':'')+'</div>'}).join('')}
    if(k==='education'){body=(d.education||[]).filter(has).map(function(e){
      var sub=[e.school,e.location].filter(function(x){return String(x||'').trim()}).join(', ');
      return '<div class="rs-entry"><strong class="rs-role">'+esc(e.degree)+'</strong><span class="rs-date">'+esc(e.year)+'</span>'+(sub?'<span class="rs-sub">'+esc(sub)+'</span>':'')+
        (String(e.details||'').trim()?'<p class="rs-det">'+esc(e.details.trim())+'</p>':'')+'</div>'}).join('')}
    if(k==='skills'&&lines(d.skills).length)body=lines(d.skills).map(function(s){return '<p>'+esc(s)+'</p>'}).join('');
    if(k==='projects'){body=(d.projects||[]).filter(has).map(function(e){
      return '<div class="rs-entry"><strong class="rs-role">'+esc(e.name)+'</strong>'+(String(e.desc||'').trim()?'<p class="rs-det">'+esc(e.desc.trim())+'</p>':'')+'</div>'}).join('')}
    if(k==='certs'&&lines(d.certs).length)body='<ul>'+lines(d.certs).map(function(s){return '<li>'+esc(s)+'</li>'}).join('')+'</ul>';
    if(k==='languages'&&String(d.languages||'').trim())body='<p>'+esc(d.languages.trim())+'</p>';
    if(body)out.push('<section><h2>'+TITLES[k]+'</h2>'+body+'</section>');
  });
  out.push('</div>');
  return out.join('');
}

var styled=false;
function ensureCss(){if(styled)return;styled=true;var s=document.createElement('style');s.id='rs-css';s.textContent=CSS;document.head.appendChild(s)}

function printPdf(d,t){
  var f=document.createElement('iframe');f.setAttribute('aria-hidden','true');f.style.cssText='position:fixed;right:0;bottom:0;width:0;height:0;border:0';
  document.body.appendChild(f);
  var doc=f.contentWindow.document;doc.open();
  doc.write('<!doctype html><html><head><meta charset="utf-8"><title>'+esc((d.name||'Resume')+' - Resume')+'</title><style>@page{size:A4;margin:14mm}html,body{margin:0;background:#fff}'+CSS+'.rs section{break-inside:auto}.rs h2{break-after:avoid}.rs li{break-inside:avoid}</style></head><body class="rs-print">'+render(d,t)+'</body></html>');
  doc.close();
  setTimeout(function(){try{f.contentWindow.focus();f.contentWindow.print()}catch(e){}setTimeout(function(){f.remove()},4000)},350);
}

/* ---------- plain text ---------- */
function toText(d){
  var o=[];o.push(d.name||'');if(d.title)o.push(d.title);o.push(contactItems(d).join(' | '));
  var L=LAYOUTS[0];
  ORDER.forEach(function(k){
    var b=[];
    if(k==='summary'&&String(d.summary||'').trim())b.push(d.summary.trim());
    if(k==='experience')(d.experience||[]).filter(has).forEach(function(e){b.push([e.role,[e.company,e.location].filter(Boolean).join(', '),dates(e)].filter(Boolean).join(' | '));lines(e.bullets).forEach(function(x){b.push('- '+x)});b.push('')});
    if(k==='education')(d.education||[]).filter(has).forEach(function(e){b.push([e.degree,[e.school,e.location].filter(Boolean).join(', '),e.year].filter(Boolean).join(' | '));if(String(e.details||'').trim())b.push(e.details.trim())});
    if(k==='skills')lines(d.skills).forEach(function(x){b.push(x)});
    if(k==='projects')(d.projects||[]).filter(has).forEach(function(e){b.push(e.name+(e.desc?': '+e.desc:''))});
    if(k==='certs')lines(d.certs).forEach(function(x){b.push('- '+x)});
    if(k==='languages'&&String(d.languages||'').trim())b.push(d.languages.trim());
    if(b.length){o.push('');o.push(TITLES[k].toUpperCase());o=o.concat(b)}
  });
  return o.join('\n').replace(/\n{3,}/g,'\n\n').trim()+'\n';
}

/* ---------- DOCX (hand-built zip, stored) ---------- */
function xe(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function run(t,o){o=o||{};var rp='';
  if(o.b)rp+='<w:b/>';if(o.i)rp+='<w:i/>';if(o.caps)rp+='<w:caps/>';
  if(o.color)rp+='<w:color w:val="'+o.color+'"/>';if(o.sz)rp+='<w:sz w:val="'+o.sz+'"/><w:szCs w:val="'+o.sz+'"/>';
  if(o.sp)rp+='<w:spacing w:val="'+o.sp+'"/>';
  return '<w:r>'+(rp?'<w:rPr>'+rp+'</w:rPr>':'')+(o.tab?'<w:tab/>':'')+(t!=null?'<w:t xml:space="preserve">'+xe(t)+'</w:t>':'')+'</w:r>';
}
function para(runs,o){o=o||{};var pp='';
  if(o.keep)pp+='<w:keepNext/>';
  if(o.num)pp+='<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>';
  var bd='';
  if(o.top)bd+='<w:top w:val="single" w:sz="8" w:space="2" w:color="'+o.top+'"/>';
  if(o.left)bd+='<w:left w:val="single" w:sz="32" w:space="6" w:color="'+o.left+'"/>';
  if(o.bottom)bd+='<w:bottom w:val="single" w:sz="8" w:space="1" w:color="'+o.bottom+'"/>';
  if(bd)pp+='<w:pBdr>'+bd+'</w:pBdr>';
  if(o.shade)pp+='<w:shd w:val="clear" w:color="auto" w:fill="'+o.shade+'"/>';
  if(o.tabR)pp+='<w:tabs><w:tab w:val="right" w:pos="10466"/></w:tabs>';
  pp+='<w:spacing w:before="'+(o.before||0)+'" w:after="'+(o.after==null?0:o.after)+'"/>';
  if(o.ind)pp+='<w:ind w:left="'+o.ind+'"/>';
  if(o.align)pp+='<w:jc w:val="'+o.align+'"/>';
  return '<w:p>'+(pp?'<w:pPr>'+pp+'</w:pPr>':'')+runs.join('')+'</w:p>';
}
function tint(hex){var n=parseInt(hex.slice(1),16),r=n>>16,g=(n>>8)&255,b=n&255;function m(c){return Math.round(c*.12+255*.88)}return [m(r),m(g),m(b)].map(function(x){return ('0'+x.toString(16)).slice(-2)}).join('').toUpperCase()}
function docxBody(d,t){
  var L=t.L,ac=t.color.slice(1).toUpperCase(),sz=Math.round(t.size*2),P=[];
  var al=L.head==='center'?'center':'left';
  var nameRun=run(L.nm==='caps'?(d.name||'Your Name').toUpperCase():(d.name||'Your Name'),{b:1,sz:sz*2+8,color:L.nm==='accent'?ac:'111111',sp:L.nm==='caps'?20:0});
  P.push(para([nameRun],{align:al,after:40}));
  if(d.title)P.push(para([run(d.title,{b:1,color:ac,sz:sz+4})],{align:al,after:40}));
  P.push(para([run(contactItems(d).join('  |  '),{sz:sz-1,color:'333333'})],{align:L.head==='split'?'left':al,after:120}));
  function H(k){
    var o={keep:1,before:L.tight?140:200,after:60},c=ac,shade;
    if(L.h==='underline')o.bottom=ac;
    if(L.h==='topline')o.top=ac;
    if(L.h==='bar')o.left=ac;
    if(L.h==='fill'){o.shade=ac;c='FFFFFF'}
    if(L.h==='tint'){o.shade=tint(t.color);o.left=ac}
    if(L.h==='centerline'){o.top=ac;o.bottom=ac;o.align='center'}
    if(L.h==='plain'||L.h==='boldplain')c='222222';
    return para([run(TITLES[k],{b:1,caps:1,color:c,sz:sz+1,sp:L.h==='plain'?40:20})],o);
  }
  function entry(role,date,sub,extra){
    var r=[];
    if(L.date==='right'){P.push(para([run(role,{b:1,sz:sz}),run(date||'',{tab:1,sz:sz-1,color:'444444'})],{tabR:1,before:100,keep:1}))}
    else if(L.date==='inline'){P.push(para([run(role,{b:1,sz:sz})].concat(date?[run('  |  '+date,{sz:sz-1,color:'444444'})]:[]),{before:100,keep:1}))}
    else{P.push(para([run(role,{b:1,sz:sz})],{before:100,keep:1}))}
    if(sub)P.push(para([run(sub,{i:1,sz:sz,color:'333333'})],{keep:L.date==='below'}));
    if(L.date==='below'&&date)P.push(para([run(date,{sz:sz-1,color:'444444'})]));
  }
  secOrder(L).forEach(function(k){
    if(k==='summary'&&String(d.summary||'').trim()){P.push(H(k));P.push(para([run(d.summary.trim(),{sz:sz})]))}
    if(k==='experience'){var ex=(d.experience||[]).filter(has);if(ex.length){P.push(H(k));ex.forEach(function(e){
      entry(e.role,dates(e),[e.company,e.location].filter(function(x){return String(x||'').trim()}).join(', '));
      lines(e.bullets).forEach(function(b){P.push(para([run(b,{sz:sz})],{num:1}))})})}}
    if(k==='education'){var ed=(d.education||[]).filter(has);if(ed.length){P.push(H(k));ed.forEach(function(e){
      entry(e.degree,e.year,[e.school,e.location].filter(function(x){return String(x||'').trim()}).join(', '));
      if(String(e.details||'').trim())P.push(para([run(e.details.trim(),{sz:sz})]))})}}
    if(k==='skills'&&lines(d.skills).length){P.push(H(k));lines(d.skills).forEach(function(s){P.push(para([run(s,{sz:sz})]))})}
    if(k==='projects'){var pr=(d.projects||[]).filter(has);if(pr.length){P.push(H(k));pr.forEach(function(e){entry(e.name,'','');if(String(e.desc||'').trim())P.push(para([run(e.desc.trim(),{sz:sz})]))})}}
    if(k==='certs'&&lines(d.certs).length){P.push(H(k));lines(d.certs).forEach(function(s){P.push(para([run(s,{sz:sz})],{num:1}))})}
    if(k==='languages'&&String(d.languages||'').trim()){P.push(H(k));P.push(para([run(d.languages.trim(),{sz:sz})]))}
  });
  return P.join('');
}
var CRC=null;
function crc32(u8){if(!CRC){CRC=[];for(var n=0;n<256;n++){var c=n;for(var k=0;k<8;k++)c=c&1?0xEDB88320^(c>>>1):c>>>1;CRC[n]=c>>>0}}
  var c2=0xFFFFFFFF;for(var i=0;i<u8.length;i++)c2=CRC[(c2^u8[i])&255]^(c2>>>8);return (c2^0xFFFFFFFF)>>>0}
function zip(files){
  var enc=new TextEncoder(),chunks=[],central=[],off=0;
  function u16(n){return [n&255,(n>>8)&255]}function u32(n){return [n&255,(n>>8)&255,(n>>16)&255,(n>>>24)&255]}
  files.forEach(function(f){
    var name=enc.encode(f.name),data=enc.encode(f.data),crc=crc32(data);
    var lh=[].concat(u32(0x04034b50),u16(20),u16(0x0800),u16(0),u16(0),u16(0x21),u32(crc),u32(data.length),u32(data.length),u16(name.length),u16(0));
    chunks.push(new Uint8Array(lh),name,data);
    central.push({name:name,crc:crc,len:data.length,off:off});
    off+=lh.length+name.length+data.length;
  });
  var cdStart=off,cdSize=0;
  central.forEach(function(c){
    var h=[].concat(u32(0x02014b50),u16(20),u16(20),u16(0x0800),u16(0),u16(0),u16(0x21),u32(c.crc),u32(c.len),u32(c.len),u16(c.name.length),u16(0),u16(0),u16(0),u16(0),u32(0),u32(c.off));
    chunks.push(new Uint8Array(h),c.name);cdSize+=h.length+c.name.length;
  });
  chunks.push(new Uint8Array([].concat(u32(0x06054b50),u16(0),u16(0),u16(central.length),u16(central.length),u32(cdSize),u32(cdStart),u16(0))));
  return new Blob(chunks,{type:'application/vnd.openxmlformats-officedocument.wordprocessingml.document'});
}
function docxBlob(d,t){
  var W='xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"';
  var font=t.font;
  return zip([
    {name:'[Content_Types].xml',data:'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/><Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/></Types>'},
    {name:'_rels/.rels',data:'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>'},
    {name:'word/_rels/document.xml.rels',data:'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/></Relationships>'},
    {name:'word/styles.xml',data:'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:styles '+W+'><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="'+xe(font)+'" w:hAnsi="'+xe(font)+'" w:cs="'+xe(font)+'"/><w:sz w:val="'+Math.round(t.size*2)+'"/><w:szCs w:val="'+Math.round(t.size*2)+'"/></w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:spacing w:after="0" w:line="264" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults><w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style></w:styles>'},
    {name:'word/numbering.xml',data:'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:numbering '+W+'><w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="hybridMultilevel"/><w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="•"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="360" w:hanging="260"/></w:pPr></w:lvl></w:abstractNum><w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num></w:numbering>'},
    {name:'word/document.xml',data:'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document '+W+'><w:body>'+docxBody(d,t)+'<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="720" w:right="720" w:bottom="720" w:left="720" w:header="360" w:footer="360" w:gutter="0"/></w:sectPr></w:body></w:document>'}
  ]);
}
function saveBlob(blob,name){var a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},800)}
function fname(d,t,ext){return ((d.name||'resume').trim().replace(/[^A-Za-z0-9]+/g,'-').replace(/^-|-$/g,'')||'resume')+'-resume.'+ext}
function downloadDocx(d,t){saveBlob(docxBlob(d,t),fname(d,t,'docx'))}
function downloadTxt(d,t){saveBlob(new Blob([toText(d)],{type:'text/plain'}),fname(d,t,'txt'))}

/* ---------- quick, honest ATS checks ---------- */
function check(d){
  var r=[],ok=function(p,m){r.push({ok:!!p,msg:m})};
  ok(String(d.name||'').trim(),'Your name is filled in');
  ok(/.+@.+\..+/.test(d.email||''),'A valid email address is included');
  ok(String(d.phone||'').replace(/\D/g,'').length>=7,'A phone number is included');
  ok(String(d.summary||'').trim().length>=60,'A short professional summary is included');
  var ex=(d.experience||[]).filter(has);
  ok(ex.length>0,'At least one work experience entry');
  ok(ex.length>0&&ex.every(function(e){return lines(e.bullets).length>=2}),'Each job has 2 or more achievement bullets');
  ok(ex.length>0&&ex.every(function(e){return String(e.start||'').trim()}),'Each job has dates');
  ok(lines(d.skills).length>0,'A skills section with keywords from the job ad');
  ok((d.education||[]).filter(has).length>0,'Education is included');
  return r;
}

window.AOPResume={TEMPLATES:TEMPLATES,LAYOUTS:LAYOUTS,PALETTES:PALETTES,FONTS:FONTS,SAMPLE:SAMPLE,BLANK:BLANK,render:render,ensureCss:ensureCss,printPdf:printPdf,toText:toText,docxBlob:docxBlob,downloadDocx:downloadDocx,downloadTxt:downloadTxt,check:check,esc:esc};
})();
