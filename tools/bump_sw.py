"""Atualiza a versão do cache e a lista de arquivos do sw.js.
Rode SEMPRE antes de commitar uma atualização, senão os celulares continuam com a versão antiga."""
import time,os,glob,re,pathlib
R=pathlib.Path(__file__).resolve().parents[1]
files=['./','index.html','manifest.json','icon-192.png','icon-512.png']+sorted('assets/'+os.path.basename(f) for f in glob.glob(str(R/'assets/*')))
V='reinos-'+time.strftime('%Y%m%d%H%M')
sw=(R/'sw.js').read_text()
sw=re.sub(r"const V='[^']*';","const V='%s';"%V,sw)
sw=re.sub(r"const FILES=\[.*?\];","const FILES=%r;"%files,sw,flags=re.S)
(R/'sw.js').write_text(sw);print(V,len(files),'arquivos')
