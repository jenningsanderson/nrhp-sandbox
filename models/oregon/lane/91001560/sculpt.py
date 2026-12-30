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
 {'gersId':'53d3e209-efa8-464e-83f8-d1abe70dbfe8','version':2,
  'outline':[[-123.0953053,44.0539898],[-123.0953051,44.0538497],[-123.0944027,44.0538502],[-123.0944029,44.0539904],[-123.0953053,44.0539898]]},
]
footprints.use(FOOTPRINTS, name="Lane County Farmers' Union Cooperative Wholesalers' Association Building")
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='91001560'; AZ=35
# Lane County Farmers' Union Cooperative Wholesalers' Association Building, Eugene — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos shiplap agricultural parapet elevator shafts sheds east store front long rectangle
b=B(REF,wall=(0.62, 0.55, 0.45),roof=(0.4, 0.4, 0.38),trim=(0.85, 0.8, 0.7),accent=(0.3, 0.4, 0.35))
EAVE=5.2; TOTAL=6.8; FRONT=2  # front edge chosen by compass 0deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
# Iteration3 independent review: single reverse-wound flat fan (render2 double fan z-fought) + parapet
for _i in range(len(b.pts)):
 _a,_c=b.pts[_i],b.pts[(_i+1)%len(b.pts)]; b.tri('roof',[b.cx,EAVE,-b.cy],b.P(_a,EAVE),b.P(_c,EAVE))
b.walls(EAVE+0.35,EAVE,'roof',b._offset(0.18))
band(b,EAVE-0.45,EAVE,'trim',0.14)
panels(b,0,3,0.6,3.2,w=1.8,arch=False,door_at=None)  # edge 0 L=15.5m floor0
panels(b,0,3,3.8,5.0,w=1.0,arch=False,door_at=None)  # edge 0 L=15.5m floor1
panels(b,1,12,0.6,3.2,w=1.8,arch=False,door_at=None)  # edge 1 L=72.2m floor0
panels(b,1,12,3.8,5.0,w=1.0,arch=False,door_at=None)  # edge 1 L=72.2m floor1
panels(b,2,3,0.6,3.2,w=1.8,arch=False,door_at=None)  # edge 2 L=15.5m floor0
panels(b,2,3,3.8,5.0,w=1.0,arch=False,door_at=None)  # edge 2 L=15.5m floor1
panels(b,3,12,0.6,3.2,w=1.8,arch=False,door_at=None)  # edge 3 L=72.2m floor0
panels(b,3,12,3.8,5.0,w=1.0,arch=False,door_at=None)  # edge 3 L=72.2m floor1
b.box('wall',b.cx-18,b.cy,0,10.5,6,7); b.box('accent',b.cx-18,b.cy,10.5,11.2,6.6,7.6); b.box('wall',b.cx+2,b.cy,0,8.6,5,6); b.box('roof',b.cx+16,b.cy,EAVE,7.6,10,9)
finish(b,EAVE,TOTAL,['Nomination+photos shiplap agricultural parapet elevator shafts sheds east store front long rectangle', 'Queue footprint 1125m2 height 6.294705390930176 floors 2 score 100.0 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
