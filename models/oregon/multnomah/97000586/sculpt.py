# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f7fde955-1856-4b87-95ad-5821b9e0478c','version':1,
  'outline':[[-122.6969507,45.5145609],[-122.6969342,45.5145939],[-122.6970181,45.5146145],[-122.6970324,45.514586],[-122.6970883,45.5145997],[-122.6971632,45.5144502],[-122.6970483,45.5144219],[-122.6970654,45.5143878],[-122.69697,45.5143643],[-122.6969563,45.5143918],[-122.6969446,45.5143889],[-122.6969275,45.514423],[-122.6968978,45.5144157],[-122.6968593,45.5144925],[-122.6968979,45.5145019],[-122.6968774,45.5145429],[-122.6969507,45.5145609]]},
]
footprints.use(FOOTPRINTS, name='Annand--Loomis House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish

REF="97000586"; AZ=135
# Text+photos read/viewed: 2.5-story Georgian Revival, white cedar clapboard,
# medium-pitch hip roof flared eaves, dentil cornice, colossal N portico
# (2 pairs massive square columns, pediment), rounded 2nd-story balcony over
# front door, 10ft verandah NW->SE w/ brick columns, 7 arched dormers
# (3N 2W 1E 1S), 3 large brick chimneys, bay windows, dark shutters (photo).
b=B(REF, wall=(0.91,0.89,0.84), roof=(0.30,0.28,0.27), trim=(0.95,0.94,0.90), accent=(0.16,0.20,0.18))
b.colors["brick"]=(0.55,0.32,0.26); b.colors["stone"]=(0.58,0.36,0.30)
b.walls(1.0,mat="stone")                     # brick basement/foundation
b.walls(6.9,0.95,mat="wall")
band(b,6.85,7.3,"trim",0.22)                 # dentil cornice (band approx)
b.gable_roof(7.3,9.75,hip=True)  # render1: ridge high vs photo              # medium hip, footprint-rooted
# verandah roofs N + E (photo/text), posts
b.porch(15,width_frac=0.95,h=3.7,depth=1.7)
b.porch(12,width_frac=0.9,h=3.7,depth=1.7)
b.porch(4,width_frac=0.55,h=3.7,depth=1.5)
# colossal portico on north facade centre (between e15/e1), pediment+columns
import math as _m
cx,cy=-0.5,11.6; yaw=_m.radians(161); n=(0.33,0.94); d=(_m.cos(yaw),_m.sin(yaw))
for s in (-3.4,-2.5,2.5,3.4):
    b.box("trim",cx+d[0]*s+n[0]*1.9,cy+d[1]*s+n[1]*1.9,0,7.3,0.55,0.55,yaw=yaw)
b.box("trim",cx+n[0]*1.9,cy+n[1]*1.9,7.05,7.55,8.6,2.2,yaw=yaw)  # entablature
# independent review: nomination photos show a FLAT entablature portico roof, no
# pediment; render2 invented pediment triangle removed, flat slab + cornice instead.
b.box("roof",cx+n[0]*0.9,cy+n[1]*0.9,7.55,7.78,8.8,3.4,yaw=yaw)
b.box("trim",cx+n[0]*1.9,cy+n[1]*1.9,7.78,7.92,8.8,0.35,yaw=yaw)
# rounded balcony over front door (prism approx) + railing
prism(b,cx+n[0]*1.2,cy+n[1]*1.2,1.7,4.15,4.35,mat="trim",n=12)
prism(b,cx+n[0]*1.2,cy+n[1]*1.2,1.65,4.35,5.0,mat="accent",n=12)
# windows two rows + shutters read via dark glass; door north centre
for idx,cnt in [(15,3),(1,3),(3,2),(12,4),(14,2),(5,3),(7,3),(4,6)]:
    panels(b,idx,cnt,1.5,3.3,w=1.0)
    panels(b,idx,cnt,4.7,6.5,w=1.0)
panels(b,15,1,0.1,3.2,w=1.3,doors=(0,))
# 7 dormers: 3N 2W 1E 1S, arched sash (dormer helper approx)
for (x,y,yw) in [(-4.5,10.5,0.35),(-0.5,11.8,0.35),(3.2,9.8,0.35),(-10.5,4.0,-1.2),(-12.0,-2.0,-1.2),(6.5,0.5,1.9),(-3.5,-8.5,3.5)]:
    dormer(b,x,y,7.45,w=1.45,d=1.5,h=1.6,yaw=yw)  # render1: dormers too small vs photo
for (x,y) in [(-8.5,9.5),(5.5,-5.5),(-11.5,-1.0)]:
    b.box("brick",x,y,7.5,11.0,1.0,1.0)      # 3 large brick chimneys
finish(b,7.3,11.0,
 ["Text+photos: white clapboard 2.5-story Georgian, hip roof, colossal pedimented N portico 2 pairs square columns, rounded balcony, verandah, 7 dormers 3N/2W/1E/1S, 3 brick chimneys, bays, dark shutters"],
 ["Overture heightM 6.1 below 2.5-story photo massing: eave 7.3/ridge 10.1 estimated from text+photo; verandah/portico extend beyond footprint edge; dormer arch simplified",
  "Render1->2 + independent-review render3 recorded in README.md"],
 az=AZ,height_note="Overture 6.1/floors2 undercounts 2.5 stories; heights estimated from nomination+photo")
