# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 96000172 Medford Central Firehall -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/96000172-*.pdf).
# 2st brick 50x100ft, corbeled corner tower, cast-concrete stringcourse, apparatus doors, arched upper windows; photos W/S historic
# Match: REASSIGNED 8ad64b3f 457m2 15.1x30.4m =50x100ft exact, 121 E 6th (110 renumbered/sequence); old 6d56009e Portal Brewing 1030m2 rejected, Woolworth 7239b107 rejected named
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='96000172'; EAVE=8.2; TOTAL=12.4
NAME='Medford Central Firehall'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'8ad64b3f-39c6-4cc5-8651-d1b766a93d41','version':2,
  'outline':[[-122.8732971,42.3275153],[-122.8735979,42.327358],[-122.8734919,42.3272472],[-122.8731912,42.3274045],[-122.8732971,42.3275153]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.55,0.30,0.22),roof=(0.30,0.28,0.26),trim=(0.80,0.76,0.68))
volume(b,8.2,'flat'); band(b,4.0,4.3,'trim',0.14); band(b,7.7,8.35,'trim',0.2)
storefront(b,3,3,h=3.6,w=2.6)  # apparatus doors, east front
for e,c in [(3,4),(2,7),(0,7)]: panels(b,e,c,4.9,7.3,w=1.0,arch=True)
# corbeled corner tower at SE corner
# JUDGE r1: tower was mid-facade; moved to front corner (edge3 end)
_tx,_ty=b.pts[3]; b.box('wall',_tx,_ty,0,10.6,3.0,3.0,yaw=0.61); cone(b,_tx,_ty,2.3,10.6,12.4,mat='roof',n=4,phase=0.61)
finish(b,'jackson')
