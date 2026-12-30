# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000280 Tayler-Phipps Building, Medford -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/90000280-*.pdf).
# 2st Chicago/Commercial 50x85ft, glazed brick, pilasters, large 2nd double-hung, Carrara-glass storefront, awnings; photo SE front
# Match: REASSIGNED/SWAP 39085149 423m2 contains 221/225 E Main, 15.6x28.5m vs 15.2x25.9m; old 9d757716 contains 209/213 rejected, 23fe33d6 215 rejected oversize. 39085149 was Wilkinson held polygon
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='90000280'; EAVE=8.4; TOTAL=8.8 # JUDGE r1: azimuth to SE Main front
NAME='Tayler--Phipps Building'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'39085149-e838-4fff-9ef9-c8add91a3b1e','version':2,
  'outline':[[-122.8718693,42.3268751],[-122.8717147,42.3269566],[-122.8718934,42.327149],[-122.8719434,42.3271241],[-122.8719577,42.3271418],[-122.8720216,42.3271092],[-122.8720077,42.3270934],[-122.8720517,42.3270722],[-122.8718693,42.3268751]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.72,0.62,0.52),roof=(0.32,0.30,0.28),trim=(0.86,0.82,0.74))
b.colors['glass']=(0.35,0.55,0.52)
volume(b,8.4,'flat'); band(b,3.9,4.25,'trim',0.16); band(b,7.9,8.55,'trim',0.24)
storefront(b,0,5,h=3.5,w=2.0); panels(b,0,6,4.9,7.5,w=1.25)
panels(b,1,6,4.9,7.5,w=1.1); panels(b,7,6,4.9,7.5,w=1.1)
porch_cols(b,0,width_frac=0.92,h=3.7,depth=1.1,ncols=6)  # awning
finish(b,'jackson')
