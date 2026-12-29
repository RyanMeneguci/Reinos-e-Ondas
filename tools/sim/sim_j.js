(args)=>{const[seed,mode,cfg]=args;if(cfg)Object.assign(window,cfg); // mode: 'none' (sem nada) | 'boss' (baús do chefe) | 'presente' (baús + presente do capítulo, sem comprar) | 'mercado' (baús do chefe + presente do capítulo + compras)
 let a=seed>>>0;Math.random=()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
 window.setTimeout=()=>0;try{localStorage.clear()}catch(e){}
 const R=window.__rw;const V=R.inv();Object.assign(V,{extra:0,steal:0,heal:0,chest:0,coin:0,bought:0,spDeck:[],spn:200});const out=[];
 for(let level=0;level<R.LV.length;level++){
 R.J().lv=level;
 // mercado: escolhe pela lista de preferência, sem trocar ofertas
 if(mode==='mercado'||mode==='presente'){const v=R.inv(),PR=window.PREF||['arco','estandarte','mago','lanca','coringa','cristal','cavalo','catapulta','templo','ouro'],nt=t=>PR.indexOf(R.spk(t));v.spDeck=v.spDeck||[];
  if([0,2,6,10,13].includes(level)&&v.spDeck.length<4)R.addSpecial(R.ofertas(3,false).sort((a,b)=>nt(a)-nt(b))[0]);
  if(mode==='mercado')for(const t of R.ofertas(3,true).filter(t=>!t.cu).sort((a,b)=>nt(a)-nt(b)))if(v.spDeck.length<4&&v.coin>=R.preco(t)){v.coin-=R.preco(t);R.addSpecial(t)}
  {const k=['extra','steal','heal'][Math.random()*3|0];if(mode==='mercado'&&level&&k!=='steal'&&v.coin>=R.PRX()&&(v[k]||0)<3){v.coin-=R.PRX();v[k]=(v[k]||0)+1}}}
 const snap=JSON.parse(JSON.stringify(R.inv()));
 R.newGame(level);let S=R.S;const N=S.grid.length,T=R.T,EN=R.EN;document.getElementById('ov').hidden=true;
 function own(){const f=R.flow();let tot=0;const cover=new Array(N*N).fill(0);
  for(const r of S.regs){const at=T[r.t].atk;if(at){const dps=R.tdps(r)/r.size*(at.splash?2:1)*(r.pr||at.pierce?1.15:1),al=R.alc(r);for(let y=0;y<N;y++)for(let x=0;x<N;x++)for(const[u,v]of r.cells)if(Math.hypot(u-x,v-y)<=al)cover[y*N+x]+=dps}
   else if(r.t==='sombria')r.cells.forEach(([u,v])=>cover[v*N+u]+=T.sombria.dot*r.mult)}
  for(const p of R.open(f)){const path=R.trace(f,p);for(const q of path.slice(1)){const x=Math.floor(q.x),y=Math.floor(q.y),c=S.grid[y][x];let k=1;if(c&&c.t==='deserto')k=1/R.slowF(c.reg.mult);tot+=cover[y*N+x]*k}}
  const lake=S.regs.filter(r=>r.t==='lago').reduce((s,r)=>s+r.size,0);const tp=S.regs.filter(r=>r.t==='templo').length;return tot/Math.max(1,R.open(f).length)+lake*2+tp*(12+tot*.12)}
 function diff(st){const f=R.waveSpec(st),e=R.expected(f);let d=0;for(const k in e){const E=EN[k];d+=e[k]*E.hp*(1+.15*E.armor)*E.dmg*(E.fly?1.8:1)}return d*f.hpMult*(1+f.st.elite*1.2)}
 function options(t){const o=[];for(let y=0;y<N;y++)for(let x=0;x<N;x++)for(let r=0;r<4;r++)if(R.canPlace(t,x,y,r))o.push([x,y,r]);return o}
 function evalPlace(t,[x,y,r]){const c2=R.cellsFor(x,y,r);c2.forEach(([u,v],k)=>S.grid[v][u]=R.mkc(t.h[k]));R.joker(S.grid,c2);S.regs=R.regions(S.grid);const sc=own();c2.forEach(([u,v])=>S.grid[v][u]=null);S.regs=R.regions(S.grid);return sc}
 function prizes(){if(mode==='none')return;const v=R.inv();

  while(v.chest>0){v.chest--;if(S.hp<S.maxhp*.6||S.round===S.lv.rounds)v.heal++;else v.extra++}
  if(v.heal>0&&(S.hp<S.maxhp*.6||(S.round===S.lv.rounds&&S.hp<S.maxhp)))window.useBonus('heal');
  if(v.extra>0&&S.phase==='draft'&&!S.extraPick&&S.draft.filter(t=>!t.by).length>=3&&S.setup<=0)window.useBonus('extra')}
 let guard=0,waves=0,res=null;
 while(guard++<500){S=R.S;
  if(S.phase==='draft'){if(!S.draft.some(t=>t.by))prizes();
   const free=S.draft.map((t,i)=>[t,i]).filter(([t])=>!t.by);const mao=S.hand.map((t,i)=>[t,i,1]).filter(([t])=>!t.used);let choice=null,best=-Infinity;
   for(const[t,i,h]of[...free,...mao]){const op=options(t);if(!op.length)continue;const pe=R.predictEnemy(t);const den=diff(pe?R.statsWith(pe):R.eStats(S.eregs))*1;
    for(const p of op){const raw=evalPlace(t,p),v=raw/den;if(v>best){best=v;choice={i,p,raw,h}}}}
   if(S.rr>0&&S.hp>(window.RRC??3)+4&&!S.draft.some(t=>t.by)&&!S.extraPick&&S.deck.length>=3){const base=own();if(!choice||choice.raw<=base*1.05){R.reroll();continue}}
   if(choice){if(choice.h)R.selectHand(choice.i);else R.selectCard(choice.i);R.S.rot=choice.p[2];R.placeAt(choice.p[0],choice.p[1])}
   else{R.selectCard(free[0][1]);R.discard()}
  }else if(S.phase==='ready'){R.startWave();let n=0;while(R.S.phase==='wave'&&n++<40000)R.step(.05);
   if(R.S.phase==='between'){waves++;S=R.S;S.round++;if(S.round>S.lv.rounds){res={win:1,waves};break}R.nextDraft()}
   else{res={win:0,waves};break}}
  else{res={win:0,waves,odd:S.phase};break}}
 if(!res)res={win:0,waves,odd:'guard'};
 if(res.win){if(R.S.bossKilled&&mode!=='none')R.inv().chest=Math.min(5,R.inv().chest+1)}else Object.assign(R.inv(),snap);
 res.coin=R.inv().coin;res.esp=(R.inv().spDeck||[]).length;out.push(res)}
 return out}
