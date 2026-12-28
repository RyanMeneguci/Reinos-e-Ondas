import os,pathlib
ROOT=pathlib.Path(__file__).resolve().parents[2]
GAME=(ROOT/'index.html').as_uri()
HERE=pathlib.Path(__file__).resolve().parent
OUT=HERE/'results';OUT.mkdir(exist_ok=True)
WORKERS=int(os.environ.get('WORKERS','2'))
