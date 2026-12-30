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
 {'gersId':'c54567f9-2bad-4bee-80f7-6e11f4990468','version':2,
  'outline':[[-122.609507,42.1257148],[-122.6096074,42.1256616],[-122.6095215,42.1255723],[-122.6094153,42.1256285],[-122.6093945,42.1256069],[-122.6093247,42.1256438],[-122.6094489,42.1257727],[-122.6095243,42.1257327],[-122.609507,42.1257148]]},
]
footprints.use(FOOTPRINTS, name='Mountain House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='03001479'; AZ=35
# Mountain House, Ashland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 1852 1.5st saltbox/gabled weatherboard +1887 2st front volume 38x24ft, full-width 8ft porch wraps E, brown asphalt shingle, square 6-light upper windows; photo front porch
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.42, 0.34, 0.26),trim=(0.95, 0.93, 0.88),accent=(0.5, 0.4, 0.3))
EAVE=6.4; TOTAL=8.8; FRONT=5  # front edge compass 54deg L=17.6m vs nomination/photo front 0deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=10.2m floor0
panels(b,0,3,4.10,5.75,w=1.05,arch=False,door_at=None)  # edge 0 L=10.2m floor1
panels(b,1,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=12.2m floor0
panels(b,1,4,4.10,5.75,w=1.05,arch=False,door_at=None)  # edge 1 L=12.2m floor1
panels(b,2,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=10.7m floor0
panels(b,2,3,4.10,5.75,w=1.05,arch=False,door_at=None)  # edge 2 L=10.7m floor1
panels(b,3,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=2.9m floor0
panels(b,3,1,4.10,5.75,w=1.05,arch=False,door_at=None)  # edge 3 L=2.9m floor1
panels(b,4,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=7.1m floor0
panels(b,4,2,4.10,5.75,w=1.05,arch=False,door_at=None)  # edge 4 L=7.1m floor1
panels(b,5,5,0.90,2.55,w=1.05,arch=False,door_at=2)  # edge 5 L=17.6m floor0
panels(b,5,5,4.10,5.75,w=1.05,arch=False,door_at=None)  # edge 5 L=17.6m floor1
panels(b,6,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 6 L=7.6m floor0
panels(b,6,2,4.10,5.75,w=1.05,arch=False,door_at=None)  # edge 6 L=7.6m floor1
panels(b,7,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 7 L=2.4m floor0
panels(b,7,1,4.10,5.75,w=1.05,arch=False,door_at=None)  # edge 7 L=2.4m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.porch(FRONT,width_frac=0.88,h=3.2,depth=2.4)
band(b,3.2,3.55,'trim',0.06)
b.chimney(x=3.3,y=0,h=9.25)
# Independent review (separate agent, tranche7): full-width front porch w/ posts (photo) on 1887 volume
porch_cols(b,FRONT,0.92,3.0,2.4,6,rail=False)
band2(b,3.1,3.35,'trim',0.16)
finish(b,EAVE,TOTAL,['1852 1.5st saltbox/gabled weatherboard +1887 2st front volume 38x24ft, full-width 8ft porch wraps E, brown asphalt shingle, square 6-light upper windows; photo front porch','Queue footprint 257m2 height 6.241427898406982 floors None score 120.0 front edge 5'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
