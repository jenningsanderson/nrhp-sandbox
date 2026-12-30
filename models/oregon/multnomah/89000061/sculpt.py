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
 {'gersId':'07f82018-80ea-4008-afd5-d76e0780fdd7','version':2,
  'outline':[[-122.6855499,45.5299538],[-122.6863349,45.5299398],[-122.6863149,45.5293879],[-122.6855299,45.5294018],[-122.6855499,45.5299538]]},
]
footprints.use(FOOTPRINTS, name='Marshall--Wells Company Warehouse No. 2')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89000061'; AZ=35
# Marshall--Wells Company Warehouse No. 2, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos Chicago warehouse 7st concrete full block 16 bays pilasters arch panels cornices NE tower water tower
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.36, 0.34, 0.31),trim=(0.7, 0.66, 0.6),accent=(0.3, 0.32, 0.34))
EAVE=22.6; TOTAL=24.0; FRONT=0  # front edge chosen by compass 90deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
# Iteration3 independent review: single reverse-wound flat fan (render2 double fan z-fought) + parapet
for _i in range(len(b.pts)):
 _a,_c=b.pts[_i],b.pts[(_i+1)%len(b.pts)]; b.tri('roof',[b.cx,EAVE,-b.cy],b.P(_a,EAVE),b.P(_c,EAVE))
b.walls(EAVE+0.35,EAVE,'roof',b._offset(0.18))
band(b,EAVE-0.45,EAVE,'trim',0.14)
panels(b,0,16,0.6,5.5,w=1.8,arch=True,door_at=8)  # edge 0 L=61.2m floor0
panels(b,0,16,7.0,9.0,w=1.6,arch=False,door_at=None)  # edge 0 L=61.2m floor1
panels(b,0,16,9.8,11.8,w=1.6,arch=False,door_at=None)  # edge 0 L=61.2m floor2
panels(b,0,16,12.6,14.6,w=1.6,arch=False,door_at=None)  # edge 0 L=61.2m floor3
panels(b,0,16,15.399999999999999,17.4,w=1.6,arch=False,door_at=None)  # edge 0 L=61.2m floor4
panels(b,0,16,18.2,20.2,w=1.6,arch=False,door_at=None)  # edge 0 L=61.2m floor5
panels(b,0,16,21.0,23.0,w=1.6,arch=False,door_at=None)  # edge 0 L=61.2m floor6
panels(b,1,16,0.6,5.5,w=1.8,arch=True,door_at=None)  # edge 1 L=61.0m floor0
panels(b,1,16,7.0,9.0,w=1.6,arch=False,door_at=None)  # edge 1 L=61.0m floor1
panels(b,1,16,9.8,11.8,w=1.6,arch=False,door_at=None)  # edge 1 L=61.0m floor2
panels(b,1,16,12.6,14.6,w=1.6,arch=False,door_at=None)  # edge 1 L=61.0m floor3
panels(b,1,16,15.399999999999999,17.4,w=1.6,arch=False,door_at=None)  # edge 1 L=61.0m floor4
panels(b,1,16,18.2,20.2,w=1.6,arch=False,door_at=None)  # edge 1 L=61.0m floor5
panels(b,1,16,21.0,23.0,w=1.6,arch=False,door_at=None)  # edge 1 L=61.0m floor6
panels(b,2,16,0.6,5.5,w=1.8,arch=True,door_at=None)  # edge 2 L=61.2m floor0
panels(b,2,16,7.0,9.0,w=1.6,arch=False,door_at=None)  # edge 2 L=61.2m floor1
panels(b,2,16,9.8,11.8,w=1.6,arch=False,door_at=None)  # edge 2 L=61.2m floor2
panels(b,2,16,12.6,14.6,w=1.6,arch=False,door_at=None)  # edge 2 L=61.2m floor3
panels(b,2,16,15.399999999999999,17.4,w=1.6,arch=False,door_at=None)  # edge 2 L=61.2m floor4
panels(b,2,16,18.2,20.2,w=1.6,arch=False,door_at=None)  # edge 2 L=61.2m floor5
panels(b,2,16,21.0,23.0,w=1.6,arch=False,door_at=None)  # edge 2 L=61.2m floor6
panels(b,3,16,0.6,5.5,w=1.8,arch=True,door_at=None)  # edge 3 L=61.0m floor0
panels(b,3,16,7.0,9.0,w=1.6,arch=False,door_at=None)  # edge 3 L=61.0m floor1
panels(b,3,16,9.8,11.8,w=1.6,arch=False,door_at=None)  # edge 3 L=61.0m floor2
panels(b,3,16,12.6,14.6,w=1.6,arch=False,door_at=None)  # edge 3 L=61.0m floor3
panels(b,3,16,15.399999999999999,17.4,w=1.6,arch=False,door_at=None)  # edge 3 L=61.0m floor4
panels(b,3,16,18.2,20.2,w=1.6,arch=False,door_at=None)  # edge 3 L=61.0m floor5
panels(b,3,16,21.0,23.0,w=1.6,arch=False,door_at=None)  # edge 3 L=61.0m floor6
b.box('wall',b.cx+24,b.cy+24,0,TOTAL+2.5,9,9); prism(b,b.cx-20,b.cy+22,2.2,TOTAL,TOTAL+4.5,mat='accent',n=12); cone(b,b.cx-20,b.cy+22,2.7,TOTAL+4.5,TOTAL+6,mat='roof',n=12)
for _h in [EAVE*0.34,EAVE*0.62,EAVE*0.88]: band(b,_h,_h+0.32,'trim',0.12)
finish(b,EAVE,TOTAL,['Nomination+photos Chicago warehouse 7st concrete full block 16 bays pilasters arch panels cornices NE tower water tower', 'Queue footprint 3761m2 height 23.255849838256836 floors 8 score 105.7 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
