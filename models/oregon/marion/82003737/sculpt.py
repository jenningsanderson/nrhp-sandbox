# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 82003737 Farrar Building, Salem -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/82003737-*.pdf).
# 1st brick ~82x80ft square, 4 shop bays plate glass tile bulkheads recessed entries leaded transoms flat canopy, 5 pilasters, galvanized cornice arcade/frieze/cartouches, skylights; photos State/Liberty corner
# Match: REASSIGNED 35870537 648m2 25.4x25.7m contains 363-367 State (351-373 range) vs 25.0x24.4m; old 37a3cab8 named Gray Building contains 393 rejected, 2088d0ba 381 rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='82003737'; EAVE=5.6; TOTAL=6.9
NAME='Farrar Building'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'35870537-669f-44ff-a3fb-6b20007007e7','version':1,
  'outline':[[-123.0395832,44.9403093],[-123.0392798,44.9402333],[-123.0391725,44.9404509],[-123.0394731,44.9405268],[-123.0395832,44.9403093]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.74,0.62,0.50),roof=(0.34,0.32,0.30),trim=(0.86,0.80,0.70))
volume(b,5.6,'flat'); band(b,4.6,5.75,'trim',0.3)
storefront(b,0,4,h=4.2,w=2.6); storefront(b,3,4,h=4.2,w=2.6)
panels(b,1,5,1.2,4.0,w=1.4); panels(b,2,5,1.2,4.0,w=1.4)
# JUDGE r1: monitor rendered as V; skylight slab instead
b.box('glass',b.cx,b.cy,5.7,6.15,9,9,yaw=-0.35)
finish(b,'marion')
