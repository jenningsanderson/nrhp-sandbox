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
 {'gersId':'a2d2277a-1f46-4436-93d0-563f580cfffc','version':2,
  'outline':[[-122.6834847,45.522434],[-122.6834566,45.5224265],[-122.6833245,45.5223914],[-122.6832514,45.5225263],[-122.683693,45.5226437],[-122.6837256,45.5225836],[-122.6837654,45.52251],[-122.6835603,45.5224555],[-122.6835422,45.5224889],[-122.6834659,45.5224686],[-122.6834847,45.522434]]},
]
footprints.use(FOOTPRINTS, name="Whitney and Gray Building and Jake's Famous Crawfish Restaurant")
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='83002177'; AZ=99
# Whitney and Gray Building and Jake's Famous Crawfish Restaurant, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 4st cream-brick Commercial +1919 rear addition, east 3-bay A-B-A paired 6/1 sash, north 4-bay, galvanized-iron ornament/caps, metal cornice brick parapet, storefront Jake's sign canopy; photos historic + east facade
b=B(REF,wall=(0.76, 0.68, 0.55),roof=(0.36, 0.34, 0.32),trim=(0.88, 0.82, 0.7),accent=(0.25, 0.3, 0.28))
EAVE=15.0; TOTAL=16.0; FRONT=2
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.walls(TOTAL,EAVE,mat='wall'); b.flat_roof(TOTAL-0.25,mat='roof')  # indep review: parapet to TOTAL, roof seated below parapet (was hollow inset slab at EAVE)
panels(b,1,5,0.6,3.8,w=1.7,arch=False,door_at=None)  # edge 1 L=11.0m floor0
panels(b,1,5,5.2,7.6,w=1.0,arch=False,door_at=None)  # edge 1 L=11.0m floor1
panels(b,1,5,8.8,11.2,w=1.0,arch=False,door_at=None)  # edge 1 L=11.0m floor2
panels(b,1,5,12.4,14.6,w=1.0,arch=False,door_at=None)  # edge 1 L=11.0m floor3
panels(b,2,7,0.6,3.8,w=1.7,arch=False,door_at=3)  # edge 2 L=16.0m floor0
panels(b,2,7,5.2,7.6,w=1.0,arch=False,door_at=None)  # edge 2 L=16.0m floor1
panels(b,2,7,8.8,11.2,w=1.0,arch=False,door_at=None)  # edge 2 L=16.0m floor2
panels(b,2,7,12.4,14.6,w=1.0,arch=False,door_at=None)  # edge 2 L=16.0m floor3
panels(b,3,15,0.6,3.8,w=1.7,arch=False,door_at=None)  # edge 3 L=36.8m floor0
panels(b,3,15,5.2,7.6,w=1.0,arch=False,door_at=None)  # edge 3 L=36.8m floor1
panels(b,3,15,8.8,11.2,w=1.0,arch=False,door_at=None)  # edge 3 L=36.8m floor2
panels(b,3,15,12.4,14.6,w=1.0,arch=False,door_at=None)  # edge 3 L=36.8m floor3
panels(b,4,3,0.6,3.8,w=1.7,arch=False,door_at=None)  # edge 4 L=7.1m floor0
panels(b,4,3,5.2,7.6,w=1.0,arch=False,door_at=None)  # edge 4 L=7.1m floor1
panels(b,4,3,8.8,11.2,w=1.0,arch=False,door_at=None)  # edge 4 L=7.1m floor2
panels(b,4,3,12.4,14.6,w=1.0,arch=False,door_at=None)  # edge 4 L=7.1m floor3
panels(b,5,4,0.6,3.8,w=1.7,arch=False,door_at=None)  # edge 5 L=8.7m floor0
panels(b,5,4,5.2,7.6,w=1.0,arch=False,door_at=None)  # edge 5 L=8.7m floor1
panels(b,5,4,8.8,11.2,w=1.0,arch=False,door_at=None)  # edge 5 L=8.7m floor2
panels(b,5,4,12.4,14.6,w=1.0,arch=False,door_at=None)  # edge 5 L=8.7m floor3
panels(b,6,7,0.6,3.8,w=1.7,arch=False,door_at=None)  # edge 6 L=17.1m floor0
panels(b,6,7,5.2,7.6,w=1.0,arch=False,door_at=None)  # edge 6 L=17.1m floor1
panels(b,6,7,8.8,11.2,w=1.0,arch=False,door_at=None)  # edge 6 L=17.1m floor2
panels(b,6,7,12.4,14.6,w=1.0,arch=False,door_at=None)  # edge 6 L=17.1m floor3
panels(b,7,2,0.6,3.8,w=1.7,arch=False,door_at=None)  # edge 7 L=4.0m floor0
panels(b,7,2,5.2,7.6,w=1.0,arch=False,door_at=None)  # edge 7 L=4.0m floor1
panels(b,7,2,8.8,11.2,w=1.0,arch=False,door_at=None)  # edge 7 L=4.0m floor2
panels(b,7,2,12.4,14.6,w=1.0,arch=False,door_at=None)  # edge 7 L=4.0m floor3
panels(b,8,3,0.6,3.8,w=1.7,arch=False,door_at=None)  # edge 8 L=6.4m floor0
panels(b,8,3,5.2,7.6,w=1.0,arch=False,door_at=None)  # edge 8 L=6.4m floor1
panels(b,8,3,8.8,11.2,w=1.0,arch=False,door_at=None)  # edge 8 L=6.4m floor2
panels(b,8,3,12.4,14.6,w=1.0,arch=False,door_at=None)  # edge 8 L=6.4m floor3
panels(b,9,2,0.6,3.8,w=1.7,arch=False,door_at=None)  # edge 9 L=4.1m floor0
panels(b,9,2,5.2,7.6,w=1.0,arch=False,door_at=None)  # edge 9 L=4.1m floor1
panels(b,9,2,8.8,11.2,w=1.0,arch=False,door_at=None)  # edge 9 L=4.1m floor2
panels(b,9,2,12.4,14.6,w=1.0,arch=False,door_at=None)  # edge 9 L=4.1m floor3
band(b,14.6,15.4,'trim',0.3); band(b,4.1,4.5,'trim',0.18)
b.porch(FRONT,width_frac=0.85,h=4.0,depth=1.7)
a,c=b.edges()[3]; n,L=b.outward(a,c); b.box('accent',a[0]+(c[0]-a[0])*0.25+n[0]*1.2,a[1]+(c[1]-a[1])*0.25+n[1]*1.2,3.6,5.2,3.2,0.25,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))
# Independent review fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).
finish(b,EAVE,TOTAL,["Nomination: 4st cream-brick Commercial +1919 rear addition, east 3-bay A-B-A paired 6/1 sash, north 4-bay, galvanized-iron ornament/caps, metal cornice brick parapet, storefront Jake's sign canopy; photos historic + east facade", 'Queue footprint 548m2 height None floors 4 score 102.4 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
