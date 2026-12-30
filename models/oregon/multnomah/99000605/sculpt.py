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
 {'gersId':'8430ea6d-96f7-4547-9dc4-bab00aa8f271','version':1,
  'outline':[[-122.5992412,45.5149736],[-122.5992387,45.5150648],[-122.5993323,45.515066],[-122.5993347,45.5149748],[-122.5993626,45.5149746],[-122.5993659,45.5148588],[-122.5993575,45.5148582],[-122.5993592,45.5148277],[-122.5992909,45.5148275],[-122.5992889,45.514855],[-122.5992135,45.5148541],[-122.5992111,45.5149287],[-122.5992279,45.514929],[-122.5992272,45.5149731],[-122.5992412,45.5149736]]},
]
footprints.use(FOOTPRINTS, name='Holden, William B., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='99000605'; AZ=95
# Holden, William B., House, Portland — bespoke manual sculpt, tranche17
# Evidence read/viewed: Tudor Revival 1929, large 1.5st asymmetrical, brick 1st/cedar batten-beveled 2nd, multi-gabled steep composition roof intersecting projecting gables, red brick fluted chimney central, east main entry shed porch timber, oculus, stone 3-part banded window dormer, garage secondary gable. Photos south/east steep gables oculus
b=B(REF,wall=(0.58, 0.4, 0.32),roof=(0.34, 0.32, 0.3),trim=(0.78, 0.72, 0.62),accent=(0.25, 0.3, 0.28))
EAVE=5.0; TOTAL=9.4; FRONT=0  # front edge outward normal [1.0, -0.02], L=10.1m
b.walls(EAVE,mat='wall')
gable_prism(b,-0.06,1.85,24.28,10.96,EAVE,TOTAL,axis='x',over=0.4,yaw=-1.591)  # ridge yaw -91deg, footprint extents 24.3x11.0m
panels(b,0,3,0.85,2.35,w=1.00,arch=False,door_at=1)  # edge 0 L=10.1m floor0
panels(b,0,3,3.35,4.65,w=1.00,arch=False,door_at=None)  # edge 0 L=10.1m floor1
panels(b,1,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 1 L=7.3m floor0
panels(b,1,2,3.35,4.65,w=1.00,arch=False,door_at=None)  # edge 1 L=7.3m floor1
panels(b,2,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 2 L=10.1m floor0
panels(b,2,3,3.35,4.65,w=1.00,arch=False,door_at=None)  # edge 2 L=10.1m floor1
panels(b,4,4,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 4 L=12.8m floor0
panels(b,4,4,3.35,4.65,w=1.00,arch=False,door_at=None)  # edge 4 L=12.8m floor1
panels(b,6,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 6 L=3.4m floor0
panels(b,6,1,3.35,4.65,w=1.00,arch=False,door_at=None)  # edge 6 L=3.4m floor1
panels(b,7,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 7 L=5.3m floor0
panels(b,7,2,3.35,4.65,w=1.00,arch=False,door_at=None)  # edge 7 L=5.3m floor1
panels(b,8,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 8 L=3.0m floor0
panels(b,8,1,3.35,4.65,w=1.00,arch=False,door_at=None)  # edge 8 L=3.0m floor1
panels(b,9,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 9 L=5.9m floor0
panels(b,9,2,3.35,4.65,w=1.00,arch=False,door_at=None)  # edge 9 L=5.9m floor1
panels(b,10,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 10 L=8.2m floor0
panels(b,10,2,3.35,4.65,w=1.00,arch=False,door_at=None)  # edge 10 L=8.2m floor1
panels(b,12,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 12 L=4.9m floor0
panels(b,12,1,3.35,4.65,w=1.00,arch=False,door_at=None)  # edge 12 L=4.9m floor1
band(b,2.9,3.15,'trim',0.10)  # brick/beveled siding break
b.porch(FRONT,width_frac=0.24,h=2.8,depth=1.6)  # shed entry porch
b.chimney(0,0,10.4)  # central red brick chimney
dormer(b,b.cx+3.8,b.cy+2.0,5.6,w=2.0,d=1.5,h=1.8,yaw=-1.57)  # projecting gable dormer
# Independent review fix (tranche17): single gable missed the intersecting projecting gables, oculus and brick first story; added cross-gablet, oculus and brick base band.
gablet(b,FRONT,t=0.5,w=3.4,h0=3.6,h=9.0); band2(b,0.0,2.9,'accent',0.07); a,c=b.edges()[FRONT]; n,L=b.outward(a,c); b.box('glass',(a[0]+c[0])/2+n[0]*0.25,(a[1]+c[1])/2+n[1]*0.25,6.4,7.3,0.9,0.15,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))
finish(b,EAVE,TOTAL,['Tudor Revival 1929, large 1.5st asymmetrical, brick 1st/cedar batten-beveled 2nd, multi-gabled steep composition roof intersecting projecting gables, red brick fluted chimney central, east main entry shed porch timber, oculus, stone 3-part banded window dormer, garage secondary gable. Photos south/east steep gables oculus', 'Queue footprint 242m2 height 8.9 floors 2 score 77.2 front edge 0 extents 24.3x11.0m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
