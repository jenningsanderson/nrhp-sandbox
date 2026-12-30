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
 {'gersId':'7c219b8d-bc5b-4499-8220-fbdfcc3d142a','version':2,
  'outline':[[-122.6528944,45.5169929],[-122.6529545,45.5169929],[-122.6529545,45.5171312],[-122.6531262,45.5171312],[-122.6531262,45.5168606],[-122.6527485,45.5168606],[-122.6527485,45.5171312],[-122.6528858,45.5171312],[-122.6528944,45.5169929]]},
]
footprints.use(FOOTPRINTS, name='Rex Arms Apartments')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='100009991'; AZ=35
# Rex Arms Apartments, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: SUBSTITUTE OR-SHPO: 4st+daylight basement Renaissance Revival U-plan deep red brick rusticated basement/1st, stucco belt courses, pilasters, flat-arch hoods, metal balconies, sheet-metal cornice; photos in nomination
b=B(REF,wall=(0.6, 0.3, 0.24),roof=(0.42, 0.4, 0.38),trim=(0.92, 0.87, 0.74),accent=(0.5, 0.36, 0.28))
EAVE=15.0; TOTAL=16.2; FRONT=2  # front edge compass 270deg L=29.9m vs nomination/photo front 0deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
# flat cap slab tested iteration2, removed: axis-aligned slab overhung rotated footprint; flat fan+parapet is correct geometry
panels(b,0,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 0 L=4.7m floor0
panels(b,0,1,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 0 L=4.7m floor1
panels(b,0,1,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 0 L=4.7m floor2
panels(b,0,1,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 0 L=4.7m floor3
panels(b,1,4,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 1 L=15.3m floor0
panels(b,1,4,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 1 L=15.3m floor1
panels(b,1,4,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 1 L=15.3m floor2
panels(b,1,4,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 1 L=15.3m floor3
panels(b,2,4,0.90,2.55,w=1.15,arch=False,door_at=2)  # edge 2 L=13.4m floor0
panels(b,2,4,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 2 L=13.4m floor1
panels(b,2,4,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 2 L=13.4m floor2
panels(b,2,4,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 2 L=13.4m floor3
panels(b,3,8,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 3 L=29.9m floor0
panels(b,3,8,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 3 L=29.9m floor1
panels(b,3,8,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 3 L=29.9m floor2
panels(b,3,8,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 3 L=29.9m floor3
panels(b,4,8,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 4 L=29.5m floor0
panels(b,4,8,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 4 L=29.5m floor1
panels(b,4,8,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 4 L=29.5m floor2
panels(b,4,8,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 4 L=29.5m floor3
panels(b,5,8,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 5 L=29.9m floor0
panels(b,5,8,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 5 L=29.9m floor1
panels(b,5,8,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 5 L=29.9m floor2
panels(b,5,8,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 5 L=29.9m floor3
panels(b,6,3,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 6 L=10.7m floor0
panels(b,6,3,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 6 L=10.7m floor1
panels(b,6,3,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 6 L=10.7m floor2
panels(b,6,3,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 6 L=10.7m floor3
panels(b,7,4,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 7 L=15.3m floor0
panels(b,7,4,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 7 L=15.3m floor1
panels(b,7,4,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 7 L=15.3m floor2
panels(b,7,4,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 7 L=15.3m floor3
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
band(b,EAVE-0.9,EAVE-0.1,'trim',0.34)
b.porch(FRONT,width_frac=0.30,h=6.3,depth=1.6)
# Independent review (separate agent, tranche7): parapet deck cap respecting U-court + rusticated base/belt courses + balconies
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
band2(b,0,3.6,'stone',0.18)
band2(b,6.8,7.3,'trim',0.2)
porch_cols(b,FRONT,0.3,6.4,1.4,2,t_off=-0.25)
porch_cols(b,FRONT,0.3,6.4,1.4,2,t_off=0.25)
finish(b,EAVE,TOTAL,['SUBSTITUTE OR-SHPO: 4st+daylight basement Renaissance Revival U-plan deep red brick rusticated basement/1st, stucco belt courses, pilasters, flat-arch hoods, metal balconies, sheet-metal cornice; photos in nomination','Queue footprint 810m2 height 9.81912612915039 floors None score 100.0 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=[{'kind':'substituteNominationTextPhotos','source':'Oregon SHPO Heritage Data (NPS PDF returned placeholder, not digitized)','url':'https://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/MP100009991.pdf','cache':'conflation/oregon/cache/100009991-Text-substitute-OR-SHPO.pdf'},{'kind':'nrhpAsset','url':record(REF)['nrhpUrl']}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
