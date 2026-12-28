"""Robô joga a jornada inteira (16 níveis) com moedas e prêmios.
Uso: python tools/sim/jornada.py <n_jornadas> <modo>
  modo: none (sem prêmios) | coins (compra baús) | packs (compra pacotes no início do capítulo) | boss
"""
import asyncio,json,sys,time
from playwright.async_api import async_playwright
from _common import GAME,HERE,OUT,WORKERS
MODE=sys.argv[2] if len(sys.argv)>2 else 'none'
async def worker(b,jobs,res,js):
    pg=await b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.route('**/assets/**',lambda r:r.abort())  # sem imagens: mais rápido e evita erro de canvas em file://
    while jobs:
        sd=jobs.pop();await pg.goto(GAME);res.append(await pg.evaluate(js,[sd,MODE]))
    if errs:print('ERR',errs[:3])
async def main():
    n=int(sys.argv[1]);js=open(HERE/'sim_j.js').read();jobs=list(range(1,n+1));res=[];t=time.time()
    async with async_playwright() as p:
        b=await p.chromium.launch();await asyncio.gather(*[worker(b,jobs,res,js) for _ in range(WORKERS)]);await b.close()
    json.dump(res,open(OUT/f'jornada_{MODE}.json','w'))
    L=len(res[0])
    print(MODE,len(res),'jornadas',round(time.time()-t),'s')
    print(' '.join(f"{lv+1}:{100*sum(r[lv]['win'] for r in res)/len(res):.0f}%" for lv in range(L)),'| média',round(100*sum(r[lv]['win'] for r in res for lv in range(L))/len(res)/L,1))
asyncio.run(main())
