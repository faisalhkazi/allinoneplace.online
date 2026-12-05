/* Student ID Card Maker engine: fields, 6 layouts (landscape and portrait), photos, QR, A4 sheet rendering. Browser only. */
(function(){
'use strict';
var S=window.AOPSchool,esc=S.esc,ID={};
ID.FIELDS=[
  {key:'name',label:'Student Name',on:true,req:true},{key:'cls',label:'Class',on:true},{key:'sec',label:'Section',on:true},
  {key:'roll',label:'Roll No',on:true},{key:'adm',label:'Admission No',on:true},{key:'dob',label:'Date of Birth',on:true},
  {key:'blood',label:'Blood Group',on:false},{key:'father',label:"Father's Name",on:false},{key:'phone',label:'Parent Phone',on:true},
  {key:'address',label:'Address',on:false}
];
ID.ALIASES={
  name:['name','studentname','student','fullname','nameofstudent'],cls:['class','std','standard','grade'],sec:['section','sec','division','div'],
  roll:['roll','rollno','rollnumber','rollnum'],adm:['admission','admissionno','admno','admissionnumber','regno','registrationno','idno','studentid'],
  dob:['dob','dateofbirth','birthdate'],blood:['blood','bloodgroup','bg'],father:['father','fathername','fathersname','guardian','guardianname','parent','parentname'],
  phone:['phone','mobile','contact','phoneno','mobileno','contactno','parentphone','parentmobile'],address:['address','residence','homeaddress'],photo:['photo','image','picture','photofile','photoname']
};
ID.LAYOUTS=[
  {id:'classic',name:'Classic',orient:'l'},{id:'badge',name:'Badge',orient:'l'},{id:'strip',name:'Colour strip',orient:'l'},
  {id:'modern',name:'Modern',orient:'p'},{id:'bold',name:'Bold',orient:'p'},{id:'simple',name:'Simple',orient:'p'}
];
ID.defaults=function(){return {
  school:{name:'',address:'',phone:'',session:'',logo:'',sign:'',signLabel:'Principal',website:''},
  fields:JSON.parse(JSON.stringify(ID.FIELDS)),
  opts:{qr:true,back:true,validText:'',backNote:'If found, please return this card to the school office.'},
  tpl:{layout:'classic',color:'#1f3a68',font:'Arial'}
};};
ID.blankStudent=function(cfg){var s={photo:''};cfg.fields.forEach(function(f){s[f.key]=''});return s};
ID.headers=function(cfg){return cfg.fields.filter(function(f){return f.on}).map(function(f){return f.label}).concat(['Photo File Name'])};
ID.blankSheet=function(cfg){
  var sample={name:'Aarav Sharma',cls:'8',sec:'A',roll:'1',adm:'A-1001',dob:'14-03-2012',blood:'B+',father:'Rakesh Sharma',phone:'9876543210',address:'12 Park Road, Pune'};
  return [ID.headers(cfg),cfg.fields.filter(function(f){return f.on}).map(function(f){return sample[f.key]||'Sample'}).concat(['A-1001.jpg'])];
};
ID.guessMapping=function(headers,cfg){
  var used={},ln={};cfg.fields.forEach(function(f){ln[S.norm(f.label)]=f.key});
  return headers.map(function(h){var n=S.norm(h);
    if(ln[n]&&!used[ln[n]]){used[ln[n]]=1;return {type:'field',key:ln[n]}}
    if(!used.photo&&(n==='photofilename'||ID.ALIASES.photo.indexOf(n)>=0)){used.photo=1;return {type:'photo'}}
    for(var k in ID.ALIASES){if(k!=='photo'&&!used[k]&&ID.ALIASES[k].indexOf(n)>=0){used[k]=1;return {type:'field',key:k}}}
    return {type:'ignore'}});
};
ID.mapRows=function(rows,map,cfg){
  return rows.map(function(r){var s=ID.blankStudent(cfg);s.photoFile='';
    map.forEach(function(m,i){var v=r[i]==null?'':String(r[i]).trim();if(m.type==='field')s[m.key]=m.key==='dob'?S.excelDate(v):v;else if(m.type==='photo')s.photoFile=v});return s});
};
ID.validate=function(students,cfg){
  var errs=[],warns=[],seen={},hasAdm=cfg.fields.some(function(f){return f.key==='adm'&&f.on});
  students.forEach(function(s,i){var r=i+1,nm=s.name||('Row '+r);
    if(!String(s.name||'').trim())errs.push({row:i,field:'name',msg:'Row '+r+': student name is missing.'});
    if(hasAdm&&String(s.adm||'').trim()){var k=String(s.adm).trim().toLowerCase();if(seen[k]!=null)errs.push({row:i,field:'adm',msg:nm+': admission number '+s.adm+' is repeated (also on row '+(seen[k]+1)+').'});else seen[k]=i}
    if(!s.photo)warns.push({row:i,field:'photo',msg:nm+' has no photo yet (a placeholder will be printed).'});
    if(s.phone&&String(s.phone).replace(/\D/g,'').length<7)warns.push({row:i,field:'phone',msg:nm+': phone number looks too short.'});
  });
  return {errors:errs,warnings:warns};
};
ID.matchPhotos=function(students,files){
  /* files: [{name,dataUrl}] matched by photo file name, admission no, roll no or student name */
  var byName={};files.forEach(function(f){byName[S.norm(f.name.replace(/\.[^.]+$/,''))]=f;byName[S.norm(f.name)]=f});
  var matched=0,left=files.slice();
  students.forEach(function(s){
    var keys=[s.photoFile&&S.norm(String(s.photoFile).replace(/\.[^.]+$/,'')),s.adm&&S.norm(s.adm),s.roll&&s.cls&&S.norm(s.cls+s.sec+s.roll),s.name&&S.norm(s.name),s.roll&&S.norm(s.roll)].filter(Boolean);
    for(var i=0;i<keys.length;i++){var f=byName[keys[i]];if(f){s.photo=f.dataUrl;matched++;left=left.filter(function(x){return x!==f});break}}
  });
  return {matched:matched,unmatched:left.map(function(f){return f.name})};
};

/* ---------- rendering ---------- */
ID.DIM={l:{w:324,h:204},p:{w:204,h:324}};
ID.css=''+
'.idc{position:relative;overflow:hidden;background:#fff;color:#1a1a1a;font-family:var(--ff);box-sizing:border-box;border-radius:10px;font-size:10px;line-height:1.3}'+
'.idc *{box-sizing:border-box}.idc div,.idc p{margin:0}'+
'.idc.l{width:324px;height:204px}.idc.p{width:204px;height:324px}'+
'.idc-ph{background:#e8ecf3;color:#7a869c;display:flex;align-items:center;justify-content:center;font-weight:700;overflow:hidden;flex:none}'+
'.idc-ph img{width:100%;height:100%;object-fit:cover;display:block}'+
'.idc-logo{width:26px;height:26px;object-fit:contain;background:#fff;border-radius:5px;flex:none}'+
'.idc-sn{font-weight:700;font-size:11px;line-height:1.15}.idc-ad{font-size:7.5px;opacity:.9}'+
'.idc-name{font-weight:700;font-size:14px;color:var(--ac);line-height:1.15}'+
'.idc-rows{margin-top:5px}.idc-rows div{display:flex;gap:4px;padding:1.5px 0;border-bottom:1px dotted #d2d6de}.idc-rows b{font-weight:600;color:#444;min-width:44px;flex:none}.idc-rows span{overflow-wrap:anywhere}'+
'.idc-qr{width:44px;height:44px;flex:none}'+
/* classic (landscape) */
'.idc[data-lay="classic"] .idc-top{display:flex;align-items:center;gap:7px;background:var(--ac);color:#fff;padding:7px 10px}'+
'.idc[data-lay="classic"] .idc-body{display:flex;gap:10px;padding:9px 10px}'+
'.idc[data-lay="classic"] .idc-ph{width:70px;height:88px;border-radius:6px;border:2px solid var(--ac)}'+
'.idc[data-lay="classic"] .idc-main{flex:1;min-width:0}'+
'.idc[data-lay="classic"] .idc-bot{position:absolute;left:0;right:0;bottom:0;height:14px;background:var(--ac);color:#fff;font-size:7px;display:flex;align-items:center;justify-content:space-between;padding:0 10px}'+
'.idc[data-lay="classic"] .idc-qr{position:absolute;right:10px;bottom:20px}'+
/* badge (landscape, photo right) */
'.idc[data-lay="badge"] .idc-top{display:flex;align-items:center;gap:7px;border-bottom:3px solid var(--ac);padding:7px 10px;color:var(--ac)}'+
'.idc[data-lay="badge"] .idc-body{display:flex;flex-direction:row-reverse;gap:10px;padding:9px 10px}'+
'.idc[data-lay="badge"] .idc-ph{width:72px;height:80px;border-radius:50% 50% 8px 8px;border:3px solid var(--ac)}'+
'.idc[data-lay="badge"] .idc-main{flex:1;min-width:0}'+
'.idc[data-lay="badge"] .idc-bot{position:absolute;left:0;right:0;bottom:0;padding:3px 10px;font-size:7px;background:#f1f3f8;color:#444;display:flex;justify-content:space-between}'+
'.idc[data-lay="badge"] .idc-qr{position:absolute;right:12px;bottom:19px;width:38px;height:38px}'+
/* strip (landscape) */
'.idc[data-lay="strip"]{padding-left:34px}.idc[data-lay="strip"]:before{content:"";position:absolute;left:0;top:0;bottom:0;width:26px;background:var(--ac)}'+
'.idc[data-lay="strip"] .idc-top{display:flex;align-items:center;gap:7px;padding:9px 10px 5px 4px;color:var(--ac)}'+
'.idc[data-lay="strip"] .idc-body{display:flex;gap:10px;padding:4px 10px 0 4px}'+
'.idc[data-lay="strip"] .idc-ph{width:66px;height:84px;border-radius:4px}'+
'.idc[data-lay="strip"] .idc-main{flex:1;min-width:0}'+
'.idc[data-lay="strip"] .idc-bot{position:absolute;left:34px;right:10px;bottom:5px;font-size:7px;color:#555;display:flex;justify-content:space-between}'+
'.idc[data-lay="strip"] .idc-qr{position:absolute;right:10px;bottom:18px}'+
/* modern (portrait) */
'.idc[data-lay="modern"] .idc-top{background:var(--ac);color:#fff;text-align:center;padding:10px 8px 40px;border-radius:0 0 50% 50%/0 0 26px 26px}'+
'.idc[data-lay="modern"] .idc-top .idc-logo{margin:0 auto 3px;display:block}'+
'.idc[data-lay="modern"] .idc-ph{width:88px;height:88px;border-radius:50%;border:4px solid #fff;margin:-34px auto 0;box-shadow:0 2px 6px rgba(0,0,0,.25);position:relative}'+
'.idc[data-lay="modern"] .idc-main{padding:6px 12px;text-align:center}'+
'.idc[data-lay="modern"] .idc-rows div{justify-content:center;border:0}.idc[data-lay="modern"] .idc-rows b{min-width:0}'+
'.idc[data-lay="modern"] .idc-qr{position:absolute;right:8px;bottom:8px;width:38px;height:38px}'+
'.idc[data-lay="modern"] .idc-bot{position:absolute;left:0;right:0;bottom:0;height:10px;background:var(--ac)}'+
/* bold (portrait) */
'.idc[data-lay="bold"]{background:var(--ac);color:#fff}.idc[data-lay="bold"] .idc-top{text-align:center;padding:12px 8px 6px;color:#fff}.idc[data-lay="bold"] .idc-top .idc-logo{margin:0 auto 3px;display:block}'+
'.idc[data-lay="bold"] .idc-ph{width:96px;height:112px;border-radius:8px;margin:0 auto;border:3px solid #fff}'+
'.idc[data-lay="bold"] .idc-main{background:#fff;color:#1a1a1a;margin:10px 8px 0;padding:8px 10px;border-radius:10px;text-align:center}'+
'.idc[data-lay="bold"] .idc-rows div{justify-content:center;border:0;padding:1px 0}.idc[data-lay="bold"] .idc-rows b{min-width:0}'+
'.idc[data-lay="bold"] .idc-qr{position:absolute;right:10px;bottom:8px;width:34px;height:34px;background:#fff;padding:2px;border-radius:4px}'+
'.idc[data-lay="bold"] .idc-bot{position:absolute;left:10px;bottom:8px;font-size:7px;color:#fff;max-width:110px}'+
/* simple (portrait) */
'.idc[data-lay="simple"] .idc-top{text-align:center;padding:12px 8px 6px;border-bottom:2px solid var(--ac);color:var(--ac)}.idc[data-lay="simple"] .idc-top .idc-logo{margin:0 auto 3px;display:block}'+
'.idc[data-lay="simple"] .idc-ph{width:84px;height:104px;border-radius:4px;margin:10px auto 0;border:2px solid var(--ac)}'+
'.idc[data-lay="simple"] .idc-main{padding:6px 12px;text-align:center}'+
'.idc[data-lay="simple"] .idc-rows div{justify-content:center;border:0}.idc[data-lay="simple"] .idc-rows b{min-width:0}'+
'.idc[data-lay="simple"] .idc-qr{position:absolute;right:8px;bottom:8px;width:36px;height:36px}'+
'.idc[data-lay="simple"] .idc-bot{position:absolute;left:0;right:0;bottom:0;height:8px;background:var(--ac)}'+
'.idc[data-lay="modern"] .idc-bot span,.idc[data-lay="simple"] .idc-bot span{display:none}'+
/* back */
'.idc-back{padding:14px 16px;display:flex;flex-direction:column;height:100%}.idc-back .idc-bh{font-weight:700;color:var(--ac);font-size:11px;border-bottom:2px solid var(--ac);padding-bottom:4px;margin-bottom:6px}'+
'.idc-back p{margin:0 0 5px!important;font-size:8.5px}.idc-back .sig{margin-top:auto;text-align:right}.idc-back .sig img{height:28px;display:block;margin-left:auto}.idc-back .sig div{border-top:1px solid #333;display:inline-block;padding-top:2px;font-size:8px;min-width:90px;text-align:center}'+
/* A4 sheet */
'.idc-sheet{width:794px;height:1123px;padding:34px 38px;display:grid;gap:14px;justify-content:center;align-content:start;page-break-after:always;break-after:page;background:#fff}'+
'.idc-sheet.l{grid-template-columns:repeat(2,324px);grid-auto-rows:204px}.idc-sheet.p{grid-template-columns:repeat(3,204px);grid-auto-rows:324px;gap:16px 18px}'+
'.idc-sheet .idc{outline:1px dashed #b9bfcc;outline-offset:2px}';

ID.qrUrl=function(text){
  try{var q=window.qrcode(0,'M');q.addData(text);q.make();return q.createDataURL(4,0)}catch(e){return ''}
};
ID.qrText=function(s,cfg){return [cfg.school.name,s.adm||s.roll||'',s.name].filter(Boolean).join(' | ')};
ID.render=function(s,cfg,side){
  var t=cfg.tpl,L=ID.LAYOUTS.filter(function(x){return x.id===t.layout})[0]||ID.LAYOUTS[0],o=L.orient,sc=cfg.school;
  var font=S.FONTS.filter(function(f){return f.n===t.font})[0]||S.FONTS[0];
  var open='<div class="idc '+o+'" data-lay="'+L.id+'" style="--ac:'+esc(t.color)+';--ff:'+font.css.replace(/"/g,"'")+'">';
  if(side==='back'){
    return open+'<div class="idc-back"><div class="idc-bh">'+esc(sc.name||'School Name')+'</div>'+
      (cfg.opts.backNote?'<p>'+esc(cfg.opts.backNote)+'</p>':'')+(sc.address?'<p><b>Address:</b> '+esc(sc.address)+'</p>':'')+(sc.phone?'<p><b>Phone:</b> '+esc(sc.phone)+'</p>':'')+(sc.website?'<p>'+esc(sc.website)+'</p>':'')+
      (s.address&&cfg.fields.some(function(f){return f.key==='address'&&f.on})?'<p><b>Student address:</b> '+esc(s.address)+'</p>':'')+
      '<div class="sig">'+(sc.sign?'<img src="'+sc.sign+'" alt="">':'')+'<div>'+esc(sc.signLabel||'Principal')+'</div></div></div></div>';
  }
  var rows=cfg.fields.filter(function(f){return f.on&&f.key!=='name'&&f.key!=='address'}).map(function(f){var v=s[f.key];if(f.key==='cls'){var c=[s.cls,s.sec].filter(Boolean).join(' - ');if(cfg.fields.some(function(x){return x.key==='sec'&&x.on}))v=c}
    if(f.key==='sec'&&cfg.fields.some(function(x){return x.key==='cls'&&x.on}))return '';
    return v?'<div><b>'+esc(f.label)+'</b><span>'+esc(v)+'</span></div>':''}).join('');
  var ini=(s.name||'?').trim().split(/\s+/).map(function(w){return w[0]}).slice(0,2).join('').toUpperCase();
  var photo='<div class="idc-ph">'+(s.photo?'<img src="'+s.photo+'" alt="">':esc(ini))+'</div>';
  var qr=cfg.opts.qr?'<img class="idc-qr" alt="" src="'+ID.qrUrl(ID.qrText(s,cfg))+'">':'';
  var head='<div class="idc-top">'+(sc.logo?'<img class="idc-logo" src="'+sc.logo+'" alt="">':'')+'<div><div class="idc-sn">'+esc(sc.name||'School Name')+'</div>'+(sc.address&&o==='l'?'<div class="idc-ad">'+esc(sc.address.slice(0,60))+'</div>':'')+(sc.session?'<div class="idc-ad">Session '+esc(sc.session)+'</div>':'')+'</div></div>';
  var bot='<div class="idc-bot"><span>'+esc(cfg.opts.validText?'Valid: '+cfg.opts.validText:'')+'</span><span>'+esc(sc.phone||'')+'</span></div>';
  var main='<div class="idc-main"><div class="idc-name">'+esc(s.name||'Student Name')+'</div><div class="idc-rows">'+rows+'</div></div>';
  var body=(o==='l')?'<div class="idc-body">'+photo+main+'</div>':photo+main;
  return open+head+body+qr+bot+'</div>';
};
ID.sheets=function(cards,orient){
  /* cards: array of html strings, returns A4 sheet html with 10 landscape or 9 portrait cards per page */
  var per=orient==='l'?10:9,out=[];
  for(var i=0;i<cards.length;i+=per)out.push('<div class="idc-sheet '+orient+'">'+cards.slice(i,i+per).join('')+'</div>');
  return out.join('');
};
window.AOPIdCard=ID;
})();
