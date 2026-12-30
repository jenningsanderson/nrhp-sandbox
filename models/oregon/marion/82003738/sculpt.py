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
 {'gersId':'338a4357-e3d1-4cca-8768-27762f53a93f','version':2,
  'outline':[[-123.0077481,44.9310788],[-123.0078683,44.9311446],[-123.0079418,44.9310722],[-123.0078343,44.931014],[-123.0079875,44.9308795],[-123.0078756,44.9308181],[-123.0076887,44.9309853],[-123.0076793,44.9309803],[-123.0076342,44.9310203],[-123.0076406,44.9310242],[-123.0076281,44.9310362],[-123.0077016,44.9310752],[-123.0077177,44.9310624],[-123.0077481,44.9310788]]},
]
footprints.use(FOOTPRINTS, name="Oregon State Forester's Office Building")
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='82003738'; AZ=90
# Oregon State Forester's Office Building, Salem - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Arts&Crafts 1.5st L-plan 74x100ft, basalt flagstone front/chimneys, fir weatherboard, cedar-shake gable/hip roofs, hip dormers, NE front; photos NE
# Footprint rooted: queue area 448m2 height 7.183642387390137 floors None score 76.3 front edge 0 (normal 45deg) GERS 338a4357-e3d1-4cca-8768-27762f53a93f
b=B(REF,wall=(0.62, 0.58, 0.5),roof=(0.3, 0.26, 0.2),trim=(0.2, 0.32, 0.24),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=4.3; TOTAL=8.2; FRONT=0
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,-7.45,-3.61,26.39,19.45,EAVE,TOTAL,axis='x',over=0.38,yaw=0.898)  # main gable longest-edge axis 51deg
gable_prism(b,-7.45,-3.61,11.96,13.73,EAVE-0.15,TOTAL-0.95,axis='x',over=0.32,yaw=2.469)  # cross gable
panels(b,0,3,0.85,1.85,w=1.05,arch=False,door_at=1,doors=None)  # edge 0 L=11.9m floor0
panels(b,0,3,3.00,4.00,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=11.9m floor1
panels(b,1,3,0.85,1.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=9.9m floor0
panels(b,1,3,3.00,4.00,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=9.9m floor1
panels(b,2,3,0.85,1.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=10.6m floor0
panels(b,2,3,3.00,4.00,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=10.6m floor1
panels(b,3,5,0.85,1.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=19.2m floor0
panels(b,3,5,3.00,4.00,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=19.2m floor1
panels(b,4,3,0.85,1.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=11.1m floor0
panels(b,4,3,3.00,4.00,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=11.1m floor1
panels(b,5,7,0.85,1.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=23.6m floor0
panels(b,5,7,3.00,4.00,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=23.6m floor1
panels(b,7,2,0.85,1.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=5.7m floor0
panels(b,7,2,3.00,4.00,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=5.7m floor1
panels(b,10,2,0.85,1.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 10 L=7.2m floor0
panels(b,10,2,3.00,4.00,w=1.05,arch=False,door_at=None,doors=None)  # edge 10 L=7.2m floor1
panels(b,12,1,0.85,1.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 12 L=3.0m floor0
panels(b,12,1,3.00,4.00,w=1.05,arch=False,door_at=None,doors=None)  # edge 12 L=3.0m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
band(b,3.85,4.12,'trim',0.10)  # cornice/stringcourse
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.33,-1.1); dormer(b,_x,_y,4.65,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 1
_x,_y=_fp(0.67,-1.1); dormer(b,_x,_y,4.65,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 2
b.chimney(-12.35-b.cx,-9.76-b.cy,9.05)  # chimney 1 on ridge
# Independent review (tranche18, separate agent, did not sculpt): basalt stone front and dormered gable read as plain sprawling hip; stone base band, front gablet and stone chimney added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
band2(b,0,1.25,'stone',0.18); gablet(b,FRONT,t=0.5,w=3.0,h0=3.6,h=TOTAL-0.4); chimney_at(b,b.cx,b.cy,TOTAL+0.9,mat='stone',s=1.1)

finish(b,EAVE,TOTAL,['Arts&Crafts 1.5st L-plan 74x100ft, basalt flagstone front/chimneys, fir weatherboard, cedar-shake gable/hip roofs, hip dormers, NE front; photos NE','Queue footprint 448m2 height 7.183642387390137 floors None score 76.3 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 7.183642387390137')
