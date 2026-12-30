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
 {'gersId':'bc3f5e74-00b7-4d83-8700-6d49682e37f3','version':1,
  'outline':[[-122.6002173,45.3569994],[-122.6002352,45.3570097],[-122.6002992,45.3569511],[-122.6001285,45.3568604],[-122.6001074,45.3568697],[-122.6000378,45.3569348],[-122.6001093,45.3569731],[-122.6001187,45.3569641],[-122.600206,45.3570099],[-122.6002173,45.3569994]]},
]
footprints.use(FOOTPRINTS, name='Latourette, DeWitt Clinton, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='92000127'; AZ=225
# Latourette, DeWitt Clinton, House, Oregon City - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Queen Anne vernacular 2st ell, steep gable+hip volume, shiplap/shingle, west facade, wrap hip porch, gabled dormers N+E, polygonal bay; photos facade+S/W
# Footprint rooted: queue area 173m2 height 6.7 floors 1 score 76.1 front edge 1 (normal 180deg) GERS bc3f5e74-00b7-4d83-8700-6d49682e37f3
b=B(REF,wall=(0.85, 0.82, 0.74),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.1; TOTAL=9.6; FRONT=1
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,-0.06,-1.56,16.39,10.21,EAVE,TOTAL,axis='x',over=0.38,yaw=-0.644)  # main gable longest-edge axis -37deg
gable_prism(b,-0.06,-1.56,5.65,7.67,EAVE-0.15,TOTAL-0.95,axis='x',over=0.32,yaw=0.927)  # cross gable
panels(b,1,2,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 1 L=8.2m floor0
panels(b,1,2,3.90,5.60,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=8.2m floor1
panels(b,2,5,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=16.7m floor0
panels(b,2,5,3.90,5.60,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=16.7m floor1
panels(b,4,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=9.0m floor0
panels(b,4,3,3.90,5.60,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=9.0m floor1
panels(b,5,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=7.0m floor0
panels(b,5,2,3.90,5.60,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=7.0m floor1
panels(b,7,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=8.5m floor0
panels(b,7,2,3.90,5.60,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=8.5m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.45,0,6.10,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,1.05,2.75,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,3.54,5.20,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.33,-1.1); dormer(b,_x,_y,6.45,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 1
_x,_y=_fp(0.67,-1.1); dormer(b,_x,_y,6.45,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 2
b.chimney(-3.96-b.cx,1.37-b.cy,10.45)  # chimney 1 on ridge
# Independent review (tranche18, separate agent, did not sculpt): wrap hip porch token-sized vs photo; full columned porch added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.95,h=3.3,depth=2.4,ncols=6)

finish(b,EAVE,TOTAL,['Queen Anne vernacular 2st ell, steep gable+hip volume, shiplap/shingle, west facade, wrap hip porch, gabled dormers N+E, polygonal bay; photos facade+S/W','Queue footprint 173m2 height 6.7 floors 1 score 76.1 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 6.7')
