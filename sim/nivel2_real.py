# Roda a lógica real do nível 2 acelerada, com um jogador automático razoável.
import json,sys
from playwright.sync_api import sync_playwright
CPS=float(sys.argv[1]) if len(sys.argv)>1 else 2.5
EST=int(sys.argv[2]) if len(sys.argv)>2 else 8
MAXMIN=float(sys.argv[3]) if len(sys.argv)>3 else 90
JS=r"""
((CPS,EST,MAXMIN)=>{
 st.n.estudo=EST;st.estBase=EST;
 const dummy=document.createElement('div');const log=[];const T0=st.real;
 const mark=(k)=>log.push([Math.round((st.real-T0)/6)/10,k,Math.round(valuation()),st.staff.length,Math.round(st.morale)]);
 const SPEND={};const tryBuy=(it)=>{const c=cost(it);const bal=it.cur==='L'?st.L:st.M;if(bal<c||G.blocked(it)||!unlocked(it)||(it.once&&has(it.id))||(it.max&&st.n[it.id]>=it.max))return false;buy(it,dummy,dummy);if(it.cur==='M'&&(st.real-T0)>600&&(st.real-T0)<1600)SPEND[it.id]=(SPEND[it.id]||0)+c;return true};
 let acc=0,bugT=0;
 const lineVal=()=>{let best=0;for(const k of Object.keys(PROD2)){const it=byId[k];if(!unlocked(it))continue;best=Math.max(best,prodVal2(k)/cost(it))}return best};
 while((st.real-T0)<MAXMIN*60){
  for(let s=0;s<10;s++){const dt=.1;t+=dt;st.real+=dt;const pd=Math.floor(st.h/24);st.h+=dt;const l=G.rate()*dt;st.L+=l;st.totL+=l;const m=G.perDay()/24*dt;st.M+=m;st.dayRev+=m;if(Math.floor(st.h/24)>pd)endOfDay(pd+1);G.update(dt)}
  // jogador
  if(fd.st==='sit'){const n=tapVal2()*CPS;st.L+=n;st.totL+=n;fd.idle=0}else wBack(fd,true);
  bugT++;if(bugT>=8){bugT=0;bugs.slice().forEach(b=>squash(b,true))}
  if(st.incident&&Math.random()<.25)fixIncident(true);
  for(const it of ITEMS2)if(it.round&&!has(it.id)&&unlocked(it)&&valuation()>=it.round.v){if(it.id===FINAL){mark('FIM '+it.id);return JSON.stringify({log,end:true,spend:SPEND})}pitch(it);mark(it.id)}
  if(Math.floor(st.real-T0)%%120===0)mark('t M='+Math.round(st.M)+' pd='+Math.round(G.perDay(true))+' lps='+Math.round(G.rate()));
  // produtos: melhor $/linha
  for(let k=0;k<30;k++){let best=null,bv=0;const r=Math.max(1,G.rate());for(const id of Object.keys(PROD2)){const it=byId[id];if(!unlocked(it))continue;const c=cost(it);if(c>st.L+r*60)continue;const v=prodVal2(id)/c;if(v>bv){bv=v;best=it}}if(!best||!tryBuy(best))break}
  const pd=G.perDay(true)||1;
  // contratar
  const lv=lineVal(),dm=devMul2()*mf();
  for(const id of ['sr','pl','jr']){const it=byId[id];if(!unlocked(it)||freeSlot()===undefined)continue;const c=cost(it),gain=ROLE[id].lps*dm*86400/24*0+ROLE[id].lps*dm*24*lv-ROLE[id].sal;if(st.M>=c*1.15&&ROLE[id].lps*dm*24*lv*20>ROLE[id].sal){tryBuy(it);break}}
  if(st.staff.length>=3&&st.morale<70&&unlocked(byId.rh)&&freeSlot()!==undefined&&st.M>cost(byId.rh)*3)tryBuy(byId.rh);
  if(st.seen.incident&&st.n.sre<1&&freeSlot()!==undefined&&st.M>cost(byId.sre)*2)tryBuy(byId.sre);
  if(st.n.design<2&&unlocked(byId.design)&&freeSlot()!==undefined&&st.M>cost(byId.design)*4&&pd>2000)tryBuy(byId.design);
  for(const id of ['claudao','claudinho']){const it=byId[id];if(!unlocked(it))continue;const c=cost(it),r=id==='claudao'?50:4,rent=id==='claudao'?250:8,gain=r*aiMul2()*24*lv-rent;if(gain>0&&st.M>=c*1.15&&c/gain<60)tryBuy(it)}
  if(st.seen.bug&&st.n.qa<2&&st.M>cost(byId.qa)*3)tryBuy(byId.qa);
  // dinheiro: melhorias únicas quando sobra 1.5x
  const PRI={sala:1,mezanino:1,remoto:1,convivencia:1};const once=ITEMS2.filter(it=>it.once&&!it.round&&!has(it.id)&&unlocked(it)&&it.cur==='M').sort((a,b)=>(PRI[b.id]&&freeSlot()===undefined?1:0)-(PRI[a.id]&&freeSlot()===undefined?1:0)||cost(a)-cost(b));
  for(const it of once){if(st.M>=cost(it)*1.3){if(tryBuy(it))mark(it.id)}}
  if(st.M>cost(byId.estudo)*4)tryBuy(byId.estudo);
  for(const id of ['marketing','hackathon2','pizza']){const it=byId[id];if(unlocked(it)&&!bState(it)&&st.M>cost(it)*3)tryBuy(it)}
 }
 return JSON.stringify({log,end:false,val:valuation()});
})(%s,%s,%s)
"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.clear()}")
    pg.goto('file:///home/claude/dev-quarto/index.html#dqtest');pg.wait_for_timeout(700)
    pg.evaluate("__dq.ev('enterLevel2(\"Sim\")')");pg.wait_for_timeout(300)
    final=sys.argv[4] if len(sys.argv)>4 else 'ipo'
    r=json.loads(pg.evaluate("__dq.ev(%s)"%json.dumps(("const FINAL='%s';"%final)+JS%(CPS,EST,MAXMIN))))
    for row in r['log']:print(row)
    print('end',r.get('end'),errs[:3]);print(sorted(((round(v),k) for k,v in r.get('spend',{}).items()),reverse=True));b.close()
