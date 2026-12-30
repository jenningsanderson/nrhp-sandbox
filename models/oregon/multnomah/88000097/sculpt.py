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
 {'gersId':'28b6a237-b3e7-4647-8b7e-c51e861e1344','version':1,
  'outline':[[-122.6895354,45.5265004],[-122.6895264,45.5265007],[-122.6895285,45.5265369],[-122.6895224,45.5265371],[-122.6895227,45.5265422],[-122.689514,45.5265521],[-122.689518,45.5265699],[-122.6895287,45.526577],[-122.6895299,45.5266139],[-122.6897397,45.5266106],[-122.6897393,45.5265962],[-122.6897556,45.5265959],[-122.6897543,45.5265528],[-122.6897262,45.5265532],[-122.6897248,45.5265109],[-122.6896913,45.5265114],[-122.6896908,45.5264972],[-122.689575,45.526499],[-122.6895659,45.5264924],[-122.6895455,45.5264929],[-122.6895354,45.5265004]]},
]
footprints.use(FOOTPRINTS, name='Landenberger, C. A., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='88000097'; AZ=320
# Landenberger, C. A., House, Portland — bespoke manual sculpt, tranche17
# Evidence read/viewed: Queen Anne 1896, 2.5st frame ashlar base, asymmetrical volumes east high gable polygonal bays paired above, west bellcast gable recessed porch, tertiary 1.5st gable wing, rusticated ashlar base clapboard ground shingle 2nd/gables sawtooth tiers, south front Glisan east bay stained transom balustrade pair windows attic narrow openings bracketed eaves. Photos south/east gables bay stone base shingle upper
b=B(REF,wall=(0.76, 0.68, 0.56),roof=(0.38, 0.35, 0.32),trim=(0.93, 0.89, 0.81),accent=(0.52, 0.44, 0.36))
EAVE=6.8; TOTAL=10.8; FRONT=16  # front edge outward normal [0.02, -1.0], L=9.0m
b.walls(1.2,mat='stone')  # raised basement/foundation band per nomination/photo
b.walls(EAVE,mat='wall')
gable_prism(b,-2.03,1.29,14.99,10.69,EAVE,TOTAL,axis='x',over=0.4,yaw=-3.119)  # ridge yaw -179deg, footprint extents 18.7x13.4m
panels(b,1,1,2.05,3.85,w=1.00,arch=False,door_at=None)  # edge 1 L=4.0m floor0
panels(b,1,1,5.55,7.35,w=1.00,arch=False,door_at=None)  # edge 1 L=4.0m floor1
panels(b,7,1,2.05,3.85,w=1.00,arch=False,door_at=None)  # edge 7 L=4.1m floor0
panels(b,7,1,5.55,7.35,w=1.00,arch=False,door_at=None)  # edge 7 L=4.1m floor1
panels(b,8,5,2.05,3.85,w=1.00,arch=False,door_at=None)  # edge 8 L=16.4m floor0
panels(b,8,5,5.55,7.35,w=1.00,arch=False,door_at=None)  # edge 8 L=16.4m floor1
panels(b,11,1,2.05,3.85,w=1.00,arch=False,door_at=None)  # edge 11 L=4.8m floor0
panels(b,11,1,5.55,7.35,w=1.00,arch=False,door_at=None)  # edge 11 L=4.8m floor1
panels(b,13,1,2.05,3.85,w=1.00,arch=False,door_at=None)  # edge 13 L=4.7m floor0
panels(b,13,1,5.55,7.35,w=1.00,arch=False,door_at=None)  # edge 13 L=4.7m floor1
panels(b,14,1,2.05,3.85,w=1.00,arch=False,door_at=None)  # edge 14 L=2.6m floor0
panels(b,14,1,5.55,7.35,w=1.00,arch=False,door_at=None)  # edge 14 L=2.6m floor1
panels(b,16,3,2.05,3.85,w=1.00,arch=False,door_at=1)  # edge 16 L=9.0m floor0
panels(b,16,3,5.55,7.35,w=1.00,arch=False,door_at=None)  # edge 16 L=9.0m floor1
band(b,3.5,6.8,'accent',0.06)  # shingle second floor/gable cladding approx
b.porch(FRONT,width_frac=0.36,h=3.6,depth=2.0)  # recessed south porch
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); prism(b,a[0]+(c[0]-a[0])*0.80+n[0]*0.8,a[1]+(c[1]-a[1])*0.80+n[1]*0.8,1.9,0,6.6,mat='wall',n=6)  # east polygonal bay
b.chimney(3,2,11.6)
# Independent review fix (tranche17): east high gable/polygonal bays and recessed porch read as one gable slab; added gablet, columned porch and ashlar base band.
gablet(b,FRONT,t=0.8,w=3.2,h0=6.2,h=10.6); porch_cols(b,FRONT,width_frac=0.36,h=3.6,depth=2.0,ncols=3); band2(b,0.0,1.2,'stone',0.10)
finish(b,EAVE,TOTAL,['Queen Anne 1896, 2.5st frame ashlar base, asymmetrical volumes east high gable polygonal bays paired above, west bellcast gable recessed porch, tertiary 1.5st gable wing, rusticated ashlar base clapboard ground shingle 2nd/gables sawtooth tiers, south front Glisan east bay stained transom balustrade pair windows attic narrow openings bracketed eaves. Photos south/east gables bay stone base shingle upper', 'Queue footprint Nonem2 height None floors 2 score 76.4 front edge 16 extents 18.7x13.4m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
