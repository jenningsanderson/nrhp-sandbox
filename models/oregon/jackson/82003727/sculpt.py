# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 82003727 Wilkinson-Swem Building, Medford -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/82003727-*.pdf).
# 2st Eastlake brick 20x140ft, narrow Main facade, bay window above storefront; historic facade detail photo
# Match: REASSIGNED/SWAP bed7d04e contains 217/219 E Main, 6.0m frontage=20ft exact, depth 28.1m truncated vs 42.7m; old 39085149 contains 221/225 reassigned Tayler-Phipps, 8496d4ff 231 rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='82003727'; EAVE=8.6; TOTAL=9.0 # JUDGE r1: azimuth to SE Main front/bay
NAME='Wilkinson-Swem Building'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'bed7d04e-f995-4f21-bbad-b3f181c085cd','version':1,
  'outline':[[-122.8718596,42.3268641],[-122.8718693,42.3268751],[-122.8720517,42.3270722],[-122.8721123,42.3270421],[-122.8719269,42.3268461],[-122.8719156,42.3268356],[-122.8718596,42.3268641]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.58,0.34,0.26),roof=(0.30,0.27,0.25),trim=(0.84,0.78,0.68))
volume(b,8.6,'flat'); band(b,4.0,4.35,'trim',0.16); band(b,8.0,8.75,'trim',0.26)
storefront(b,5,2,h=3.6,w=1.7); bay(b,5,t=0.5,w=3.4,depth=1.0,h0=4.4,h1=7.8)
panels(b,1,6,4.9,7.4,w=1.0); panels(b,3,6,4.9,7.4,w=1.0)
finish(b,'jackson')
