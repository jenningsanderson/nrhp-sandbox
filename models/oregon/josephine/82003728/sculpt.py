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
 {'gersId':'774f5a03-c2d7-4f54-bf65-ea4803e282ce','version':2,
  'outline':[[-123.3285024,42.4446418],[-123.3284713,42.444699],[-123.3287106,42.4447698],[-123.3287421,42.4447118],[-123.3286473,42.4446837],[-123.3286751,42.4446326],[-123.3285491,42.4445953],[-123.3285209,42.4446472],[-123.3285024,42.4446418]]},
]
footprints.use(FOOTPRINTS, name='Clemens, Michael, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='82003728'; AZ=45
# Clemens, Michael, House, Grants Pass - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Arts&Crafts 2.5st shingle 33x35ft+rear porte-cochere/garage in footprint, east facade, gable porch+uncovered veranda, 2 east dormers, projecting bays, 3 chimneys; photos E facade
# Footprint rooted: queue area 215m2 height 4.607583999633789 floors None score 75.5 front edge 0 (normal 0deg) GERS 774f5a03-c2d7-4f54-bf65-ea4803e282ce
b=B(REF,wall=(0.55, 0.46, 0.36),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.6; TOTAL=10.0; FRONT=0
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,-2.40,1.17,20.34,12.49,EAVE,TOTAL,axis='x',over=0.38,yaw=-0.379)  # gable ridge -22deg
panels(b,0,2,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 0 L=6.8m floor0
panels(b,0,2,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=6.8m floor1
panels(b,1,6,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=21.2m floor0
panels(b,1,6,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=21.2m floor1
panels(b,2,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=6.9m floor0
panels(b,2,2,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=6.9m floor1
panels(b,3,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=8.4m floor0
panels(b,3,2,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=8.4m floor1
panels(b,4,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=6.1m floor0
panels(b,4,2,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=6.1m floor1
panels(b,5,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=11.1m floor0
panels(b,5,3,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=11.1m floor1
panels(b,6,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=6.2m floor0
panels(b,6,2,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=6.2m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.45,0,6.60,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,1.05,2.97,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,3.83,5.70,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.33,-1.1); dormer(b,_x,_y,6.95,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 1
_x,_y=_fp(0.67,-1.1); dormer(b,_x,_y,6.95,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 2
b.chimney(-7.91-b.cx,3.36-b.cy,10.85)  # chimney 1 on ridge
b.chimney(3.11-b.cx,-1.03-b.cy,10.85)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): gable porch/uncovered veranda token-sized; columned veranda + front gablet added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.92,h=3.2,depth=2.3,ncols=5); gablet(b,FRONT,t=0.5,w=2.7,h0=4.8,h=TOTAL-0.5)

finish(b,EAVE,TOTAL,['Arts&Crafts 2.5st shingle 33x35ft+rear porte-cochere/garage in footprint, east facade, gable porch+uncovered veranda, 2 east dormers, projecting bays, 3 chimneys; photos E facade','Queue footprint 215m2 height 4.607583999633789 floors None score 75.5 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 4.607583999633789')
