(args)=>{const[level,strat,seed,ov,cfg]=args;if(cfg)Object.assign(window,cfg);if(ov)ov.forEach((o,i)=>Object.assign(window.__rw.LV[i],o));
 // RNG com semente: mesma sequência de peças para todas as estratégias
 let a=seed>>>0;Math.random=()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
 window.setTimeout=()=>0;
 const R=window.__rw;if(window.ESPS)R.inv().spDeck=window.ESPS.map(k=>R.novaEsp(k));R.newGame(level);if(R.S.tr)R.S.tr=null;let S=R.S;const N=S.grid.length,T=R.T,EN=R.EN;
 function own(){const f=R.flow();let tot=0;const cover=new Array(N*N).fill(0);
  for(const r of S.regs){const at=T[r.t].atk;if(at){const dps=R.tdps(r)/r.size*(at.splash?2:1)*(r.pr||at.pierce?1.15:1),al=R.alc(r);for(let y=0;y<N;y++)for(let x=0;x<N;x++)for(const[u,v]of r.cells)if(Math.hypot(u-x,v-y)<=al)cover[y*N+x]+=dps}
   else if(r.t==='sombria')r.cells.forEach(([u,v])=>cover[v*N+u]+=T.sombria.dot*r.mult)}
  for(const p of R.open(f)){const path=R.trace(f,p);for(const q of path.slice(1)){const x=Math.floor(q.x),y=Math.floor(q.y),c=S.grid[y][x];let k=1;if(c&&c.t==='deserto')k=1/R.slowF(c.reg.mult);tot+=cover[y*N+x]*k}}
  const lake=S.regs.filter(r=>r.t==='lago').reduce((s,r)=>s+r.size,0);const tp=S.regs.filter(r=>r.t==='templo').length;return tot/Math.max(1,R.open(f).length)+lake*2+tp*(12+tot*.12)}
 function diff(st){const f=R.waveSpec(st),e=R.expected(f);let d=0;for(const k in e){const E=EN[k];d+=e[k]*E.hp*(1+.15*E.armor)*E.dmg*(E.fly?1.8:1)}return d*f.hpMult*(1+f.st.elite*1.2)}
 function options(t){const out=[];for(let y=0;y<N;y++)for(let x=0;x<N;x++)for(let r=0;r<4;r++)if(R.canPlace(t,x,y,r))out.push([x,y,r]);return out}
 function evalPlace(t,[x,y,r]){const c2=R.cellsFor(x,y,r);c2.forEach(([u,v],k)=>S.grid[v][u]=R.mkc(t.h[k]));R.joker(S.grid,c2);S.regs=R.regions(S.grid);const sc=own();c2.forEach(([u,v])=>S.grid[v][u]=null);S.regs=R.regions(S.grid);return sc}
 /* peça especial: movimento extra de 1 uso. Usa cedo só se ajudar bastante; no fim do nível, usa a que tiver */
 function especial(){const base=own(),falta=(S.lv.rounds-S.round)/S.lv.rounds;let best=null;
  S.hand.forEach((t,i)=>{if(t.used)return;let b=null;for(const p of options(t)){const raw=evalPlace(t,p);if(!b||raw>b.raw)b={i,p,raw}}if(b&&(!best||b.raw>best.raw))best=b});
  if(!best||best.raw<=base*(1+.35*falta))return false;R.selectHand(best.i);R.S.rot=best.p[2];return R.placeAt(best.p[0],best.p[1])}
 const rnd=a=>a[Math.random()*a.length|0];
 let guard=0,waves=0;
 while(guard++<400){S=R.S;
  if(S.phase==='draft'){if(S.hand.length&&especial())continue;
   const free=S.draft.map((t,i)=>[t,i]).filter(([t])=>!t.by);let choice=null;
   if(strat==='aleatorio'||strat==='negar'){
    let cand=free;if(strat==='negar'){let best=Infinity;const sc=free.map(([t,i])=>{const pe=R.predictEnemy(t);return diff(pe?R.statsWith(pe):R.eStats(S.eregs))});const m=Math.min(...sc);cand=free.filter((_,k)=>sc[k]===m)}
    const ord=[...cand,...free.filter(f=>!cand.includes(f))];
    for(const[t,i]of ord){const op=options(t);if(op.length){choice={i,p:rnd(op)};break}}
   }else{let best=-Infinity;
    for(const[t,i]of free){const op=options(t);if(!op.length)continue;let den=1;
     if(strat==='completo'){const pe=R.predictEnemy(t);den=diff(pe?R.statsWith(pe):R.eStats(S.eregs))}
     for(const p of op){const raw=evalPlace(t,p),v=raw/den;if(v>best){best=v;choice={i,p,raw}}}}
    if(S.rr>0&&S.hp>(window.RRC??3)+4&&!S.draft.some(t=>t.by)&&S.deck.length>=3){const base=own();if(!choice||choice.raw<=base*(1+(window.RRT||.05))){R.reroll();continue}}}
   if(choice){R.selectCard(choice.i);R.S.rot=choice.p[2];R.placeAt(choice.p[0],choice.p[1])}
   else{R.selectCard(free[0][1]);R.discard()}
  }else if(S.phase==='ready'){R.startWave();let n=0;while(R.S.phase==='wave'&&n++<40000)R.step(.05);
   if(R.S.phase==='between'){waves++;S=R.S;S.round++;if(S.round>S.lv.rounds)return{win:1,waves,hp:S.hp/S.maxhp};R.nextDraft()}
   else return{win:0,waves,hp:0}}
  else return{win:0,waves,hp:0,odd:S.phase}}
 return{win:0,waves,hp:0,odd:'guard'}}
