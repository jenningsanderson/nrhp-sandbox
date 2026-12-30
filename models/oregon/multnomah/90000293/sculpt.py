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
 {'gersId':'86b40128-3a55-4e51-9d9b-b74a84340490','version':2,
  'outline':[[-122.698612,45.5244433],[-122.6985776,45.5244437],[-122.6985791,45.5245086],[-122.6986942,45.5245072],[-122.6986944,45.5245191],[-122.698898,45.5245167],[-122.6988933,45.5243208],[-122.698694,45.5243232],[-122.6986943,45.5243343],[-122.6985748,45.5243357],[-122.6985763,45.5243989],[-122.698611,45.5243985],[-122.698612,45.5244433]]},
]
footprints.use(FOOTPRINTS, name='Weist Apartments')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='90000293'; AZ=55
# Weist Apartments, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 3st Colonial Revival brick/stucco U/H-plan, east front, 2st triple Ionic column-cluster porches +3rd balcony, rusticated brick plinth, dentil cornice, shed dormer row; photos east front columns
b=B(REF,wall=(0.56, 0.36, 0.29),roof=(0.36, 0.34, 0.32),trim=(0.82, 0.76, 0.66),accent=(0.25, 0.3, 0.28))
EAVE=10.6; TOTAL=12.3; FRONT=11
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,0,1,1.0,3.0,w=1.1,arch=False,door_at=None)  # edge 0 L=2.7m floor0
panels(b,0,1,4.2,6.4,w=1.2,arch=False,door_at=None)  # edge 0 L=2.7m floor1
panels(b,0,1,7.6,9.8,w=1.1,arch=False,door_at=None)  # edge 0 L=2.7m floor2
panels(b,1,2,1.0,3.0,w=1.1,arch=False,door_at=None)  # edge 1 L=7.2m floor0
panels(b,1,2,4.2,6.4,w=1.2,arch=False,door_at=None)  # edge 1 L=7.2m floor1
panels(b,1,2,7.6,9.8,w=1.1,arch=False,door_at=None)  # edge 1 L=7.2m floor2
panels(b,2,3,1.0,3.0,w=1.1,arch=False,door_at=None)  # edge 2 L=9.0m floor0
panels(b,2,3,4.2,6.4,w=1.2,arch=False,door_at=None)  # edge 2 L=9.0m floor1
panels(b,2,3,7.6,9.8,w=1.1,arch=False,door_at=None)  # edge 2 L=9.0m floor2
panels(b,4,5,1.0,3.0,w=1.1,arch=False,door_at=None)  # edge 4 L=15.9m floor0
panels(b,4,5,4.2,6.4,w=1.2,arch=False,door_at=None)  # edge 4 L=15.9m floor1
panels(b,4,5,7.6,9.8,w=1.1,arch=False,door_at=None)  # edge 4 L=15.9m floor2
panels(b,5,7,1.0,3.0,w=1.1,arch=False,door_at=None)  # edge 5 L=21.7m floor0
panels(b,5,7,4.2,6.4,w=1.2,arch=False,door_at=None)  # edge 5 L=21.7m floor1
panels(b,5,7,7.6,9.8,w=1.1,arch=False,door_at=None)  # edge 5 L=21.7m floor2
panels(b,6,5,1.0,3.0,w=1.1,arch=False,door_at=None)  # edge 6 L=15.5m floor0
panels(b,6,5,4.2,6.4,w=1.2,arch=False,door_at=None)  # edge 6 L=15.5m floor1
panels(b,6,5,7.6,9.8,w=1.1,arch=False,door_at=None)  # edge 6 L=15.5m floor2
panels(b,8,3,1.0,3.0,w=1.1,arch=False,door_at=None)  # edge 8 L=9.3m floor0
panels(b,8,3,4.2,6.4,w=1.2,arch=False,door_at=None)  # edge 8 L=9.3m floor1
panels(b,8,3,7.6,9.8,w=1.1,arch=False,door_at=None)  # edge 8 L=9.3m floor2
panels(b,9,2,1.0,3.0,w=1.1,arch=False,door_at=None)  # edge 9 L=7.0m floor0
panels(b,9,2,4.2,6.4,w=1.2,arch=False,door_at=None)  # edge 9 L=7.0m floor1
panels(b,9,2,7.6,9.8,w=1.1,arch=False,door_at=None)  # edge 9 L=7.0m floor2
panels(b,10,1,1.0,3.0,w=1.1,arch=False,door_at=None)  # edge 10 L=2.7m floor0
panels(b,10,1,4.2,6.4,w=1.2,arch=False,door_at=None)  # edge 10 L=2.7m floor1
panels(b,10,1,7.6,9.8,w=1.1,arch=False,door_at=None)  # edge 10 L=2.7m floor2
panels(b,11,3,1.0,3.0,w=1.1,arch=False,door_at=1)  # edge 11 L=5.0m floor0
panels(b,11,3,4.2,6.4,w=1.2,arch=False,door_at=None)  # edge 11 L=5.0m floor1
panels(b,11,3,7.6,9.8,w=1.1,arch=False,door_at=None)  # edge 11 L=5.0m floor2
for e in (1,9,11): b.porch(e,width_frac=0.9,h=7.2,depth=2.0)
a,c=b.edges()[11]; n,L=b.outward(a,c)
for k in range(4):
 t=0.08+0.84*k/3; x=a[0]+(c[0]-a[0])*t+n[0]*1.85; y=a[1]+(c[1]-a[1])*t+n[1]*1.85; prism(b,x,y,0.44,0.6,7.2,mat='trim',n=10)
band(b,7.15,7.55,'trim',0.28); band(b,10.25,10.65,'trim',0.3)
for dx in (-6,0,6): dormer(b,b.cx+dx,b.cy+6.5,10.9,w=1.2,d=1.1,h=1.1,yaw=0)
# Independent review fix: hip slab floated over the U/H-plan; rebuilt footprint-following hip so dormer row and column porches read against the roof.
finish(b,EAVE,TOTAL,['Nomination: 3st Colonial Revival brick/stucco U/H-plan, east front, 2st triple Ionic column-cluster porches +3rd balcony, rusticated brick plinth, dentil cornice, shed dormer row; photos east front columns', 'Queue footprint 491m2 height None floors None score 100.0 front edge 11'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
