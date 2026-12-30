# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 79002122 Starkey-McCully Block, Salem -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/79002122-*.pdf).
# 2st brick 1867 originally 80x120ft, cast-iron arcade, trabeated 2nd openings, bracketed cornice/parapet, remaining northerly 70ft/10 bays; photos Court/Commercial historic
# Match: SLICES: old 4387dc35 contains 233 Commercial 8.4m slice + f1278f5b contains 223 14.1m slice, combined 22.5m frontage vs remaining ~21.3m, depth oversize rear; d4e809bb 247 claimed neighbour rejected. GERS=233, 223 GERS recorded
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='79002122'; EAVE=8.8; TOTAL=9.1 # JUDGE r1: azimuth to Commercial front
NAME='Starkey-McCully Block'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'4387dc35-bd20-4dcb-be9d-f319702358ac','version':1,
  'outline':[[-123.0398866,44.9419948],[-123.0403672,44.942116],[-123.0404182,44.9421276],[-123.0404514,44.9420569],[-123.0399209,44.9419265],[-123.0398866,44.9419948]]},
 {'gersId':'f1278f5b-7e65-4f41-8b12-d50116ef8e07','version':1,
  'outline':[[-123.0399209,44.9419265],[-123.0404514,44.9420569],[-123.0405238,44.9420758],[-123.0405828,44.9419572],[-123.039981,44.9418067],[-123.0399209,44.9419265]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.60,0.38,0.30),roof=(0.32,0.30,0.28),trim=(0.84,0.78,0.68))
for i in (0,1):
 b.set_poly(i); volume(b,8.8,'flat'); band(b,4.1,4.45,'trim',0.16); band(b,8.2,8.95,'trim',0.26)
 fe=4; storefront(b,fe,2 if i==0 else 4,h=3.7,w=1.8); panels(b,fe,2 if i==0 else 4,5.2,7.8,w=1.1)
 panels(b,0,7,5.2,7.8,w=1.05)
finish(b,'marion')
