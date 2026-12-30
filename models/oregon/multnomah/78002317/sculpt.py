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
 {'gersId':'7671b557-ce15-4b99-8523-2da0da3d9948','version':2,
  'outline':[[-122.6792823,45.4968125],[-122.6792016,45.4968128],[-122.6792023,45.4969016],[-122.6794,45.4969008],[-122.6793994,45.4968214],[-122.6793442,45.4968216],[-122.679344,45.496794],[-122.6792821,45.4967942],[-122.6792823,45.4968125]]},
]
footprints.use(FOOTPRINTS, name='Holt-Saylor-Liberto House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='78002317'; AZ=45
# Holt-Saylor-Liberto House, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Queen Anne frame 2st+attic, Italian tin-tile roof, east street facade, full-width porch Doric columns, balcony over porch, paired tall windows, gable attic windows; photos W/E+N
# Footprint rooted: queue area 158m2 height 5.666220664978027 floors None score 75.5 front edge 1 (normal 0deg) GERS 7671b557-ce15-4b99-8523-2da0da3d9948
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.45, 0.4, 0.36),trim=(0.4, 0.34, 0.28),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.8; TOTAL=9.8; FRONT=1
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,0.27,1.94,14.81,11.36,EAVE,TOTAL,axis='x',over=0.38,yaw=0.006)  # gable ridge 0deg
panels(b,0,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=6.3m floor0
panels(b,0,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=6.3m floor1
panels(b,1,3,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 1 L=9.8m floor0
panels(b,1,3,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=9.8m floor1
panels(b,2,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=15.4m floor0
panels(b,2,4,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=15.4m floor1
panels(b,3,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=8.8m floor0
panels(b,3,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=8.8m floor1
panels(b,4,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=4.3m floor0
panels(b,4,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=4.3m floor1
panels(b,5,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=3.1m floor0
panels(b,5,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=3.1m floor1
panels(b,6,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=4.8m floor0
panels(b,6,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=4.8m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.5,0.65); b.box('trim',_x,_y,3.54,3.76,min(L*0.55,6.0),1.3,yaw=fyaw)  # balcony slab
_x,_y=_fp(0.5,1.25); b.box('accent',_x,_y,3.76,4.59,min(L*0.55,6.0),0.09,yaw=fyaw)  # balcony rail
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.45,0,6.80,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,1.05,3.06,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,3.94,5.90,1.0,0.18,yaw=fyaw)
# Independent review (tranche18, separate agent, did not sculpt): full-width porch and balcony over it missing; two-tier columned porch/balcony added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.96,h=3.3,depth=2.4,ncols=6); porch_cols(b,FRONT,width_frac=0.96,h=6.25,depth=1.65,ncols=6)

finish(b,EAVE,TOTAL,['Queen Anne frame 2st+attic, Italian tin-tile roof, east street facade, full-width porch Doric columns, balcony over porch, paired tall windows, gable attic windows; photos W/E+N','Queue footprint 158m2 height 5.666220664978027 floors None score 75.5 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 5.666220664978027')
