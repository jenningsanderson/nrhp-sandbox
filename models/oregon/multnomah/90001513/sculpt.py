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
 {'gersId':'97158be4-caac-42d9-8dd0-675a8f71bf62','version':2,
  'outline':[[-122.6435438,45.5392578],[-122.6436247,45.5392576],[-122.6436268,45.5395358],[-122.6436256,45.5397642],[-122.6440865,45.5397653],[-122.6440851,45.539205],[-122.64401,45.5392052],[-122.6440099,45.5391729],[-122.644051,45.5391728],[-122.6440506,45.5390933],[-122.6440026,45.5390935],[-122.6440025,45.5390621],[-122.6433546,45.5390639],[-122.6433553,45.5391902],[-122.6433894,45.5391901],[-122.6433898,45.539259],[-122.6434646,45.5392588],[-122.6434647,45.5392773],[-122.6435439,45.5392771],[-122.6435438,45.5392578]]},
]
footprints.use(FOOTPRINTS, name='Irvington Tennis Club')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='90001513'; AZ=35
# Irvington Tennis Club, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos 1912 Craftsman 2st painted shingles low hip/gable multipane double doors south
# HELD footprint 3183m2 includes courts/1957 addition vs historic 100x60ft
b=B(REF,wall=(0.38, 0.3, 0.24),roof=(0.3, 0.28, 0.25),trim=(0.85, 0.8, 0.7),accent=(0.25, 0.35, 0.3))
EAVE=6.2; TOTAL=8.6; FRONT=11  # front edge chosen by compass -90deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,2,1,2.7,w=1.1,arch=False,door_at=None)  # edge 0 L=6.3m floor0
panels(b,0,2,3.9,5.6,w=1.0,arch=False,door_at=None)  # edge 0 L=6.3m floor1
panels(b,1,8,1,2.7,w=1.1,arch=False,door_at=None)  # edge 1 L=30.8m floor0
panels(b,1,8,3.9,5.6,w=1.0,arch=False,door_at=None)  # edge 1 L=30.8m floor1
panels(b,2,6,1,2.7,w=1.1,arch=False,door_at=None)  # edge 2 L=25.2m floor0
panels(b,2,6,3.9,5.6,w=1.0,arch=False,door_at=None)  # edge 2 L=25.2m floor1
panels(b,3,9,1,2.7,w=1.1,arch=False,door_at=None)  # edge 3 L=35.9m floor0
panels(b,3,9,3.9,5.6,w=1.0,arch=False,door_at=None)  # edge 3 L=35.9m floor1
panels(b,4,15,1,2.7,w=1.1,arch=False,door_at=None)  # edge 4 L=61.9m floor0
panels(b,4,15,3.9,5.6,w=1.0,arch=False,door_at=None)  # edge 4 L=61.9m floor1
panels(b,5,1,1,2.7,w=1.1,arch=False,door_at=None)  # edge 5 L=5.9m floor0
panels(b,5,1,3.9,5.6,w=1.0,arch=False,door_at=None)  # edge 5 L=5.9m floor1
panels(b,6,1,1,2.7,w=1.1,arch=False,door_at=None)  # edge 6 L=3.6m floor0
panels(b,6,1,3.9,5.6,w=1.0,arch=False,door_at=None)  # edge 6 L=3.6m floor1
panels(b,7,1,1,2.7,w=1.1,arch=False,door_at=None)  # edge 7 L=3.2m floor0
panels(b,7,1,3.9,5.6,w=1.0,arch=False,door_at=None)  # edge 7 L=3.2m floor1
panels(b,8,2,1,2.7,w=1.1,arch=False,door_at=None)  # edge 8 L=8.8m floor0
panels(b,8,2,3.9,5.6,w=1.0,arch=False,door_at=None)  # edge 8 L=8.8m floor1
panels(b,9,1,1,2.7,w=1.1,arch=False,door_at=None)  # edge 9 L=3.7m floor0
panels(b,9,1,3.9,5.6,w=1.0,arch=False,door_at=None)  # edge 9 L=3.7m floor1
panels(b,10,1,1,2.7,w=1.1,arch=False,door_at=None)  # edge 10 L=3.5m floor0
panels(b,10,1,3.9,5.6,w=1.0,arch=False,door_at=None)  # edge 10 L=3.5m floor1
panels(b,11,13,1,2.7,w=1.1,arch=False,door_at=6)  # edge 11 L=50.5m floor0
panels(b,11,13,3.9,5.6,w=1.0,arch=False,door_at=None)  # edge 11 L=50.5m floor1
panels(b,12,3,1,2.7,w=1.1,arch=False,door_at=None)  # edge 12 L=14.0m floor0
panels(b,12,3,3.9,5.6,w=1.0,arch=False,door_at=None)  # edge 12 L=14.0m floor1
panels(b,14,2,1,2.7,w=1.1,arch=False,door_at=None)  # edge 14 L=7.6m floor0
panels(b,14,2,3.9,5.6,w=1.0,arch=False,door_at=None)  # edge 14 L=7.6m floor1
panels(b,15,1,1,2.7,w=1.1,arch=False,door_at=None)  # edge 15 L=5.8m floor0
panels(b,15,1,3.9,5.6,w=1.0,arch=False,door_at=None)  # edge 15 L=5.8m floor1
panels(b,17,2,1,2.7,w=1.1,arch=False,door_at=None)  # edge 17 L=6.2m floor0
panels(b,17,2,3.9,5.6,w=1.0,arch=False,door_at=None)  # edge 17 L=6.2m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.55,h=3.0,depth=2.0)
for _dx,_dy in [(-3, 0)]: b.box('accent',b.cx+_dx,b.cy+_dy,TOTAL-1.8,TOTAL+0.7,0.85,0.85)
finish(b,EAVE,TOTAL,['Nomination+photos 1912 Craftsman 2st painted shingles low hip/gable multipane double doors south', 'Queue footprint 3183m2 height 10.7 floors 2 score 104.1 front edge 11'],['HELD footprint 3183m2 includes courts/1957 addition vs historic 100x60ft', 'Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='HELD footprint 3183m2 includes courts/1957 addition vs historic 100x60ft',mismatch='HELD footprint 3183m2 includes courts/1957 addition vs historic 100x60ft',az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
