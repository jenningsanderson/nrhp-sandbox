# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys,math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'7cc2e617-539a-45e0-b1d2-00799ea9ef3b','version':2,
  'outline':[[-122.8701286,42.3228905],[-122.8703405,42.3231154],[-122.8703333,42.3231192],[-122.870329,42.3231214],[-122.8707493,42.3235676],[-122.8707544,42.3235649],[-122.8707928,42.323545],[-122.8709819,42.3234469],[-122.8706539,42.3230987],[-122.8706409,42.3231054],[-122.8703378,42.3227836],[-122.8703368,42.3227825],[-122.8701286,42.3228905]]},
]
footprints.use(FOOTPRINTS, name='Medford Grocery Company Warehouse')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='02000659'; AZ=35
# Medford Grocery Company Warehouse, Medford — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos brick warehouse basement arch windows common bond sash recessed entry concrete additions
b=B(REF,wall=(0.54, 0.3, 0.22),roof=(0.34, 0.32, 0.3),trim=(0.78, 0.72, 0.62),accent=(0.4, 0.38, 0.35))
EAVE=8.0; TOTAL=9.0; FRONT=6  # front edge chosen by compass 90deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
# Iteration3 independent review: single reverse-wound flat fan (render2 double fan z-fought) + parapet
for _i in range(len(b.pts)):
 _a,_c=b.pts[_i],b.pts[(_i+1)%len(b.pts)]; b.tri('roof',[b.cx,EAVE,-b.cy],b.P(_a,EAVE),b.P(_c,EAVE))
b.walls(EAVE+0.35,EAVE,'roof',b._offset(0.18))
band(b,EAVE-0.45,EAVE,'trim',0.14)
panels(b,0,7,0.8,2.6,w=1.2,arch=False,door_at=None)  # edge 0 L=30.4m floor0
panels(b,0,7,4.2,6.8,w=1.4,arch=False,door_at=None)  # edge 0 L=30.4m floor1
panels(b,3,13,0.8,2.6,w=1.2,arch=False,door_at=None)  # edge 3 L=60.2m floor0
panels(b,3,13,4.2,6.8,w=1.4,arch=False,door_at=None)  # edge 3 L=60.2m floor1
panels(b,5,1,0.8,2.6,w=1.2,arch=False,door_at=None)  # edge 5 L=3.9m floor0
panels(b,5,1,4.2,6.8,w=1.4,arch=False,door_at=None)  # edge 5 L=3.9m floor1
panels(b,6,4,0.8,2.6,w=1.2,arch=False,door_at=2)  # edge 6 L=19.0m floor0
panels(b,6,4,4.2,6.8,w=1.4,arch=False,door_at=None)  # edge 6 L=19.0m floor1
panels(b,7,10,0.8,2.6,w=1.2,arch=False,door_at=None)  # edge 7 L=47.0m floor0
panels(b,7,10,4.2,6.8,w=1.4,arch=False,door_at=None)  # edge 7 L=47.0m floor1
panels(b,9,9,0.8,2.6,w=1.2,arch=False,door_at=None)  # edge 9 L=43.4m floor0
panels(b,9,9,4.2,6.8,w=1.4,arch=False,door_at=None)  # edge 9 L=43.4m floor1
panels(b,10,5,0.8,2.6,w=1.2,arch=False,door_at=None)  # edge 10 L=20.9m floor0
panels(b,10,5,4.2,6.8,w=1.4,arch=False,door_at=None)  # edge 10 L=20.9m floor1
finish(b,EAVE,TOTAL,['Nomination+photos brick warehouse basement arch windows common bond sash recessed entry concrete additions', 'Queue footprint 2034m2 height 8.367107391357422 floors None score 100.0 front edge 6'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
