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
 {'gersId':'d79fa79b-1d3e-4e8b-8e8d-684acb11f04b','version':1,
  'outline':[[-122.5973424,45.5207676],[-122.5973251,45.5209151],[-122.597418,45.52092],[-122.5974215,45.5208932],[-122.5975202,45.5208997],[-122.5975338,45.5207779],[-122.5973424,45.5207676]]},
]
footprints.use(FOOTPRINTS, name='Jacobs-Wilson House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='81000516'; AZ=45
# Jacobs-Wilson House, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Swiss Chalet 2.5st stone foundation/chimneys, broad overhang gable east front, shed dormers N+S, projecting porches, slant bay south, casements; photos W/N
# Footprint rooted: queue area 224m2 height 10.6 floors 2 score 75.4 front edge 0 (normal 0deg) GERS d79fa79b-1d3e-4e8b-8e8d-684acb11f04b
b=B(REF,wall=(0.48, 0.4, 0.32),roof=(0.25, 0.23, 0.22),trim=(0.65, 0.58, 0.48),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.2; TOTAL=9.6; FRONT=0
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,-1.17,-0.24,14.42,15.80,EAVE,TOTAL,axis='x',over=0.38,yaw=-0.083)  # gable ridge -5deg
panels(b,0,5,0.85,2.55,w=1.05,arch=False,door_at=2,doors=None)  # edge 0 L=16.4m floor0
panels(b,0,5,3.95,5.65,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=16.4m floor1
panels(b,1,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=7.3m floor0
panels(b,1,2,3.95,5.65,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=7.3m floor1
panels(b,2,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=3.0m floor0
panels(b,2,1,3.95,5.65,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=3.0m floor1
panels(b,3,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=7.7m floor0
panels(b,3,2,3.95,5.65,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=7.7m floor1
panels(b,4,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=13.5m floor0
panels(b,4,4,3.95,5.65,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=13.5m floor1
panels(b,5,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=15.0m floor0
panels(b,5,4,3.95,5.65,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=15.0m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.5,0.65); b.box('trim',_x,_y,3.22,3.44,min(L*0.55,6.0),1.3,yaw=fyaw)  # balcony slab
_x,_y=_fp(0.5,1.25); b.box('accent',_x,_y,3.44,4.27,min(L*0.55,6.0),0.09,yaw=fyaw)  # balcony rail
_x,_y=_fp(0.5,-1.6); b.box('wall',_x,_y,6.35,7.55,min(L*0.62,8.0),1.7,yaw=fyaw)  # long shed/hip dormer
_x,_y=_fp(0.5,-0.68); b.box('glass',_x,_y,6.65,7.30,min(L*0.54,7.0),0.16,yaw=fyaw)
_x,_y=_fp(0.5,-1.6); b.box('roof',_x,_y,7.55,7.78,min(L*0.68,8.6),2.1,yaw=fyaw)
b.chimney(-1.52-b.cx,-4.44-b.cy,10.45)  # chimney 1 on ridge
b.chimney(-0.82-b.cx,3.95-b.cy,10.45)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): projecting porches and stone base weak; deep columned porch + stone base band added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.7,h=3.45,depth=2.65,ncols=6); band2(b,0,1.0,'stone',0.18)

finish(b,EAVE,TOTAL,['Swiss Chalet 2.5st stone foundation/chimneys, broad overhang gable east front, shed dormers N+S, projecting porches, slant bay south, casements; photos W/N','Queue footprint 224m2 height 10.6 floors 2 score 75.4 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 10.6')
