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
 {'gersId':'c122f364-9c6a-423f-80c5-d1d4d829327b','version':2,
  'outline':[[-122.6926097,45.5108709],[-122.6925824,45.5109213],[-122.6926288,45.5109331],[-122.6926379,45.5109163],[-122.6926646,45.5109227],[-122.6926931,45.5108683],[-122.6926355,45.5108537],[-122.6925759,45.5108265],[-122.6925901,45.5107978],[-122.6925836,45.5107725],[-122.6925512,45.5107643],[-122.692552,45.5107476],[-122.6925713,45.5107071],[-122.6924884,45.5106862],[-122.6924249,45.5108098],[-122.6924826,45.5108243],[-122.692469,45.5108696],[-122.6924802,45.5109066],[-122.6925111,45.5109148],[-122.6925413,45.5109045],[-122.6925647,45.510859],[-122.6926097,45.5108709]]},
]
footprints.use(FOOTPRINTS, name='Seitz, Maurice, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='90001515'; AZ=85
# Seitz, Maurice, House, Portland — bespoke manual sculpt, tranche17
# Evidence read/viewed: Tudor 1925, rectangular front/side wings 2.5st, hipped-gable roof swept eaves wood shingles, stucco 1st/shingles 2nd, half-timbering, eyebrow dormer front stair window, west main facade series volumes, Tudor arch recessed porch, stucco chimney south of entrance, projecting arched leaded window north of door, garage/breezeway later north. Photos west front steep roofs/chimney, north/east wings
b=B(REF,wall=(0.8, 0.74, 0.64),roof=(0.45, 0.38, 0.3),trim=(0.42, 0.32, 0.24),accent=(0.25, 0.3, 0.28))
EAVE=6.4; TOTAL=10.2; FRONT=4  # front edge outward normal [-0.94, 0.35], L=6.4m
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=True)  # indep review: footprint-following hip
panels(b,0,2,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 0 L=6.0m floor0
panels(b,0,2,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 0 L=6.0m floor1
panels(b,1,1,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 1 L=3.8m floor0
panels(b,1,1,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 1 L=3.8m floor1
panels(b,4,2,0.85,2.35,w=1.00,arch=True,door_at=1)  # edge 4 L=6.4m floor0
panels(b,4,2,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 4 L=6.4m floor1
panels(b,5,1,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 5 L=4.8m floor0
panels(b,5,1,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 5 L=4.8m floor1
panels(b,6,2,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 6 L=5.5m floor0
panels(b,6,2,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 6 L=5.5m floor1
panels(b,7,1,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 7 L=3.4m floor0
panels(b,7,1,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 7 L=3.4m floor1
panels(b,8,1,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 8 L=2.8m floor0
panels(b,8,1,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 8 L=2.8m floor1
panels(b,9,1,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 9 L=2.7m floor0
panels(b,9,1,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 9 L=2.7m floor1
panels(b,11,1,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 11 L=4.7m floor0
panels(b,11,1,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 11 L=4.7m floor1
panels(b,12,2,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 12 L=6.9m floor0
panels(b,12,2,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 12 L=6.9m floor1
panels(b,13,4,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 13 L=14.5m floor0
panels(b,13,4,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 13 L=14.5m floor1
panels(b,14,1,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 14 L=4.8m floor0
panels(b,14,1,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 14 L=4.8m floor1
panels(b,15,2,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 15 L=5.1m floor0
panels(b,15,2,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 15 L=5.1m floor1
panels(b,16,1,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 16 L=4.2m floor0
panels(b,16,1,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 16 L=4.2m floor1
panels(b,17,1,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 17 L=2.6m floor0
panels(b,17,1,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 17 L=2.6m floor1
panels(b,18,1,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 18 L=2.6m floor0
panels(b,18,1,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 18 L=2.6m floor1
panels(b,19,2,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 19 L=5.4m floor0
panels(b,19,2,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 19 L=5.4m floor1
panels(b,20,1,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 20 L=3.7m floor0
panels(b,20,1,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 20 L=3.7m floor1
band(b,3.3,3.55,'trim',0.10)  # stucco/shingle + half-timber band
b.porch(FRONT,width_frac=0.22,h=3.0,depth=1.6)  # recessed Tudor porch
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); x=a[0]+(c[0]-a[0])*0.68+n[0]*0.5; y=a[1]+(c[1]-a[1])*0.68+n[1]*0.5; b.box('wall',x,y,0,10.8,1.2,1.0,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))  # stucco chimney
dormer(b,b.cx-4.0,b.cy+1.0,7.2,w=1.7,d=1.3,h=1.3,yaw=1.57)  # eyebrow/gable dormer approx
# Independent review fix (tranche17): hip prism over the full 20x19m bounding box read as a flat slab overshooting the wings; rebuilt footprint-following hip and added Tudor-arch recessed porch.
arch_front(b,FRONT,t=0.5,w=2.6,h0=0.2,h1=5.6); gablet(b,FRONT,t=0.82,w=2.0,h0=4.8,h=8.8)
finish(b,EAVE,TOTAL,['Tudor 1925, rectangular front/side wings 2.5st, hipped-gable roof swept eaves wood shingles, stucco 1st/shingles 2nd, half-timbering, eyebrow dormer front stair window, west main facade series volumes, Tudor arch recessed porch, stucco chimney south of entrance, projecting arched leaded window north of door, garage/breezeway later north. Photos west front steep roofs/chimney, north/east wings', 'Queue footprint 252m2 height 4.5186357498168945 floors 2 score 77.3 front edge 4 extents 20.4x19.2m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
