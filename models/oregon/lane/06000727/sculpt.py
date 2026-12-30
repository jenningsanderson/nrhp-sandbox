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
 {'gersId':'4c22d2b4-4626-44a4-9e32-24f8b83b50eb','version':2,
  'outline':[[-123.088763,44.0458906],[-123.088915,44.0458901],[-123.0889133,44.045621],[-123.0887613,44.0456215],[-123.088763,44.0458906]]},
]
footprints.use(FOOTPRINTS, name='Wilder Apartments')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='06000727'; AZ=30
# Wilder Apartments, Eugene — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 3st red-brick apartments rectangular, south rounded-arch cream-brick entrance, cream stringcourses/lintels, steel casements, bracketed cornice truncated-hip parapet tile-look coping, flat roof; photos south+east, south+west
b=B(REF,wall=(0.56, 0.34, 0.28),roof=(0.36, 0.34, 0.32),trim=(0.86, 0.8, 0.68),accent=(0.25, 0.3, 0.28))
EAVE=10.0; TOTAL=10.8; FRONT=2
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.walls(TOTAL,EAVE,mat='wall'); b.flat_roof(TOTAL-0.25,mat='roof')  # indep review: parapet to TOTAL, roof seated below parapet (was hollow inset slab at EAVE)
panels(b,0,4,1,2.9,w=1.1,arch=False,door_at=None)  # edge 0 L=12.2m floor0
panels(b,0,4,4.2,6.2,w=1.1,arch=False,door_at=None)  # edge 0 L=12.2m floor1
panels(b,0,4,7.4,9.4,w=1.1,arch=False,door_at=None)  # edge 0 L=12.2m floor2
panels(b,1,9,1,2.9,w=1.1,arch=False,door_at=None)  # edge 1 L=29.7m floor0
panels(b,1,9,4.2,6.2,w=1.1,arch=False,door_at=None)  # edge 1 L=29.7m floor1
panels(b,1,9,7.4,9.4,w=1.1,arch=False,door_at=None)  # edge 1 L=29.7m floor2
panels(b,2,4,1,2.9,w=1.1,arch=False,door_at=2)  # edge 2 L=12.2m floor0
panels(b,2,4,4.2,6.2,w=1.1,arch=False,door_at=None)  # edge 2 L=12.2m floor1
panels(b,2,4,7.4,9.4,w=1.1,arch=False,door_at=None)  # edge 2 L=12.2m floor2
panels(b,3,9,1,2.9,w=1.1,arch=False,door_at=None)  # edge 3 L=29.7m floor0
panels(b,3,9,4.2,6.2,w=1.1,arch=False,door_at=None)  # edge 3 L=29.7m floor1
panels(b,3,9,7.4,9.4,w=1.1,arch=False,door_at=None)  # edge 3 L=29.7m floor2
for z in (3.25,6.55,9.75): band(b,z,z+0.32,'trim',0.14)
b.porch(FRONT,width_frac=0.3,h=3.6,depth=1.3)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); prism(b,(a[0]+c[0])/2+n[0]*0.35,(a[1]+c[1])/2+n[1]*0.35,1.15,3.4,4.6,mat='trim',n=12)
# Independent review fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).
finish(b,EAVE,TOTAL,['Nomination: 3st red-brick apartments rectangular, south rounded-arch cream-brick entrance, cream stringcourses/lintels, steel casements, bracketed cornice truncated-hip parapet tile-look coping, flat roof; photos south+east, south+west', 'Queue footprint 364m2 height 7.128854274749756 floors None score 117.6 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
