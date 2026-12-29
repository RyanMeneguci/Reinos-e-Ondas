"""Robô joga a jornada inteira (16 níveis) com moedas e prêmios.
Uso: python tools/sim/jornada.py <n_jornadas> <modo> [cfg_json]   (SEED0=101 troca as sementes; cfg ex. '{"FE":1.5}')
  modo: none (sem prêmios) | boss (só baús do chefe) | presente (presente do capítulo, sem comprar) | mercado (presente do capítulo e compras de peças especiais)
"""
import asyncio,json,sys,time,os
from playwright.async_api import async_playwright
from _common import GAME,HERE,OUT,WORKERS
MODE=sys.argv[2] if len(sys.argv)>2 else 'none'
CFG=json.loads(sys.argv[3]) if len(sys.argv)>3 else None
S0=int(os.environ.get('SEED0','1'))
async def worker(b,jobs,res,js):
    pg=await b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.route('**/assets/**',lambda r:r.abort())  # sem imagens: mais rápido e evita erro de canvas em file://
    while jobs:
        sd=jobs.pop();await pg.goto(GAME);res.append(await pg.evaluate(js,[sd,MODE,CFG]))
    if errs:print('ERR',errs[:3])
async def main():
    n=int(sys.argv[1]);js=open(HERE/'sim_j.js').read();jobs=list(range(S0,S0+n));res=[];t=time.time()
    async with async_playwright() as p:
        b=await p.chromium.launch();await asyncio.gather(*[worker(b,jobs,res,js) for _ in range(WORKERS)]);await b.close()
    json.dump(res,open(OUT/f'jornada_{MODE}.json','w'))
    L=len(res[0])
    print(MODE,len(res),'jornadas',round(time.time()-t),'s')
    print('especiais e moedas por nível:',' '.join(f"{lv+1}:{sum(r[lv].get('esp',0) for r in res)/len(res):.1f}/{sum(r[lv]['coin'] for r in res)/len(res):.0f}" for lv in range(L)))
    print(' '.join(f"{lv+1}:{100*sum(r[lv]['win'] for r in res)/len(res):.0f}%" for lv in range(L)),'| média',round(100*sum(r[lv]['win'] for r in res for lv in range(L))/len(res)/L,1))
asyncio.run(main())
