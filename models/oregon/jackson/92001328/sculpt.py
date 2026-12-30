# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 92001328 Peerless Rooms Building, Ashland -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/92001328-*.pdf).
# 2st vernacular brick commercial 25x65ft, flat roof cornice band, dual storefront transoms, paired arch-top 2nd windows; historic photo
# Match: LOBE/merged: old 0d765a37 named Peerless Hotel contains 243 4th, width 8.1m vs 7.6m, length 25.8m vs 19.8m rear addition merged; 4350317d 233/237 and 65fdf406 Peerless Restaurant 265 rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='92001328'; EAVE=7.8; TOTAL=8.1
NAME='Peerless Rooms Building'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'0d765a37-76d8-4204-8106-0d8515d1e3b9','version':3,
  'outline':[[-122.7078669,42.1976119],[-122.7078908,42.1975416],[-122.7075882,42.197485],[-122.7075642,42.1975553],[-122.7078669,42.1976119]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.56,0.33,0.25),roof=(0.31,0.29,0.27),trim=(0.82,0.76,0.66))
volume(b,7.8,'flat'); band(b,3.7,4.0,'trim',0.14); band(b,7.3,7.95,'trim',0.22)
storefront(b,2,2,h=3.4,w=2.0); panels(b,2,4,4.7,7.0,w=0.95,arch=True)
panels(b,1,6,4.7,7.0,w=0.95,arch=True); panels(b,3,6,4.7,7.0,w=0.95)
finish(b,'jackson')
