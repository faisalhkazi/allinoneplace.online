/* Online play for /gaming/chess/ on Firebase (anonymous sign-in + Realtime Database).
   Loaded only when a visitor chooses "Play online". The config below is public by design; database.rules.json protects the data. */
(function(){
'use strict';
var CONFIG={apiKey:'AIzaSyBX5Rdu9DKfnMQ2CcGV__4ZrF5rkR-vtXM',authDomain:'chess-f66fb.firebaseapp.com',databaseURL:'https://chess-f66fb-default-rtdb.asia-southeast1.firebasedatabase.app',projectId:'chess-f66fb',storageBucket:'chess-f66fb.firebasestorage.app',messagingSenderId:'914394470926',appId:'1:914394470926:web:81e5b396ed3a88b6abfa5f'};
var SDK='https://www.gstatic.com/firebasejs/13.5.1/firebase-';
var STORE='aop-chess-game';

window.ChessOnline=function(api){
  var box=api.box,F,db,uid,offset=0,ready=null,on=false;
  var gid=null,g=null,unG=null,unL=null,tc=5,searching=false,goneSince=0,timer=0,err='',busy=false;

  box.innerHTML='<div class="tt-seg" role="group" aria-label="Time control">'+[1,3,5,10].map(function(m){return '<button type="button" data-tc="'+m+'">'+m+' min</button>'}).join('')+'</div>'+
    '<div class="tt-btns"><button type="button" class="tt-btn pri" data-a="play">Play</button><button type="button" class="tt-btn" data-a="friend">Play a friend</button><button type="button" class="tt-btn" data-a="cancel">Cancel</button>'+
    '<button type="button" class="tt-btn" data-a="draw">Offer draw</button><button type="button" class="tt-btn" data-a="resign">Resign</button><button type="button" class="tt-btn" data-a="claim">Claim win</button><button type="button" class="tt-btn pri" data-a="rematch">Rematch</button></div>'+
    '<div class="ch-invite"><input type="text" readonly aria-label="Invite link"><button type="button" class="tt-btn" data-a="copy">Copy link</button></div>';
  var B={};box.querySelectorAll('[data-a]').forEach(function(b){B[b.getAttribute('data-a')]=b;b.addEventListener('click',function(){act(b.getAttribute('data-a'))})});
  var inv=box.querySelector('.ch-invite'),field=inv.querySelector('input');
  box.querySelectorAll('[data-tc]').forEach(function(b){b.addEventListener('click',function(){tc=+b.getAttribute('data-tc');paint()})});

  function R(path){return F.ref(db,path)}
  function connect(){
    if(ready)return ready;
    ready=Promise.all([import(SDK+'app.js'),import(SDK+'auth.js'),import(SDK+'database.js')]).then(function(m){
      F=m[2];var app=m[0].initializeApp(CONFIG);db=F.getDatabase(app);
      return m[1].signInAnonymously(m[1].getAuth(app)).then(function(c){
        uid=c.user.uid;
        F.onValue(R('.info/serverTimeOffset'),function(s){offset=s.val()||0});
        F.onValue(R('.info/connected'),function(s){if(s.val()&&g&&color())presence()});
      });
    }).catch(function(e){ready=null;err='Could not connect to online play. Check your connection and try again.';paint();throw e});
    return ready;
  }

  /* ---- game helpers ---- */
  function color(){if(!g)return null;if(g.host===uid)return g.hostColor;if(g.guest===uid)return g.hostColor==='w'?'b':'w';return null}
  function other(c){return c==='w'?'b':'w'}
  function list(){var m=(g&&g.moves)||{},out=[];for(var i=0;m['m'+i];i++)out.push(m['m'+i]);return out}
  function active(){return !!(g&&g.guest&&!g.end&&color())}
  function guestName(id){return id?'Guest-'+id.slice(-4).toUpperCase():'Waiting\u2026'}
  function clock(col){
    var total=(g?g.tc:tc)*60000,l=list(),used=0,i;
    for(i=1;i<l.length;i++)if((i%2?'b':'w')===col)used+=l[i].at-l[i-1].at;
    if(l.length&&(l.length%2?'b':'w')===col){
      var stop=g.end?g.end.at:Date.now()+offset;used+=Math.max(0,stop-l[l.length-1].at);
    }
    return Math.max(0,total-used);
  }
  function fmtClock(ms){var s=Math.ceil(ms/1000);return Math.floor(s/60)+':'+('0'+s%60).slice(-2)}
  function endText(){
    var e=g.end,who=e.r==='w'?'White':'Black';
    if(e.why==='aborted')return 'Game aborted.';
    if(e.why==='agreement')return 'Draw agreed.';
    if(e.why==='board')return api.boardResult()||'Game over.';
    if(e.r==='d')return 'Draw: time ran out, but there was nothing left to checkmate with.';
    return who+' wins '+({time:'on time.',resign:'by resignation.',abandon:'because the opponent left.'}[e.why]||'.');
  }
  function finish(r,why){if(!active())return;F.set(R('games/'+gid+'/end'),{r:r,why:why,at:F.serverTimestamp()}).catch(function(){})}
  function presence(){var p=R('games/'+gid+'/on/'+uid);F.onDisconnect(p).set(false);F.set(p,true).catch(function(){})}

  /* ---- matching ---- */
  function create(isPublic,hostColor){
    var id=F.push(R('games')).key,time=tc;
    return F.set(R('games/'+id),{host:uid,hostColor:hostColor||(Math.random()<.5?'w':'b'),tc:time,created:F.serverTimestamp()}).then(function(){
      if(!isPublic)return id;
      var e=R('lobby/'+time+'/'+id);F.onDisconnect(e).remove();
      return F.set(e,{host:uid,ts:F.serverTimestamp()}).then(function(){return id});
    });
  }
  function join(id){return F.set(R('games/'+id+'/guest'),uid).then(function(){return true},function(){return false})}
  function waiting(snapshot){
    var v=snapshot.val()||{},now=Date.now()+offset;
    return Object.keys(v).sort().filter(function(k){return v[k].host!==uid&&now-v[k].ts<600000});
  }
  function joinFirst(keys,time){
    if(!keys.length)return Promise.resolve(null);
    return join(keys[0]).then(function(ok){
      if(!ok)return joinFirst(keys.slice(1),time);
      F.remove(R('lobby/'+time+'/'+keys[0])).catch(function(){});return keys[0];
    });
  }
  function search(){
    var time=tc;searching=true;paint();
    return F.get(R('lobby/'+time)).then(function(s){return joinFirst(waiting(s),time)}).then(function(found){
      if(!searching)return;
      if(found){open(found);return}
      return create(true).then(function(mine){
        if(!searching){drop(mine,time);return}
        open(mine);
        var moving=false;
        /* two people who pressed Play together: the newer one moves over to the older game */
        unL=F.onValue(R('lobby/'+time),function(s){
          var older=waiting(s).filter(function(k){return k<mine});
          if(!older.length||moving||gid!==mine||(g&&g.guest))return;
          moving=true;close();
          drop(mine,time).then(function(dropped){if(dropped)search();else open(mine)});
        });
      });
    });
  }
  function drop(id,time){ /* remove my unjoined game; false if someone joined first */
    F.remove(R('lobby/'+time+'/'+id)).catch(function(){});
    return F.remove(R('games/'+id)).then(function(){return true},function(){return false});
  }

  /* ---- following one game ---- */
  function close(){if(unG){unG();unG=null}if(unL){unL();unL=null}gid=null;g=null;goneSince=0}
  function open(id){
    if(unG)unG();
    gid=id;g=null;var shown=null,wasWaiting=false;
    try{sessionStorage.setItem(STORE,id)}catch(e){}
    unG=F.onValue(R('games/'+id),function(s){
      if(gid!==id)return;
      g=s.val();
      if(!g){err='That game no longer exists.';searching=false;close();paint();return}
      if(!color()){
        if(!g.guest&&!g.end){join(id).then(function(ok){if(!ok){err='That game is already taken.';close();paint()}});return}
        err='That game is already taken.';close();paint();return;
      }
      if(g.guest){searching=false;if(unL){unL();unL=null}if(g.host===uid)F.remove(R('lobby/'+g.tc+'/'+id)).catch(function(){})}
      if(shown!==color()){shown=color();api.reset(color()==='b');presence()}
      if(g.guest&&wasWaiting)api.sound('win');
      wasWaiting=!g.guest;
      var l=list();api.sync(l.map(function(x){return x.m}));
      var br=api.boardResult();
      if(br&&active())finish(/^Checkmate/.test(br)?(/White wins/.test(br)?'w':'b'):'d','board');
      if(g.end)api.ended(endText());
      paint();
    },function(){err='Could not open that game.';close();paint()});
  }
  function tick(){
    if(!on)return;
    document.querySelectorAll('.ch-clock').forEach(function(el){
      var ms=g?clock(el.getAttribute('data-col')):tc*60000;el.textContent=fmtClock(ms);el.classList.toggle('low',ms<20000&&!!(g&&g.guest));
    });
    if(!active())return;
    var l=list(),turn=l.length%2?'b':'w';
    if(l.length&&clock(turn)<=0){var win=other(turn);finish(api.loneKing(win)?'d':win,'time')}
    var them=color()===g.hostColor?g.guest:g.host,here=!(g.on&&g.on[them]===false);
    if(here){if(goneSince){goneSince=0;paint()}}else{if(!goneSince)goneSince=Date.now();paint()}
  }

  function act(a){
    err='';
    if(a==='copy'){field.select();if(navigator.clipboard)navigator.clipboard.writeText(field.value);else document.execCommand('copy');B.copy.textContent='Copied';return}
    if(busy)return;
    if(a==='cancel'){searching=false;var id=gid,time=g?g.tc:tc;close();if(id)drop(id,time);api.reset(false);paint();return}
    if(a==='resign'){if(list().length<2)finish('d','aborted');else if(window.confirm('Resign this game?'))finish(other(color()),'resign');return}
    if(a==='claim'){finish(color(),'abandon');return}
    if(a==='draw'){
      if(g.draw&&g.draw!==uid)finish('d','agreement');else F.set(R('games/'+gid+'/draw'),uid).catch(function(){});return;
    }
    busy=true;
    connect().then(function(){
      if(a==='play'){close();api.reset(false);return search()}
      if(a==='friend'){close();api.reset(false);return create(false).then(open)}
      if(a==='rematch'){
        var old=gid;
        if(g.next){var n=g.next;return join(n).then(function(){open(n)})}
        tc=g.tc;
        return create(false,other(color())).then(function(id){
          return F.set(R('games/'+old+'/next'),id).then(function(){open(id)},function(){return F.remove(R('games/'+id))});
        });
      }
    }).catch(function(){if(!err)err='Something went wrong. Please try again.';searching=false}).then(function(){busy=false;paint()});
  }

  function paint(){
    if(!on)return;
    var playing=active(),wait=!!(g&&!g.guest&&!g.end)||searching,done=!!(g&&g.end);
    box.querySelectorAll('[data-tc]').forEach(function(b){var s=+b.getAttribute('data-tc')===(g&&!done?g.tc:tc);b.className=s?'on':'';b.setAttribute('aria-pressed',String(s));b.disabled=playing||wait});
    B.play.hidden=B.friend.hidden=playing||wait;
    B.cancel.hidden=!wait;
    B.draw.hidden=B.resign.hidden=!playing;
    if(playing){
      B.resign.textContent=list().length<2?'Abort':'Resign';
      B.draw.textContent=g.draw&&g.draw!==uid?'Accept draw':(g.draw===uid?'Draw offered':'Offer draw');B.draw.disabled=g.draw===uid;
    }
    B.claim.hidden=!(playing&&goneSince&&Date.now()-goneSince>30000);
    B.rematch.hidden=!(done&&g.guest&&color());
    if(done)B.rematch.textContent=g.next?'Accept rematch':'Rematch';
    inv.hidden=!(wait&&gid&&g&&!searching);
    if(!inv.hidden){field.value=location.origin+location.pathname+'?game='+gid;B.copy.textContent='Copy link'}
    api.redraw();
  }

  var self={
    enter:function(joinId){
      on=true;err='';box.hidden=false;clearInterval(timer);timer=setInterval(tick,250);
      var saved=joinId;try{saved=saved||sessionStorage.getItem(STORE)}catch(e){}
      paint();
      if(saved)connect().then(function(){open(saved)}).catch(function(){});
    },
    leave:function(){
      if(active()){if(!window.confirm('Leaving will resign your online game. Leave?'))return false;finish(list().length<2?'d':other(color()),list().length<2?'aborted':'resign')}
      else if(g&&!g.guest)drop(gid,g.tc);
      on=false;searching=false;box.hidden=true;clearInterval(timer);close();
      try{sessionStorage.removeItem(STORE)}catch(e){}
      return true;
    },
    myTurn:function(){return active()&&color()===(list().length%2?'b':'w')},
    send:function(m){F.set(R('games/'+gid+'/moves/m'+list().length),{m:m,by:uid,at:F.serverTimestamp()}).catch(function(){err='That move was not accepted.';paint()})},
    name:function(col){if(!g||!color())return col==='w'?'White':'Black';var mine=col===color();if(mine)return 'You';return guestName(color()===g.hostColor?g.guest:g.host)},
    clock:function(col){return fmtClock(g?clock(col):tc*60000)},
    status:function(){
      if(err)return err;
      if(g&&g.end)return endText();
      if(searching)return 'Looking for an opponent\u2026';
      if(g&&!g.guest)return 'Send your friend the link below.';
      if(!g)return 'Pick a time and press Play.';
      var s=self.myTurn()?'Your move':'Opponent\u2019s move';
      if(goneSince)s+=' (opponent disconnected)';
      else if(g.draw&&g.draw!==uid)s+=' (draw offered)';
      return s;
    }
  };
  return self;
};
})();
