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
 {'gersId':'180dd67b-e0ec-4eec-ae85-a9f51feba647','version':1,
  'outline':[[-122.6632668,45.5225889],[-122.66287,45.5225863],[-122.6628671,45.5227977],[-122.6632639,45.5228003],[-122.6632668,45.5225889]]},
]
footprints.use(FOOTPRINTS, name='Frigidaire Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89000091'; AZ=135
# Frigidaire Building, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Frigidaire/Templeton concrete+buff brick 2-3st flat parapet, north Burnside front recessed entry, picture-window bays, cast parapet ornament/finial, loading docks sides; photo N
# Footprint rooted: queue area 728m2 height 7.6 floors 3 score 75.9 front edge 2 (normal 90deg) GERS 180dd67b-e0ec-4eec-ae85-a9f51feba647
b=B(REF,wall=(0.72, 0.62, 0.5),roof=(0.25, 0.23, 0.22),trim=(0.82, 0.78, 0.68),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=7.6; TOTAL=8.4; FRONT=2
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
b.flat_roof(EAVE)  # flat roof + parapet/fascia, footprint ear-clipped
panels(b,0,6,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 0 L=30.9m floor0
panels(b,0,7,4.65,6.35,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=30.9m floor1
panels(b,1,5,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 1 L=23.4m floor0
panels(b,1,6,4.65,6.35,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=23.4m floor1
panels(b,2,6,0.85,2.55,w=2.4,arch=False,door_at=3,doors=None)  # edge 2 L=30.9m floor0
panels(b,2,7,4.65,6.35,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=30.9m floor1
panels(b,3,5,0.85,2.55,w=2.4,arch=False,door_at=None,doors=None)  # edge 3 L=23.4m floor0
panels(b,3,6,4.65,6.35,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=23.4m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
band(b,7.15,7.42,'trim',0.10)  # cornice/stringcourse
_x,_y=_fp(0.5,0.25); b.box('trim',_x,_y,EAVE,EAVE+1.5,3.2,0.5,yaw=fyaw)  # cast parapet ornament
_x,_y=_fp(0.5,0.25); b.box('trim',_x,_y,EAVE+1.5,EAVE+2.1,0.7,0.5,yaw=fyaw)  # finial
# Independent review (tranche18, separate agent, did not sculpt): flat parapet roof read hollow/slab and recessed entry weak; ear-clipped cap, parapet band and arched entry added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
cap(b,TOTAL-0.12,'roof',0.10); band2(b,EAVE-0.65,EAVE+0.05,'trim',0.18); arch_front(b,FRONT,t=0.5,w=4.2,h1=6.4)

finish(b,EAVE,TOTAL,['Frigidaire/Templeton concrete+buff brick 2-3st flat parapet, north Burnside front recessed entry, picture-window bays, cast parapet ornament/finial, loading docks sides; photo N','Queue footprint 728m2 height 7.6 floors 3 score 75.9 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 7.6')
