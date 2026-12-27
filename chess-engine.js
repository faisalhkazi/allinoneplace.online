/* Chess rules and computer opponent for /gaming/chess/. Used by the page and, as a Web Worker, for the bot's thinking. */
/* ---- rules ---- board: 64 chars, index 0 = a8. Upper case = White. */
var FILES='abcdefgh',START='rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1';
var STEPS={n:[[1,2],[2,1],[-1,2],[-2,1],[1,-2],[2,-1],[-1,-2],[-2,-1]],b:[[1,1],[1,-1],[-1,1],[-1,-1]],r:[[1,0],[-1,0],[0,1],[0,-1]]};
STEPS.q=STEPS.k=STEPS.b.concat(STEPS.r);
function fromFen(f){
  var p=f.split(' '),b=[];p[0].replace(/\//g,'').split('').forEach(function(c){if(c>='1'&&c<='8')for(var i=0;i<+c;i++)b.push('.');else b.push(c)});
  return {b:b,turn:p[1],castle:p[2]==='-'?'':p[2],ep:p[3]==='-'?-1:idx(p[3]),half:+(p[4]||0),full:+(p[5]||1)};
}
function idx(s){return (8-+s[1])*8+FILES.indexOf(s[0])}
function name(i){return FILES[i%8]+(8-Math.floor(i/8))}
function colour(c){return c==='.'?null:(c===c.toUpperCase()?'w':'b')}
function on(r,f){return r>=0&&r<8&&f>=0&&f<8}
function attacked(b,sq,by){
  var r=sq>>3,f=sq&7,i,k,rr,ff,c,pr=by==='w'?1:-1;
  var P=function(t){return by==='w'?t.toUpperCase():t};
  for(k=-1;k<=1;k+=2){if(on(r+pr,f+k)&&b[(r+pr)*8+f+k]===P('p'))return true}
  var jump=function(list,t){return list.some(function(d){var a=r+d[0],z=f+d[1];return on(a,z)&&b[a*8+z]===P(t)})};
  if(jump(STEPS.n,'n')||jump(STEPS.k,'k'))return true;
  for(i=0;i<8;i++){
    var d=STEPS.q[i],diag=d[0]!==0&&d[1]!==0;rr=r+d[0];ff=f+d[1];
    while(on(rr,ff)){c=b[rr*8+ff];if(c!=='.'){if(c===P('q')||c===P(diag?'b':'r'))return true;break}rr+=d[0];ff+=d[1]}
  }
  return false;
}
function inCheck(s,col){return attacked(s.b,s.b.indexOf(col==='w'?'K':'k'),col==='w'?'b':'w')}
function pseudo(s){
  var b=s.b,me=s.turn,out=[],i;
  var add=function(f,t,x){var m={f:f,t:t};for(var k in x)m[k]=x[k];out.push(m)};
  for(i=0;i<64;i++){
    var c=b[i];if(colour(c)!==me)continue;
    var t=c.toLowerCase(),r=i>>3,f=i&7;
    if(t==='p'){
      var dir=me==='w'?-1:1,start=me==='w'?6:1,end=me==='w'?0:7,nr=r+dir;
      var push=function(to,x){if((to>>3)===end)['q','r','b','n'].forEach(function(p){add(i,to,{promo:p})});else add(i,to,x)};
      if(b[nr*8+f]==='.'){push(nr*8+f);if(r===start&&b[(r+2*dir)*8+f]==='.')add(i,(r+2*dir)*8+f,{dbl:1})}
      [-1,1].forEach(function(df){
        if(!on(nr,f+df))return;var to=nr*8+f+df;
        if(b[to]!=='.'&&colour(b[to])!==me)push(to);
        else if(to===s.ep)add(i,to,{ep:1});
      });
    }else{
      var slide=t==='b'||t==='r'||t==='q';
      STEPS[t].forEach(function(d){
        var a=r+d[0],z=f+d[1];
        while(on(a,z)){var q=b[a*8+z];if(colour(q)!==me)add(i,a*8+z);if(q!=='.'||!slide)break;a+=d[0];z+=d[1]}
      });
      if(t==='k'&&i===(me==='w'?60:4)){
        var opp=me==='w'?'b':'w',K=me==='w'?'K':'k',Q=me==='w'?'Q':'q',R=me==='w'?'R':'r';
        if(s.castle.indexOf(K)>=0&&b[i+3]===R&&b[i+1]==='.'&&b[i+2]==='.'&&!attacked(b,i,opp)&&!attacked(b,i+1,opp)&&!attacked(b,i+2,opp))add(i,i+2,{castle:'k'});
        if(s.castle.indexOf(Q)>=0&&b[i-4]===R&&b[i-1]==='.'&&b[i-2]==='.'&&b[i-3]==='.'&&!attacked(b,i,opp)&&!attacked(b,i-1,opp)&&!attacked(b,i-2,opp))add(i,i-2,{castle:'q'});
      }
    }
  }
  return out;
}
var RIGHTS={0:'q',4:'kq',7:'k',56:'Q',60:'KQ',63:'K'};
function apply(s,m){
  var b=s.b.slice(),p=b[m.f],cap=b[m.t];
  b[m.f]='.';b[m.t]=m.promo?(s.turn==='w'?m.promo.toUpperCase():m.promo):p;
  if(m.ep)b[m.t+(s.turn==='w'?8:-8)]='.';
  if(m.castle==='k'){b[m.f+1]=b[m.f+3];b[m.f+3]='.'}
  if(m.castle==='q'){b[m.f-1]=b[m.f-4];b[m.f-4]='.'}
  var castle=s.castle;[m.f,m.t].forEach(function(q){if(RIGHTS[q])castle=castle.split('').filter(function(c){return RIGHTS[q].indexOf(c)<0}).join('')});
  return {b:b,turn:s.turn==='w'?'b':'w',castle:castle,ep:m.dbl?(m.f+m.t)/2:-1,half:(p.toLowerCase()==='p'||cap!=='.'||m.ep)?0:s.half+1,full:s.full+(s.turn==='b'?1:0)};
}
function legal(s){return pseudo(s).filter(function(m){return !inCheck(apply(s,m),s.turn)})}
function key(s){
  var ep=s.ep>=0&&legal(s).some(function(m){return m.ep})?s.ep:-1;
  return s.b.join('')+s.turn+s.castle+ep;
}
function insufficient(b){
  var rest=[];b.forEach(function(c,i){if(c!=='.'&&c.toLowerCase()!=='k')rest.push({t:c.toLowerCase(),sq:((i>>3)+(i&7))%2})});
  if(!rest.length)return true;
  if(rest.length===1&&(rest[0].t==='n'||rest[0].t==='b'))return true;
  return rest.every(function(x){return x.t==='b'&&x.sq===rest[0].sq});
}
function perft(s,d){if(!d)return 1;return legal(s).reduce(function(n,m){return n+perft(apply(s,m),d-1)},0)}

/* ---- computer opponent: iterative deepening alpha-beta, transposition table, killer moves ---- */
var VAL={p:100,n:320,b:330,r:500,q:900,k:0};
function pst(t,r,f,endg){ /* r = 0 on the player's own back rank */
  var c=3.5-Math.max(Math.abs(3.5-r),Math.abs(3.5-f));
  if(t==='p')return endg?r*r*4:r*r*2+(f>=2&&f<=5?r*4:0);
  if(t==='n')return c*14-25;
  if(t==='b')return c*8-10;
  if(t==='r')return r===6?20:(f===3||f===4?8:0);
  if(t==='q')return c*4;
  if(endg)return c*18-20;
  return r===0?(f===6||f===2?30:(f<3||f>5?15:0)):-r*12;
}
function evaluate(s){
  var v=0,i,c,t,w,mat=0,pairs=[0,0],files=[[0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0]];
  for(i=0;i<64;i++){c=s.b[i];if(c==='.')continue;t=c.toLowerCase();if(t!=='p')mat+=VAL[t];if(t==='b')pairs[c!==t?0:1]++;if(t==='p')files[c!==t?0:1][i&7]++}
  var endg=mat<=2600;
  for(i=0;i<64;i++){c=s.b[i];if(c==='.')continue;t=c.toLowerCase();w=c!==t;v+=(w?1:-1)*(VAL[t]+pst(t,w?7-(i>>3):i>>3,i&7,endg))}
  v+=(pairs[0]>1?30:0)-(pairs[1]>1?30:0);
  for(i=0;i<8;i++){v-=files[0][i]>1?(files[0][i]-1)*15:0;v+=files[1][i]>1?(files[1][i]-1)*15:0}
  return s.turn==='w'?v:-v;
}
var deadline=0,TIMEUP={},TT=new Map(),killers=[];
function moveId(m){return m.f*64+m.t}
function order(s,list,ttm,ply){
  var k=ply===undefined?null:killers[ply];
  list.forEach(function(m){
    var c=s.b[m.t],id=moveId(m);
    m.s=id===ttm?1e6:c!=='.'?10*VAL[c.toLowerCase()]-VAL[s.b[m.f].toLowerCase()]+10000:m.promo==='q'?9000:(k===id?5000:0);
  });
  return list.sort(function(a,b){return b.s-a.s});
}
function quiet(s,a,b,d){
  if(Date.now()>deadline)throw TIMEUP;
  var v=evaluate(s);if(v>=b)return v;if(v>a)a=v;if(d>=6)return a;
  var l=order(s,pseudo(s).filter(function(m){return s.b[m.t]!=='.'||m.promo==='q'}));
  for(var i=0;i<l.length;i++){
    var n=apply(s,l[i]);if(inCheck(n,s.turn))continue;
    v=-quiet(n,-b,-a,d+1);if(v>=b)return v;if(v>a)a=v;
  }
  return a;
}
function search(s,d,a,b,ply,smart){
  if(Date.now()>deadline)throw TIMEUP;
  if(s.half>=100)return 0;
  var check=inCheck(s,s.turn);
  if(smart&&check&&ply<12)d++; /* look further when in check */
  if(d<=0)return quiet(s,a,b,0);
  var k,hit,ttm=-1;
  if(smart){
    k=s.b.join('')+s.turn+s.castle+s.ep;hit=TT.get(k);
    if(hit){
      ttm=hit.m;
      if(hit.d>=d&&Math.abs(hit.v)<90000&&(hit.f===0||(hit.f===1&&hit.v>=b)||(hit.f===-1&&hit.v<=a)))return hit.v;
    }
  }
  var l=order(s,pseudo(s),ttm,ply),any=false,a0=a,bm=-1;
  for(var i=0;i<l.length;i++){
    var n=apply(s,l[i]);if(inCheck(n,s.turn))continue;any=true;
    var v=-search(n,d-1,-b,-a,ply+1,smart);
    if(v>=b){if(s.b[l[i].t]==='.')killers[ply]=moveId(l[i]);if(smart&&TT.size<400000)TT.set(k,{d:d,v:v,f:1,m:moveId(l[i])});return v}
    if(v>a){a=v;bm=moveId(l[i])}
  }
  if(!any)return check?-100000+ply:0;
  if(smart&&TT.size<400000)TT.set(k,{d:d,v:a,f:a>a0?0:-1,m:bm});
  return a;
}
/* 1 Amateur, 2 Medium, 3 High, 4 Master */
var LEVELS={1:{depth:1,ms:3000,noise:160,blunder:.15},2:{depth:2,ms:4000,noise:45,blunder:0},3:{depth:4,ms:2000,noise:0,blunder:0},4:{depth:40,ms:6000,noise:0,blunder:0,smart:true}};
function think(s,level,seenKeys){
  var cfg=LEVELS[level]||LEVELS[2],list=legal(s);
  for(var i=list.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),x=list[i];list[i]=list[j];list[j]=x} /* variety between equal moves */
  if(cfg.blunder&&Math.random()<cfg.blunder)return list[0];
  list=order(s,list);var best=list[0];TT.clear();killers=[];deadline=Date.now()+cfg.ms;
  try{
    for(var d=1;d<=cfg.depth;d++){
      var top=-1e9,shown=-1e9,pick=null;
      list.forEach(function(m){
        var n=apply(s,m),v=-search(n,d-1,-1e9,cfg.noise?1e9:-top,1,cfg.smart);
        if(seenKeys&&seenKeys[key(n)]>=2)v=0;
        var w=v>90000?v:v+Math.random()*cfg.noise; /* never fumble a found mate */
        if(w>shown){shown=w;pick=m}
        if(v>top)top=v;
      });
      best=pick;list.splice(list.indexOf(pick),1);list.unshift(pick);
      if(top>90000)break;
    }
  }catch(e){if(e!==TIMEUP)throw e}
  return best;
}
if(typeof window==='undefined')self.onmessage=function(e){
  var q=e.data;self.postMessage({id:q.id,move:think(q.state,q.level,q.seen)});
};
