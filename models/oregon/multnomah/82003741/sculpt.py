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
 {'gersId':'e282d1c6-bb03-4762-96f9-1873d49e1015','version':2,
  'outline':[[-122.6896583,45.5287217],[-122.6896629,45.5288515],[-122.6898275,45.5288486],[-122.6898261,45.5288096],[-122.6898418,45.5288093],[-122.6898385,45.5287186],[-122.6896583,45.5287217]]},
]
footprints.use(FOOTPRINTS, name='Ayer-Shea House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='82003741'; AZ=320
# Ayer-Shea House, Portland — bespoke manual sculpt, tranche17
# Evidence read/viewed: Colonial Revival 1892 Whidden&Lewis, 2.5st square 42x41ft basement brick, south front Johnson terrace, weatherboards wide cornerboards, hipped composition roof dormer each facet pedimented street 6/6, elaborate cornice modillions, shutters, south pair semicircular bays, cylindrical Tuscan portico balustrade urns, tall brick chimneys flared. Photos south bays/portico/dormer
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.4, 0.38, 0.35),trim=(0.95, 0.93, 0.9),accent=(0.22, 0.24, 0.22))
EAVE=7.0; TOTAL=10.2; FRONT=5  # front edge outward normal [0.02, -1.0], L=14.1m
b.walls(EAVE,mat='wall')
hip_prism(b,0.65,0.22,13.20,12.94,EAVE,TOTAL,over=0.4,yaw=1.596,ridge_frac=0.45)
panels(b,0,4,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 0 L=14.4m floor0
panels(b,0,4,4.35,5.85,w=1.00,arch=False,door_at=None)  # edge 0 L=14.4m floor1
panels(b,1,4,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 1 L=12.8m floor0
panels(b,1,4,4.35,5.85,w=1.00,arch=False,door_at=None)  # edge 1 L=12.8m floor1
panels(b,2,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 2 L=4.3m floor0
panels(b,2,1,4.35,5.85,w=1.00,arch=False,door_at=None)  # edge 2 L=4.3m floor1
panels(b,4,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 4 L=10.0m floor0
panels(b,4,3,4.35,5.85,w=1.00,arch=False,door_at=None)  # edge 4 L=10.0m floor1
panels(b,5,3,0.85,2.35,w=1.00,arch=False,door_at=1)  # edge 5 L=14.1m floor0
panels(b,5,3,4.35,5.85,w=1.00,arch=False,door_at=None)  # edge 5 L=14.1m floor1
band(b,6.6,7.0,'trim',0.16)  # modillion cornice
a,c=b.edges()[FRONT]; n,L=b.outward(a,c)
for t in (0.2,0.8): prism(b,a[0]+(c[0]-a[0])*t+n[0]*0.8,a[1]+(c[1]-a[1])*t+n[1]*0.8,1.9,0,7.0,mat='wall',n=12)  # semicircular south bays
b.porch(FRONT,width_frac=0.28,h=3.6,depth=1.8)  # cylindrical portico approx
dormer(b,b.cx,b.cy-5.2,8.2,w=1.8,d=1.5,h=1.8,yaw=3.14)  # pedimented south dormer
b.chimney(-3,0,11.2); b.chimney(3,0,11.2)  # tall flared chimneys
# Independent review fix (tranche17): cylindrical Tuscan portico was a slab between the semicircular bays; added columned portico and pedimented dormer gablet.
porch_cols(b,FRONT,width_frac=0.3,h=3.6,depth=1.9,ncols=4); gablet(b,FRONT,t=0.5,w=2.0,h0=6.6,h=10.0)
finish(b,EAVE,TOTAL,['Colonial Revival 1892 Whidden&Lewis, 2.5st square 42x41ft basement brick, south front Johnson terrace, weatherboards wide cornerboards, hipped composition roof dormer each facet pedimented street 6/6, elaborate cornice modillions, shutters, south pair semicircular bays, cylindrical Tuscan portico balustrade urns, tall brick chimneys flared. Photos south bays/portico/dormer', 'Queue footprint 198m2 height 4.688527584075928 floors 2 score 76.6 front edge 5 extents 14.4x14.1m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
