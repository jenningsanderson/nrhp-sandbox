# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 81000492 Frank E. Bybee House, Jacksonville -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/81000492-*.pdf).
# c1900 Rural Gothic T-plan 1.5st arm16x36+stem12x24ft, steep gables twin dormers NE, hip porch turned posts, white clapboard, attached 18x18ft ~45ft battered water tower hip roof; photos house/tower/gable
# Match: LOBE/merged: old f93f123b named Frank E. Bybee House contains 4491 W Main, 229m2 articulated T+tower vs ~116m2; e46df03b unaddressed neighbour rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
from _oregon_rematch_builder import *
REF='81000492'; EAVE=4.8; TOTAL=14.2
NAME='Bybee, Frank E., House'
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId':'f93f123b-4982-462e-913b-16dbaa83aa6b','version':3,
  'outline':[[-122.94343,42.3249919],[-122.9434807,42.3249741],[-122.9434922,42.3249472],[-122.9434728,42.324922],[-122.9434968,42.3249124],[-122.9435312,42.3248987],[-122.943513,42.3248716],[-122.9435083,42.3248644],[-122.9434739,42.3248196],[-122.9434127,42.324844],[-122.9434169,42.3248499],[-122.9433813,42.3248632],[-122.9434059,42.3248972],[-122.9433475,42.3249191],[-122.9433638,42.3249446],[-122.9432918,42.3249699],[-122.9433391,42.325044],[-122.9434405,42.3250084],[-122.94343,42.3249919]]},
]
b=B(REF,NAME,FOOTPRINTS,wall=(0.88,0.85,0.78),roof=(0.38,0.35,0.32),trim=(0.95,0.93,0.88))
volume(b,4.8,'gable',8.8); band(b,0,0.45,'stone',0.07)
panels(b,15,4,0.9,2.7,w=0.9,doors={1}); panels(b,15,3,3.7,5.4,w=0.85)
porch_cols(b,15,width_frac=0.7,h=2.9,depth=1.8,ncols=4)
dormer(b,-2,3,5.6,w=1.1,d=1.2,h=1.0,yaw=0.44); dormer(b,2,5,5.6,w=1.1,d=1.2,h=1.0,yaw=0.44)
# attached battered water tower, SE lobe
b.box('wall',6,-4,0,11.5,5.2,5.2,yaw=0.44); cone(b,6,-4,4.0,11.5,14.2,mat='roof',n=4,phase=0.44)
# JUDGE r1: water-tower openings
b.box('glass',8.6,-1.4,8.5,10.5,1.0,0.15,yaw=0.44); b.box('glass',8.6,-1.4,4.5,6.5,1.0,0.15,yaw=0.44)
finish(b,'jackson')
