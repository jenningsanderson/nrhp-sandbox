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
 {'gersId':'131787fb-a313-45d4-812c-ac1a41d9886d','version':1,
  'outline':[[-123.264643,44.5718146],[-123.2648687,44.5718757],[-123.2648938,44.5718286],[-123.2648484,44.5718163],[-123.2648651,44.571785],[-123.2648074,44.5717694],[-123.264815,44.571755],[-123.2647654,44.5717416],[-123.2647527,44.5717653],[-123.2647118,44.5717542],[-123.264707,44.5717633],[-123.264675,44.5717546],[-123.264643,44.5718146]]},
]
footprints.use(FOOTPRINTS, name='Hadley-Locke House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='81000474'; AZ=45
# Hadley-Locke House, Corvallis - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Queen Anne 2.5st frame 65x33ft, shiplap 1st/shingle 2nd, multi-gable roof, east front, south polygonal bay, wrap veranda, 2 brick chimneys, lunette; photos S+E
# Footprint rooted: queue area 162m2 height None floors None score 76.3 front edge 11 (normal 0deg) GERS 131787fb-a313-45d4-812c-ac1a41d9886d
b=B(REF,wall=(0.85, 0.82, 0.74),roof=(0.25, 0.23, 0.22),trim=(0.45, 0.35, 0.28),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.4; TOTAL=10.4; FRONT=11
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,-0.91,1.23,18.01,10.32,EAVE,TOTAL,axis='x',over=0.38,yaw=-0.361)  # main gable longest-edge axis -21deg
gable_prism(b,-0.91,1.23,5.71,8.43,EAVE-0.15,TOTAL-0.95,axis='x',over=0.32,yaw=1.210)  # cross gable
panels(b,0,5,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=19.1m floor0
panels(b,0,5,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=19.1m floor1
panels(b,1,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=5.6m floor0
panels(b,1,2,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=5.6m floor1
panels(b,2,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=3.8m floor0
panels(b,2,1,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=3.8m floor1
panels(b,3,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=3.7m floor0
panels(b,3,1,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=3.7m floor1
panels(b,4,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=4.9m floor0
panels(b,4,1,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=4.9m floor1
panels(b,6,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=4.2m floor0
panels(b,6,1,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=4.2m floor1
panels(b,7,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=2.8m floor0
panels(b,7,1,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=2.8m floor1
panels(b,8,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=3.5m floor0
panels(b,8,1,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=3.5m floor1
panels(b,10,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 10 L=2.7m floor0
panels(b,10,1,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 10 L=2.7m floor1
panels(b,11,2,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 11 L=7.1m floor0
panels(b,11,2,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 11 L=7.1m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.45,0,6.40,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,1.05,2.88,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,3.71,5.50,1.0,0.18,yaw=fyaw)
b.chimney(-5.93-b.cx,3.13-b.cy,11.25)  # chimney 1 on ridge
b.chimney(4.11-b.cx,-0.66-b.cy,11.25)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): wrap veranda rendered as a token slab and stringcourse division missing; full-width columned veranda + stringcourse band added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.95,h=3.4,depth=2.4,ncols=6); band2(b,3.15,3.45,'trim',0.16)

finish(b,EAVE,TOTAL,['Queen Anne 2.5st frame 65x33ft, shiplap 1st/shingle 2nd, multi-gable roof, east front, south polygonal bay, wrap veranda, 2 brick chimneys, lunette; photos S+E','Queue footprint 162m2 height None floors None score 76.3 front edge 11'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height None')
