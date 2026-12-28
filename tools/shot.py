"""Print da tela do jogo para conferir visual.
Uso: python tools/shot.py "<js opcional>" saida.png [espera_ms]
  VW/VH/DPR mudam a tela (ex. celular deitado: VW=915 VH=412 DPR=2 MOBILE=1)
  Dentro do js use window.__rw (R.newGame(i), R.S, R.inv() ...) e as funções globais (ui(), shopView()...).
"""
import asyncio,sys,os
from playwright.async_api import async_playwright
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'sim'))
from _common import GAME
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();E=os.environ
        mob=E.get('MOBILE')=='1'
        ctx=await b.new_context(viewport={'width':int(E.get('VW','1280')),'height':int(E.get('VH','900'))},device_scale_factor=int(E.get('DPR','1')),has_touch=mob,is_mobile=mob)
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(GAME);await pg.wait_for_timeout(800)
        js=sys.argv[1] if len(sys.argv)>1 else ''
        if js: await pg.evaluate(js)
        await pg.wait_for_timeout(int(sys.argv[3]) if len(sys.argv)>3 else 1500)
        await pg.screenshot(path=sys.argv[2] if len(sys.argv)>2 else 's.png')
        print('ERROS:',errs[:5] or 'nenhum');await b.close()
asyncio.run(main())
