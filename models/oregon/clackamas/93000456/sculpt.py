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
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='93000456'; AZ=155
# Vaughan, William Hatchette, House, Molalla — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 2.5st Italianate L-plan 38x32ft +1st rear wing, weatherboard, gabled boxed eaves, ornate 1-bay porch+balcony, polygonal bays flanking, paired chimneys; photos front NE + NW
b=B(REF,wall=(0.52, 0.5, 0.46),roof=(0.38, 0.36, 0.34),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.3, 0.28))
EAVE=6.6; TOTAL=9.0; FRONT=0
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,5,1,2.9,w=1.2,arch=False,door_at=2)  # edge 0 L=12.8m floor0
panels(b,0,5,4.0,5.9,w=1.1,arch=False,door_at=None)  # edge 0 L=12.8m floor1
panels(b,1,6,1,2.9,w=1.2,arch=False,door_at=None)  # edge 1 L=21.4m floor0
panels(b,1,6,4.0,5.9,w=1.1,arch=False,door_at=None)  # edge 1 L=21.4m floor1
panels(b,2,7,1,2.9,w=1.2,arch=False,door_at=None)  # edge 2 L=24.7m floor0
panels(b,2,7,4.0,5.9,w=1.1,arch=False,door_at=None)  # edge 2 L=24.7m floor1
panels(b,3,3,1,2.9,w=1.2,arch=False,door_at=None)  # edge 3 L=10.5m floor0
panels(b,3,3,4.0,5.9,w=1.1,arch=False,door_at=None)  # edge 3 L=10.5m floor1
panels(b,4,3,1,2.9,w=1.2,arch=False,door_at=None)  # edge 4 L=11.9m floor0
panels(b,4,3,4.0,5.9,w=1.1,arch=False,door_at=None)  # edge 4 L=11.9m floor1
panels(b,5,3,1,2.9,w=1.2,arch=False,door_at=None)  # edge 5 L=11.0m floor0
panels(b,5,3,4.0,5.9,w=1.1,arch=False,door_at=None)  # edge 5 L=11.0m floor1
b.porch(FRONT,width_frac=0.24,h=3.3,depth=1.7)
band(b,3.35,3.65,'trim',0.18)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c)
for t in (0.18,0.82):
 x=a[0]+(c[0]-a[0])*t+n[0]*0.5; y=a[1]+(c[1]-a[1])*t+n[1]*0.5; prism(b,x,y,1.35,0,3.3,mat='trim',n=6)
b.chimney(2,3,9.6); b.chimney(-3,-2,9.6)
# Independent review fix: gabled Italianate roof was a mis-yawed hip slab overshooting the merged footprint; rebuilt footprint-following gable. Still held for rematch.
finish(b,EAVE,TOTAL,['Nomination: 2.5st Italianate L-plan 38x32ft +1st rear wing, weatherboard, gabled boxed eaves, ornate 1-bay porch+balcony, polygonal bays flanking, paired chimneys; photos front NE + NW', 'Queue footprint 401m2 height 4.781402587890625 floors None score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 401m2/25x32m oversize vs 38x32ft house +30x24 rear wing +30x24 garage (247m2 total); merges extra mass, needs rematch',mismatch='footprint-oversize-merged',az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
