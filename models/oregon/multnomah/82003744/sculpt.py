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
 {'gersId':'24424ee2-cac7-4153-8bfd-81967940876e','version':1,
  'outline':[[-122.6781655,45.5196373],[-122.6784433,45.5191086],[-122.677684,45.5189127],[-122.6774061,45.5194414],[-122.6781655,45.5196373]]},
]
footprints.use(FOOTPRINTS, name='Meier and Frank Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='82003744'; AZ=35
# Meier and Frank Building, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos Meier Frank 15st white terra cotta full block 9 10 bays display partial upper setback
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.38, 0.36, 0.33),trim=(0.96, 0.94, 0.9),accent=(0.45, 0.42, 0.38))
EAVE=57.0; TOTAL=63.0; FRONT=2  # front edge chosen by compass 0deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
# Iteration3 independent review: single reverse-wound flat fan (render2 double fan z-fought) + parapet
for _i in range(len(b.pts)):
 _a,_c=b.pts[_i],b.pts[(_i+1)%len(b.pts)]; b.tri('roof',[b.cx,EAVE,-b.cy],b.P(_a,EAVE),b.P(_c,EAVE))
b.walls(EAVE+0.35,EAVE,'roof',b._offset(0.18))
band(b,EAVE-0.45,EAVE,'trim',0.14)
panels(b,0,10,0.3,5.5,w=2.6,arch=False,door_at=None)  # edge 0 L=62.3m floor0
panels(b,0,10,7.0,10.0,w=2.2,arch=False,door_at=None)  # edge 0 L=62.3m floor1
panels(b,0,10,11.0,14.0,w=2.2,arch=False,door_at=None)  # edge 0 L=62.3m floor2
panels(b,0,10,15.0,18.0,w=2.2,arch=False,door_at=None)  # edge 0 L=62.3m floor3
panels(b,0,10,19.0,22.0,w=2.2,arch=False,door_at=None)  # edge 0 L=62.3m floor4
panels(b,0,10,23.0,26.0,w=2.2,arch=False,door_at=None)  # edge 0 L=62.3m floor5
panels(b,0,10,27.0,30.0,w=2.2,arch=False,door_at=None)  # edge 0 L=62.3m floor6
panels(b,0,10,31.0,34.0,w=2.2,arch=False,door_at=None)  # edge 0 L=62.3m floor7
panels(b,0,10,35.0,38.0,w=2.2,arch=False,door_at=None)  # edge 0 L=62.3m floor8
panels(b,0,10,39.0,42.0,w=2.2,arch=False,door_at=None)  # edge 0 L=62.3m floor9
panels(b,0,10,43.0,46.0,w=2.2,arch=False,door_at=None)  # edge 0 L=62.3m floor10
panels(b,0,10,47.0,50.0,w=2.2,arch=False,door_at=None)  # edge 0 L=62.3m floor11
panels(b,0,10,51.0,54.0,w=2.2,arch=False,door_at=None)  # edge 0 L=62.3m floor12
panels(b,0,10,55.0,58.0,w=2.2,arch=False,door_at=None)  # edge 0 L=62.3m floor13
panels(b,1,10,0.3,5.5,w=2.6,arch=False,door_at=None)  # edge 1 L=63.1m floor0
panels(b,1,10,7.0,10.0,w=2.2,arch=False,door_at=None)  # edge 1 L=63.1m floor1
panels(b,1,10,11.0,14.0,w=2.2,arch=False,door_at=None)  # edge 1 L=63.1m floor2
panels(b,1,10,15.0,18.0,w=2.2,arch=False,door_at=None)  # edge 1 L=63.1m floor3
panels(b,1,10,19.0,22.0,w=2.2,arch=False,door_at=None)  # edge 1 L=63.1m floor4
panels(b,1,10,23.0,26.0,w=2.2,arch=False,door_at=None)  # edge 1 L=63.1m floor5
panels(b,1,10,27.0,30.0,w=2.2,arch=False,door_at=None)  # edge 1 L=63.1m floor6
panels(b,1,10,31.0,34.0,w=2.2,arch=False,door_at=None)  # edge 1 L=63.1m floor7
panels(b,1,10,35.0,38.0,w=2.2,arch=False,door_at=None)  # edge 1 L=63.1m floor8
panels(b,1,10,39.0,42.0,w=2.2,arch=False,door_at=None)  # edge 1 L=63.1m floor9
panels(b,1,10,43.0,46.0,w=2.2,arch=False,door_at=None)  # edge 1 L=63.1m floor10
panels(b,1,10,47.0,50.0,w=2.2,arch=False,door_at=None)  # edge 1 L=63.1m floor11
panels(b,1,10,51.0,54.0,w=2.2,arch=False,door_at=None)  # edge 1 L=63.1m floor12
panels(b,1,10,55.0,58.0,w=2.2,arch=False,door_at=None)  # edge 1 L=63.1m floor13
panels(b,2,10,0.3,5.5,w=2.6,arch=False,door_at=5)  # edge 2 L=62.3m floor0
panels(b,2,10,7.0,10.0,w=2.2,arch=False,door_at=None)  # edge 2 L=62.3m floor1
panels(b,2,10,11.0,14.0,w=2.2,arch=False,door_at=None)  # edge 2 L=62.3m floor2
panels(b,2,10,15.0,18.0,w=2.2,arch=False,door_at=None)  # edge 2 L=62.3m floor3
panels(b,2,10,19.0,22.0,w=2.2,arch=False,door_at=None)  # edge 2 L=62.3m floor4
panels(b,2,10,23.0,26.0,w=2.2,arch=False,door_at=None)  # edge 2 L=62.3m floor5
panels(b,2,10,27.0,30.0,w=2.2,arch=False,door_at=None)  # edge 2 L=62.3m floor6
panels(b,2,10,31.0,34.0,w=2.2,arch=False,door_at=None)  # edge 2 L=62.3m floor7
panels(b,2,10,35.0,38.0,w=2.2,arch=False,door_at=None)  # edge 2 L=62.3m floor8
panels(b,2,10,39.0,42.0,w=2.2,arch=False,door_at=None)  # edge 2 L=62.3m floor9
panels(b,2,10,43.0,46.0,w=2.2,arch=False,door_at=None)  # edge 2 L=62.3m floor10
panels(b,2,10,47.0,50.0,w=2.2,arch=False,door_at=None)  # edge 2 L=62.3m floor11
panels(b,2,10,51.0,54.0,w=2.2,arch=False,door_at=None)  # edge 2 L=62.3m floor12
panels(b,2,10,55.0,58.0,w=2.2,arch=False,door_at=None)  # edge 2 L=62.3m floor13
panels(b,3,10,0.3,5.5,w=2.6,arch=False,door_at=None)  # edge 3 L=63.1m floor0
panels(b,3,10,7.0,10.0,w=2.2,arch=False,door_at=None)  # edge 3 L=63.1m floor1
panels(b,3,10,11.0,14.0,w=2.2,arch=False,door_at=None)  # edge 3 L=63.1m floor2
panels(b,3,10,15.0,18.0,w=2.2,arch=False,door_at=None)  # edge 3 L=63.1m floor3
panels(b,3,10,19.0,22.0,w=2.2,arch=False,door_at=None)  # edge 3 L=63.1m floor4
panels(b,3,10,23.0,26.0,w=2.2,arch=False,door_at=None)  # edge 3 L=63.1m floor5
panels(b,3,10,27.0,30.0,w=2.2,arch=False,door_at=None)  # edge 3 L=63.1m floor6
panels(b,3,10,31.0,34.0,w=2.2,arch=False,door_at=None)  # edge 3 L=63.1m floor7
panels(b,3,10,35.0,38.0,w=2.2,arch=False,door_at=None)  # edge 3 L=63.1m floor8
panels(b,3,10,39.0,42.0,w=2.2,arch=False,door_at=None)  # edge 3 L=63.1m floor9
panels(b,3,10,43.0,46.0,w=2.2,arch=False,door_at=None)  # edge 3 L=63.1m floor10
panels(b,3,10,47.0,50.0,w=2.2,arch=False,door_at=None)  # edge 3 L=63.1m floor11
panels(b,3,10,51.0,54.0,w=2.2,arch=False,door_at=None)  # edge 3 L=63.1m floor12
panels(b,3,10,55.0,58.0,w=2.2,arch=False,door_at=None)  # edge 3 L=63.1m floor13
b.box('wall',b.cx,b.cy,EAVE,TOTAL,42,42); b.box('roof',b.cx,b.cy,TOTAL,TOTAL+0.4,43,43); band(b,EAVE-1.2,EAVE,'trim',0.25)
for _h in [EAVE*0.34,EAVE*0.62,EAVE*0.88]: band(b,_h,_h+0.32,'trim',0.12)
finish(b,EAVE,TOTAL,['Nomination+photos Meier Frank 15st white terra cotta full block 9 10 bays display partial upper setback', 'Queue footprint 3956m2 height 63.0 floors 15 score 140.0 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
