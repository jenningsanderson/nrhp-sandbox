# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003319 First National Bank, Vaupel Store and Oregon Hotel, Ashland -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/80003319-*.pdf).
# 1909 bank 60x30ft buff brick granite base pilasters deep cornice + 1910 Vaupel/Oregon Hotel 56x100ft plate-glass store, casements, 5 pilasters, common wall, E front; photos S/E historic
# Match: PAIR: old 599c8ac6 named First National Bank 290m2 + 4a1e24e5 named Vaupel Store/Oregon Hotel 510m2 16.7x30.5m=56x100ft; both modelled, GERS=bank polygon, Vaupel GERS recorded
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='80003319'; EAVE=9.6; TOTAL=11.6
NAME='First National Bank, Vaupel Store and Oregon Hotel Buildings'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'599c8ac6-5463-4a51-a1c2-7a6460da2a9d','version':1,
  'outline':[[-122.7142968,42.1964389],[-122.7140858,42.196664],[-122.7141806,42.1967128],[-122.7143916,42.1964877],[-122.7142968,42.1964389]]},
 {'gersId':'4a1e24e5-c95e-448f-8f69-67d10bf2fca1','version':1,
  'outline':[[-122.7143916,42.1964877],[-122.7141806,42.1967128],[-122.7143472,42.1967985],[-122.7145583,42.1965735],[-122.7143916,42.1964877]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.76,0.66,0.50),roof=(0.34,0.32,0.30),trim=(0.88,0.84,0.76))
# bank (poly0)
volume(b,9.6,'flat'); band(b,0,0.9,'stone',0.12); band(b,8.9,9.75,'trim',0.28)
storefront(b,1,3,h=3.8,w=1.9); panels(b,1,4,5.2,8.4,w=1.1); panels(b,0,7,5.2,8.4,w=1.1)
# Vaupel/Oregon Hotel (poly1), taller
b.set_poly(1); volume(b,11.4,'flat'); band(b,4.2,4.55,'trim',0.16); band(b,10.7,11.55,'trim',0.28)
storefront(b,1,5,h=3.9,w=2.2); panels(b,1,5,5.4,7.6,w=1.2); panels(b,1,5,8.2,10.4,w=1.2); panels(b,0,7,5.4,10.4,w=1.1)
finish(b,'jackson')
