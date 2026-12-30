# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 98000626 Whited House, Ashland -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/98000626-*.pdf).
# Queen Anne cottage 1.5st L 30x32ft, front-gable+jerkin wing, shiplap, north front, veranda octagonal tent belvedere, cutaway bay, eyebrow dormer; photos front/gable
# Match: LOBE/merged: old ebb37530 contains exact 321 N Main, 134m2 10.1x13.3m vs 89m2+veranda/bay, rear ell/shed merged; f96fea71 325, ef1efe4d 317 rejected by address sequence
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='98000626'; EAVE=4.6; TOTAL=8.6
NAME='Whited, Harry L., House'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'ebb37530-4bac-4d58-a32b-2ad9db0234a5','version':3,
  'outline':[[-122.7197722,42.2024366],[-122.7196168,42.202467],[-122.7196481,42.2025551],[-122.7198036,42.2025247],[-122.7197722,42.2024366]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.84,0.80,0.72),roof=(0.37,0.34,0.31),trim=(0.94,0.92,0.86))
volume(b,4.6,'gable',8.6); band(b,0,0.45,'stone',0.07)
panels(b,3,3,0.9,2.7,w=0.95,doors={1}); panels(b,3,2,3.6,5.2,w=0.9)
porch_cols(b,3,width_frac=0.8,h=2.9,depth=1.9,ncols=4)
gablet(b,3,t=0.5,w=3.4,h0=4.2,h=8.4); bay(b,0,t=0.45,w=2.6,depth=0.9,h0=0.3,h1=4.2)
# JUDGE r1: belvedere box overscaled; small octagonal tent only
cone(b,b.cx-3,b.cy+3,1.6,6.8,8.6,mat='roof',n=8)
finish(b,'jackson')
