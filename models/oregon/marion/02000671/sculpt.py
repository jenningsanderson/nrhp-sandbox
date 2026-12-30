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
 {'gersId':'d377b9bd-7982-442f-87f5-8e533bc9d470','version':2,
  'outline':[[-123.0074424,44.9604216],[-123.008219,44.9604216],[-123.008219,44.9595826],[-123.0074424,44.9595826],[-123.0074424,44.9604216]]},
]
footprints.use(FOOTPRINTS, name='Oregon State Fair Stadium and Poultry Building Ensemble')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='02000671'; AZ=305
# Oregon State Fair Stadium and Poultry Building Ensemble, Salem — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: Stadium 1st Colonial Revival red brick 200x300ft flat roof 2-tier clerestory, W 6-bay portico, arched bays 13 N/S 20 E cast imposts/keystones, parapet; photo arcade (poultry bldg separate, not in footprint)
b=B(REF,wall=(0.62, 0.32, 0.26),roof=(0.42, 0.4, 0.38),trim=(0.9, 0.85, 0.74),accent=(0.5, 0.35, 0.26))
EAVE=8.0; TOTAL=11.5; FRONT=1  # front edge compass 270deg L=92.7m vs nomination/photo front 270deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
# flat cap slab tested iteration2, removed: axis-aligned slab overhung rotated footprint; flat fan+parapet is correct geometry
panels(b,0,13,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=61.2m floor0
panels(b,1,18,0.90,2.55,w=1.05,arch=False,door_at=9)  # edge 1 L=92.7m floor0
panels(b,2,13,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=61.2m floor0
panels(b,3,18,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=92.7m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.box('trim',b.cx,b.cy,EAVE,EAVE+2.0,34,20)
b.box('roof',b.cx,b.cy,EAVE+2.0,EAVE+2.5,36,22)
b.box('glass',b.cx,b.cy,EAVE+2.5,EAVE+3.8,26,14)
b.porch(FRONT,width_frac=0.34,h=6.8,depth=2.6)
for s in (-0.13,0.13):
 x=mid[0]+(c[0]-a[0])*s+n[0]*1.9; y=mid[1]+(c[1]-a[1])*s+n[1]*1.9; b.box('trim',x,y,0,6.8,0.42,0.42)
# Independent review (separate agent, tranche7): parapet deck cap + two-tier clerestory raised + 6-bay W portico (stadium; poultry bldg separate)
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
monitor(b,b.cx,b.cy,34.0,13.0,TOTAL-0.6,TOTAL+1.5)
porch_cols(b,FRONT,0.34,4.4,2.6,6,rail=False)
finish(b,EAVE,TOTAL,['Stadium 1st Colonial Revival red brick 200x300ft flat roof 2-tier clerestory, W 6-bay portico, arched bays 13 N/S 20 E cast imposts/keystones, parapet; photo arcade (poultry bldg separate, not in footprint)','Queue footprint 5709m2 height 9.483036041259766 floors None score 145.0 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
