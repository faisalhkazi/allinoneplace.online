/* Report Card Maker engine: column setup, marks maths, 8 layouts, rendering. Runs in the browser only. */
(function(){
'use strict';
var S=window.AOPSchool,esc=S.esc;
var RC={};

RC.FIELDS=[
  {key:'name',label:'Student Name',on:true,req:true},{key:'roll',label:'Roll No',on:true},{key:'adm',label:'Admission No',on:false},
  {key:'cls',label:'Class',on:true},{key:'sec',label:'Section',on:true},{key:'dob',label:'Date of Birth',on:true},
  {key:'father',label:"Father's Name",on:true},{key:'mother',label:"Mother's Name",on:false},
  {key:'attP',label:'Days Present',on:true},{key:'attT',label:'Total Working Days',on:true},{key:'remarks',label:"Teacher's Remarks",on:true}
];
RC.ALIASES={
  name:['name','studentname','student','fullname','nameofstudent','pupilname'],roll:['roll','rollno','rollnumber','rollnum','srno','sno'],
  adm:['admission','admissionno','admno','admissionnumber','regno','registrationno'],cls:['class','std','standard','grade'],sec:['section','sec','division','div'],
  dob:['dob','dateofbirth','birthdate','birthday'],father:['father','fathername','fathersname','guardian','guardianname','parent','parentname'],
  mother:['mother','mothername','mothersname'],attP:['dayspresent','present','attendance','presentdays','attendancedays'],
  attT:['totalworkingdays','workingdays','totaldays','totalattendance','schooldays'],remarks:['remarks','remark','teachersremarks','teacherremarks','comments','comment']
};
RC.GRADING=[
  {min:90,grade:'A+',remark:'Outstanding'},{min:80,grade:'A',remark:'Excellent'},{min:70,grade:'B+',remark:'Very Good'},
  {min:60,grade:'B',remark:'Good'},{min:50,grade:'C',remark:'Satisfactory'},{min:33,grade:'D',remark:'Needs Improvement'},{min:0,grade:'E',remark:'Fail'}
];
RC.STARTERS={
  'Primary (Classes 1 to 5)':['English','Hindi','Mathematics','EVS','Drawing','Computer'],
  'Middle and Secondary':['English','Hindi','Mathematics','Science','Social Science','Computer'],
  'Senior Secondary (Science)':['English','Physics','Chemistry','Mathematics','Biology','Computer Science'],
  'Blank (I will add my own)':[]
};
RC.LAYOUTS=[
  {id:'classic',name:'Classic'},{id:'modern',name:'Modern'},{id:'elegant',name:'Elegant'},{id:'minimal',name:'Minimal'},
  {id:'bold',name:'Bold'},{id:'compact',name:'Compact'},{id:'academic',name:'Academic'},{id:'formal',name:'Formal'}
];
RC.defaults=function(){
  return {
    school:{name:'',tagline:'',address:'',logo:'',year:'',exam:'Annual Examination',title:'Progress Report',date:'',teacherLabel:'Class Teacher',principalLabel:'Principal',parentLabel:'Parent / Guardian'},
    fields:JSON.parse(JSON.stringify(RC.FIELDS)),
    subjects:RC.STARTERS['Middle and Secondary'].map(function(n){return {name:n,max:100}}),
    show:{total:true,pct:true,grade:true,rank:true,result:true,subjectGrade:true,attendancePct:true,gradingKey:true},
    passPct:33,failIfAnyBelow:true,
    grading:JSON.parse(JSON.stringify(RC.GRADING)),
    tpl:{layout:'classic',color:'#1f3a68',font:'Arial'}
  };
};

/* ---------- sheet headers ---------- */
RC.headers=function(cfg){
  return cfg.fields.filter(function(f){return f.on}).map(function(f){return f.label}).concat(cfg.subjects.map(function(s){return s.name}));
};
RC.blankSheet=function(cfg){
  var h=RC.headers(cfg),ex=[];
  var sample={name:'Aarav Sharma',roll:'1',adm:'A-1001',cls:'8',sec:'A',dob:'14-03-2012',father:'Rakesh Sharma',mother:'Sunita Sharma',attP:'210',attT:'225',remarks:'Keep up the good work.'};
  var row=cfg.fields.filter(function(f){return f.on}).map(function(f){return sample[f.key]||'Sample'}).concat(cfg.subjects.map(function(s,i){return String(Math.round(s.max*(0.92-i*0.04)))}));
  return [h,row];
};

/* ---------- map an uploaded table to students ---------- */
RC.guessMapping=function(headers,cfg){
  /* returns array parallel to headers: {type:'ignore'|'field'|'subject', key, name} */
  var used={},subjectNorm={};cfg.subjects.forEach(function(s){subjectNorm[S.norm(s.name)]=s.name});
  var labelNorm={};cfg.fields.forEach(function(f){labelNorm[S.norm(f.label)]=f.key});
  return headers.map(function(h){
    var n=S.norm(h);
    if(labelNorm[n]&&!used[labelNorm[n]]){used[labelNorm[n]]=1;return {type:'field',key:labelNorm[n]}}
    if(subjectNorm[n])return {type:'subject',name:subjectNorm[n]};
    for(var k in RC.ALIASES){if(!used[k]&&RC.ALIASES[k].indexOf(n)>=0){used[k]=1;return {type:'field',key:k}}}
    return {type:'ignore'};
  });
};
RC.mapRows=function(rows,mapping,cfg){
  var out=[];
  rows.forEach(function(r){
    var st={marks:{}};
    mapping.forEach(function(m,i){
      var v=r[i]==null?'':String(r[i]).trim();
      if(m.type==='field'){st[m.key]=(m.key==='dob')?S.excelDate(v):v}
      else if(m.type==='subject'){st.marks[m.name]=v}
    });
    cfg.subjects.forEach(function(s){if(st.marks[s.name]==null)st.marks[s.name]=''});
    cfg.fields.forEach(function(f){if(st[f.key]==null)st[f.key]=''});
    out.push(st);
  });
  return out;
};
RC.blankStudent=function(cfg){var st={marks:{}};cfg.fields.forEach(function(f){st[f.key]=''});cfg.subjects.forEach(function(s){st.marks[s.name]=''});return st};

/* ---------- validation ---------- */
RC.parseMark=function(v){
  v=String(v==null?'':v).trim();if(v==='')return {blank:true};
  if(/^(ab|abs|absent|a)$/i.test(v))return {absent:true};
  var n=Number(v);if(!isFinite(n))return {bad:true};return {n:n};
};
RC.validate=function(students,cfg){
  var errs=[],warns=[],seen={};
  students.forEach(function(st,i){
    var r=i+1,nm=st.name||('Row '+r);
    if(!String(st.name||'').trim())errs.push({row:i,field:'name',msg:'Row '+r+': student name is missing.'});
    var rk=(cfg.fields.filter(function(f){return f.key==='roll'&&f.on}).length)?[String(st.cls||'').trim().toLowerCase(),String(st.sec||'').trim().toLowerCase(),String(st.roll||'').trim().toLowerCase()].join('|'):'';
    if(rk&&String(st.roll||'').trim()){if(seen[rk]!=null)errs.push({row:i,field:'roll',msg:nm+': roll number '+st.roll+' is repeated (also on row '+(seen[rk]+1)+').'});else seen[rk]=i}
    cfg.subjects.forEach(function(s){
      var m=RC.parseMark(st.marks[s.name]);
      if(m.bad)errs.push({row:i,field:'m:'+s.name,msg:nm+': "'+st.marks[s.name]+'" in '+s.name+' is not a number. Use a number, or AB for absent.'});
      else if(m.n!=null&&(m.n<0||m.n>s.max))errs.push({row:i,field:'m:'+s.name,msg:nm+': '+s.name+' marks '+m.n+' must be between 0 and '+s.max+'.'});
      else if(m.blank)warns.push({row:i,field:'m:'+s.name,msg:nm+': no marks entered for '+s.name+' (it will be left out of the total).'});
    });
    var p=Number(st.attP),t=Number(st.attT);
    if(st.attP!==''&&st.attP!=null&&!isFinite(p))errs.push({row:i,field:'attP',msg:nm+': days present must be a number.'});
    if(st.attT!==''&&st.attT!=null&&!isFinite(t))errs.push({row:i,field:'attT',msg:nm+': total working days must be a number.'});
    if(isFinite(p)&&isFinite(t)&&st.attP!==''&&st.attT!==''&&p>t)errs.push({row:i,field:'attP',msg:nm+': days present ('+p+') is more than total days ('+t+').'});
  });
  return {errors:errs,warnings:warns};
};

/* ---------- maths ---------- */
RC.gradeFor=function(pct,cfg){
  var g=cfg.grading.slice().sort(function(a,b){return b.min-a.min});
  for(var i=0;i<g.length;i++)if(pct>=g[i].min)return g[i];
  return g[g.length-1]||{grade:'-',remark:''};
};
RC.compute=function(students,cfg){
  var res=students.map(function(st){
    var total=0,maxT=0,fail=false,absent=false,subs=[];
    cfg.subjects.forEach(function(s){
      var m=RC.parseMark(st.marks[s.name]),row={name:s.name,max:s.max,txt:'',grade:''};
      if(m.n!=null){total+=m.n;maxT+=s.max;row.txt=String(+m.n.toFixed(2));var p=m.n/s.max*100;row.grade=RC.gradeFor(p,cfg).grade;if(p<cfg.passPct)fail=true}
      else if(m.absent){maxT+=s.max;row.txt='AB';row.grade='-';absent=true;fail=true}
      else row.txt='-';
      subs.push(row);
    });
    var pct=maxT?total/maxT*100:0,g=RC.gradeFor(pct,cfg);
    var result=maxT===0?'-':((cfg.failIfAnyBelow?!fail:pct>=cfg.passPct)?'PASS':'FAIL');
    var p=Number(st.attP),t=Number(st.attT),att=(isFinite(p)&&isFinite(t)&&t>0&&st.attP!==''&&st.attT!=='')?p/t*100:null;
    return {total:+total.toFixed(2),maxTotal:maxT,pct:pct,grade:g.grade,remark:g.remark,result:result,subs:subs,att:att,rank:0};
  });
  /* rank within the same class and section */
  var groups={};
  students.forEach(function(st,i){var k=String(st.cls||'').trim().toLowerCase()+'|'+String(st.sec||'').trim().toLowerCase();(groups[k]=groups[k]||[]).push(i)});
  Object.keys(groups).forEach(function(k){
    var ids=groups[k].filter(function(i){return res[i].maxTotal>0}).sort(function(a,b){return res[b].pct-res[a].pct});
    var rank=0,prev=null;ids.forEach(function(i,pos){if(prev===null||res[i].pct<prev-1e-9)rank=pos+1;prev=res[i].pct;res[i].rank=rank});
  });
  return res;
};

/* ---------- rendering ---------- */
RC.css=''+
'.rc{width:794px;height:1123px;box-sizing:border-box;background:#fff;color:#1a1a1a;font-family:var(--ff);font-size:var(--fs);line-height:1.35;position:relative;overflow:hidden;page-break-after:always;break-after:page}'+
'.rc *{box-sizing:border-box}.rc div,.rc table,.rc p{margin:0}'+
'.rc-in{position:absolute;inset:0;padding:34px 44px;display:flex;flex-direction:column}'+
'.rc-head{display:flex;align-items:center;gap:18px;padding-bottom:12px;border-bottom:3px solid var(--ac)}'+
'.rc-logo{width:84px;height:84px;object-fit:contain;flex:none}'+
'.rc-hd{flex:1;text-align:center}'+
'.rc-school{font-size:2em;font-weight:700;color:var(--ac);line-height:1.15;letter-spacing:.01em}'+
'.rc-tag{font-style:italic;color:#444;margin-top:2px}.rc-addr{font-size:.86em;color:#555;margin-top:2px}'+
'.rc-title{margin:16px 0 12px;text-align:center;font-weight:700;letter-spacing:.14em;text-transform:uppercase;font-size:1.12em;color:#111}'+
'.rc-title span{display:block;font-weight:400;letter-spacing:.06em;font-size:.86em;color:#444;margin-top:2px;text-transform:none}'+
'.rc-info{display:grid;grid-template-columns:1fr 1fr;gap:8px 26px;padding:12px 16px;border:1px solid #cfcfcf;border-radius:6px;margin-bottom:14px}'+
'.rc-info div{display:flex;gap:6px;border-bottom:1px dotted #cfcfcf;padding-bottom:2px;min-width:0}.rc-info b{font-weight:600;color:#333;white-space:nowrap}.rc-info span{overflow-wrap:anywhere}'+
'.rc-marks{width:100%;border-collapse:collapse;margin-bottom:12px}'+
'.rc-marks th{background:var(--ac);color:#fff;padding:7px 8px;text-align:center;font-weight:600;border:1px solid var(--ac)}'+
'.rc-marks th:first-child,.rc-marks td:first-child{text-align:left}'+
'.rc-marks td{padding:var(--rp,9px) 8px;border:1px solid #cfcfcf;text-align:center}'+
'.rc-marks tfoot td{font-weight:700;background:#f2f4f8}'+
'.rc-sum{display:grid;grid-template-columns:repeat(auto-fit,minmax(110px,1fr));gap:8px;margin-bottom:12px}'+
'.rc-sum div{border:1px solid var(--ac);border-radius:6px;padding:10px 8px;text-align:center}.rc-sum small{display:block;color:#555;font-size:.78em;text-transform:uppercase;letter-spacing:.06em}.rc-sum strong{font-size:1.15em;color:var(--ac)}'+
'.rc-sum .res-pass strong{color:#1b7f3b}.rc-sum .res-fail strong{color:#b3261e}'+
'.rc-rem{border:1px solid #cfcfcf;border-radius:6px;padding:10px 14px;margin-bottom:14px;min-height:84px}.rc-rem b{color:var(--ac)}'+
'.rc-key{font-size:.74em;color:#555;margin-bottom:10px}'+
'.rc .rc-sign{margin-top:auto;display:flex;justify-content:space-between;gap:24px;padding-top:40px}'+
'.rc-sign div{flex:1;text-align:center;border-top:1px solid #333;padding-top:4px;font-size:.88em}'+
'.rc-foot{display:flex;justify-content:space-between;font-size:.8em;color:#555;margin-top:10px}'+
/* layouts */
'.rc[data-lay="classic"] .rc-in{border:2px solid var(--ac);margin:14px;inset:0;padding:22px 30px}'+
'.rc[data-lay="modern"] .rc-head{background:var(--ac);color:#fff;margin:-34px -44px 0;padding:26px 44px;border:0}.rc[data-lay="modern"] .rc-school,.rc[data-lay="modern"] .rc-tag,.rc[data-lay="modern"] .rc-addr{color:#fff}.rc[data-lay="modern"] .rc-hd{text-align:left}.rc[data-lay="modern"] .rc-marks tbody tr:nth-child(even) td{background:#f5f7fb}.rc[data-lay="modern"] .rc-logo{background:#fff;border-radius:10px;padding:4px}'+
'.rc[data-lay="elegant"] .rc-in{margin:12px;border:1px solid var(--ac);outline:4px double var(--ac);outline-offset:-9px;padding:30px 40px;inset:0}.rc[data-lay="elegant"] .rc-head{flex-direction:column;border-bottom:1px solid var(--ac);text-align:center}.rc[data-lay="elegant"] .rc-school{font-variant:small-caps;font-size:2.1em}.rc[data-lay="elegant"] .rc-marks th{background:#fff;color:var(--ac);border:1px solid var(--ac);border-width:1px 0 2px}.rc[data-lay="elegant"] .rc-marks td{border-width:0 0 1px}'+
'.rc[data-lay="minimal"] .rc-head{border-bottom:1px solid #999}.rc[data-lay="minimal"] .rc-hd{text-align:left}.rc[data-lay="minimal"] .rc-school{font-size:1.7em}.rc[data-lay="minimal"] .rc-title{text-align:left}.rc[data-lay="minimal"] .rc-info{border:0;padding:0}.rc[data-lay="minimal"] .rc-marks th{background:#fff;color:#111;border-width:0 0 2px;border-color:var(--ac)}.rc[data-lay="minimal"] .rc-marks td{border-width:0 0 1px}.rc[data-lay="minimal"] .rc-sum div{border:0;border-top:3px solid var(--ac);border-radius:0;text-align:left;padding-left:0}'+
'.rc[data-lay="bold"] .rc-in{padding-left:70px}.rc[data-lay="bold"]:before{content:"";position:absolute;left:0;top:0;bottom:0;width:30px;background:var(--ac)}.rc[data-lay="bold"] .rc-school{font-size:2.3em;text-transform:uppercase}.rc[data-lay="bold"] .rc-title{background:var(--ac);color:#fff;padding:6px;border-radius:4px}.rc[data-lay="bold"] .rc-title span{color:#fff}.rc[data-lay="bold"] .rc-head{border-bottom:0}'+
'.rc[data-lay="compact"]{font-size:calc(var(--fs) - 1px)}.rc[data-lay="compact"] .rc-in{padding:26px 38px}.rc[data-lay="compact"] .rc-logo{width:64px;height:64px}.rc[data-lay="compact"] .rc-info{grid-template-columns:1fr 1fr 1fr}'+
'.rc[data-lay="academic"] .rc-info{grid-template-columns:1fr 1fr;gap:0;padding:0;border-radius:0}.rc[data-lay="academic"] .rc-info div{padding:5px 10px;border:0;border-bottom:1px solid #d6d6d6}.rc[data-lay="academic"] .rc-info div:nth-child(odd){background:#f3f5f9}.rc[data-lay="academic"] .rc-marks th{background:#333;border-color:#333}'+
'.rc[data-lay="formal"] .rc-in{margin:16px;border:6px solid var(--ac);padding:22px 28px;inset:0}.rc[data-lay="formal"] .rc-head{border-bottom:0;flex-direction:column;text-align:center}.rc[data-lay="formal"] .rc-title{background:var(--ac);color:#fff;padding:7px;margin:10px -28px 12px}.rc[data-lay="formal"] .rc-title span{color:#fff}';

RC.render=function(st,c,cfg){
  var sc=cfg.school,t=cfg.tpl,show=cfg.show,F={};cfg.fields.forEach(function(f){if(f.on)F[f.key]=f});
  var font=S.FONTS.filter(function(f){return f.n===t.font})[0]||S.FONTS[0];
  var info=cfg.fields.filter(function(f){return f.on&&f.key!=='attP'&&f.key!=='attT'&&f.key!=='remarks'}).map(function(f){
    var v=st[f.key];if(f.key==='name')return '<div style="grid-column:1/-1"><b>'+esc(f.label)+':</b><span><strong>'+esc(v)+'</strong></span></div>';
    return '<div><b>'+esc(f.label)+':</b><span>'+esc(v||'-')+'</span></div>';
  }).join('');
  var rows=c.subs.map(function(r){return '<tr><td>'+esc(r.name)+'</td><td>'+r.max+'</td><td>'+esc(r.txt)+'</td>'+(show.subjectGrade?'<td>'+esc(r.grade)+'</td>':'')+'</tr>'}).join('');
  var cols=show.subjectGrade?4:3;
  var foot=show.total?'<tfoot><tr><td>Total</td><td>'+c.maxTotal+'</td><td>'+c.total+'</td>'+(show.subjectGrade?'<td>'+(show.grade?esc(c.grade):'')+'</td>':'')+'</tr></tfoot>':'';
  var sum='';
  if(show.pct)sum+='<div><small>Percentage</small><strong>'+c.pct.toFixed(1)+'%</strong></div>';
  if(show.grade)sum+='<div><small>Grade</small><strong>'+esc(c.grade)+'</strong></div>';
  if(show.rank&&c.rank)sum+='<div><small>Rank</small><strong>'+c.rank+'</strong></div>';
  if(show.result)sum+='<div class="'+(c.result==='PASS'?'res-pass':c.result==='FAIL'?'res-fail':'')+'"><small>Result</small><strong>'+esc(c.result)+'</strong></div>';
  if(F.attP&&F.attT){var ap=(show.attendancePct&&c.att!=null)?' ('+c.att.toFixed(0)+'%)':'';sum+='<div><small>Attendance</small><strong>'+esc(st.attP||'-')+' / '+esc(st.attT||'-')+esc(ap)+'</strong></div>'}
  var rem='';
  if(F.remarks){var txt=String(st.remarks||'').trim()||c.remark;rem='<div class="rc-rem"><b>'+esc(F.remarks.label)+':</b> '+esc(txt)+'</div>'}
  var key=show.gradingKey?'<div class="rc-key"><b>Grading:</b> '+cfg.grading.slice().sort(function(a,b){return b.min-a.min}).map(function(g){return esc(g.grade)+' ('+g.min+'%+)'}).join(' &middot; ')+' &middot; Pass mark '+cfg.passPct+'%. AB = Absent.</div>':'';
  var titleSub=[sc.exam,sc.year].filter(Boolean).join(' | ');
  return '<div class="rc" data-lay="'+esc(t.layout)+'" style="--ac:'+esc(t.color)+';--ff:'+font.css.replace(/"/g,"'")+';--fs:13px;--rp:'+(cfg.subjects.length<=6?17:cfg.subjects.length<=8?13:cfg.subjects.length<=11?9:6)+'px"><div class="rc-in">'+
    '<div class="rc-head">'+(sc.logo?'<img class="rc-logo" src="'+sc.logo+'" alt="">':'')+'<div class="rc-hd"><div class="rc-school">'+esc(sc.name||'School Name')+'</div>'+(sc.tagline?'<div class="rc-tag">'+esc(sc.tagline)+'</div>':'')+(sc.address?'<div class="rc-addr">'+esc(sc.address)+'</div>':'')+'</div></div>'+
    '<div class="rc-title">'+esc(sc.title||'Progress Report')+(titleSub?'<span>'+esc(titleSub)+'</span>':'')+'</div>'+
    '<div class="rc-info">'+info+'</div>'+
    '<table class="rc-marks"><thead><tr><th>Subject</th><th>Max Marks</th><th>Marks Obtained</th>'+(show.subjectGrade?'<th>Grade</th>':'')+'</tr></thead><tbody>'+rows+'</tbody>'+foot+'</table>'+
    (sum?'<div class="rc-sum">'+sum+'</div>':'')+rem+key+
    '<div class="rc-sign"><div>'+esc(sc.teacherLabel||'Class Teacher')+'</div><div>'+esc(sc.principalLabel||'Principal')+'</div><div>'+esc(sc.parentLabel||'Parent / Guardian')+'</div></div>'+
    (sc.date?'<div class="rc-foot"><span>Date: '+esc(sc.date)+'</span><span></span></div>':'')+
    '</div></div>';
};
window.AOPReportCard=RC;
})();
