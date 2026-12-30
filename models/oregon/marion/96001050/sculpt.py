# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 96001050 Victor Point School, Silverton -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/96001050-*.pdf).
# 1889 1st one-room balloon-frame front-gabled 24x32ft facing west, centred gabled vestibule, rock-pier foundation, shiplap, boxed eaves pent hood, tall 4/4 sash, north bank of 7; photos SW/across road
# Match: REASSIGNED 8c75920a 89m2 8.4x10.6m contains 1156 Victor Point across road vs 7.3x9.8m; old f9295f77 named Victor Point Elementary 2179m2 modern school rejected, a862fdfa fragment rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='96001050'; EAVE=4.2; TOTAL=7.4
NAME='Victor Point School'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'8c75920a-5e2d-41f9-a926-eb7962cbad29','version':2,
  'outline':[[-122.755265,44.916308],[-122.755131,44.916308],[-122.755131,44.916384],[-122.755265,44.916384],[-122.755265,44.916308]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.88,0.85,0.79),roof=(0.36,0.34,0.31),trim=(0.95,0.93,0.88))
volume(b,4.2,'gable',7.4); band(b,0,0.5,'stone',0.09)
panels(b,3,1,0.2,2.9,w=1.1,doors={0}); panels(b,2,5,1.2,3.6,w=0.95); panels(b,0,2,1.2,3.6,w=0.95)
gablet(b,3,t=0.5,w=2.6,h0=3.0,h=6.2); porch_cols(b,3,width_frac=0.35,h=2.9,depth=1.4,ncols=2)
finish(b,'marion')
