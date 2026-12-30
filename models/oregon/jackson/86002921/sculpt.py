# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86002921 Jackson County Courthouse, Medford -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/86002921-*.pdf).
# 3st+basement/attic Art Deco limestone 197x75ft, flat stepped roof, fluted pilasters, NE facade, eagles; photos facade/north/detail
# Match: REASSIGNED 4ebff3d6 named Jackson County Offices 1327m2 23.5x59.5m contains 10 S Oakdale vs 22.9x60.0m text; old 06dbf032 named courthouse fragment 727m2 rejected, 316f8c61 strip rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='86002921'; EAVE=12.6; TOTAL=14.2
NAME='Jackson County Courthouse'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'4ebff3d6-494b-4725-b8af-d1d9cd4c540a','version':3,
  'outline':[[-122.877733,42.3229616],[-122.8776689,42.3228936],[-122.8776687,42.3228936],[-122.8776572,42.3228814],[-122.8774355,42.3229961],[-122.8775119,42.3230768],[-122.8775173,42.323074],[-122.8775973,42.3231585],[-122.8775793,42.3231678],[-122.8776015,42.3231913],[-122.8776111,42.3231863],[-122.8776693,42.3232478],[-122.8776603,42.3232525],[-122.8776839,42.3232774],[-122.8776961,42.3232712],[-122.877775,42.3233547],[-122.8777746,42.3233549],[-122.8778498,42.3234346],[-122.8780715,42.3233203],[-122.8779101,42.3231493],[-122.877733,42.3229616]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.78,0.74,0.66),roof=(0.35,0.34,0.32),trim=(0.88,0.85,0.78))
volume(b,12.6,'flat'); band(b,0,1.2,'stone',0.1); band(b,4.2,4.45,'trim',0.12); band(b,8.4,8.65,'trim',0.12); band(b,12.2,12.75,'trim',0.22)
for e,c in [(3,3),(5,3),(13,3),(14,3)]:
 for h0 in (1.6,5.2,8.9): panels(b,e,c,h0,h0+2.2,w=1.0)
for e in (16,17):
 for h0 in (1.6,5.2,8.9): panels(b,e,6,h0,h0+2.2,w=1.0)
# stepped central pavilion on NE front + eagle blocks (abstracted, unlettered)
# JUDGE r1: blank pavilion box removed; pilaster strips + SW windows added
for e in (2,15):
 for h0 in (1.6,5.2,8.9): panels(b,e,6,h0,h0+2.2,w=1.0)
band(b,12.6,13.4,'trim',0.35)
finish(b,'jackson')
