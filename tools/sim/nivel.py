"""Robô joga níveis avulsos.
Uso: python tools/sim/nivel.py <seeds> [estrategias] [overrides_json|null] [cfg_json|null] [niveis]
  estrategias: completo (padrão) | aleatorio,negar,defender,completo
  overrides:   lista por nível, ex. '[{},{"str":1.2}]' (aplica em LV[i])
  niveis:      índices 0..15 separados por vírgula
  SEED0=9001 troca o conjunto de seeds (padrão 7001). Use os dois conjuntos para confirmar.
"""
import asyncio,json,sys,time,os
from statistics import mean
from playwright.async_api import async_playwright
from _common import GAME,HERE,OUT,WORKERS
LEVELS=[int(x) for x in sys.argv[5].split(",")] if len(sys.argv)>5 else list(range(16))
STR=sys.argv[2].split(',') if len(sys.argv)>2 else ['completo']
OV=json.loads(sys.argv[3]) if len(sys.argv)>3 else None
CFG=json.loads(sys.argv[4]) if len(sys.argv)>4 else None
S0=int(os.environ.get('SEED0','7001'))
async def worker(b,jobs,res,js):
    pg=await b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.route('**/assets/**',lambda r:r.abort())  # sem imagens: mais rápido e evita erro de canvas em file://
    while jobs:
        lv,st,sd=jobs.pop();await pg.goto(GAME)
        r=await pg.evaluate(js,[lv,st,sd,OV,CFG]);res.append((lv,st,sd,r))
    if errs:print('ERR',errs[:3])
async def main():
    seeds=int(sys.argv[1]);js=open(HERE/'sim.js').read()
    jobs=[(lv,st,sd) for lv in LEVELS for st in STR for sd in range(S0,S0+seeds)];res=[];t=time.time()
    async with async_playwright() as p:
        b=await p.chromium.launch();await asyncio.gather(*[worker(b,jobs,res,js) for _ in range(WORKERS)]);await b.close()
    json.dump(res,open(OUT/'nivel.json','w'))
    print(len(res),'jogos em',round(time.time()-t),'s')
    for st in STR:
        print(st,' '.join(f"{lv+1}:{100*mean(o['win'] for l,s,d,o in res if l==lv and s==st):.0f}%" for lv in LEVELS))
asyncio.run(main())
