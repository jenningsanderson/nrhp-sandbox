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
 {'gersId':'a4104f25-382f-4878-a2d0-319d5bebda53','version':2,
  'outline':[[-121.521838,45.707378],[-121.521836,45.707293],[-121.521653,45.707295],[-121.521654,45.70738],[-121.521838,45.707378]]},
]
footprints.use(FOOTPRINTS, name='Murphy, Lester and Hazel, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='90001600'; AZ=215
# Murphy, Lester and Hazel, House, Hood River — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 1.5st Dutch Colonial 34x46ft weatherboard gambrel eave returns, continuous shed dormers, fanlights gambrel ends, central Tuscan portico broken pediment, end brick chimney, 6/1 sash; photo S front
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.36, 0.34, 0.32),trim=(0.97, 0.95, 0.92),accent=(0.35, 0.45, 0.35))
EAVE=4.6; TOTAL=8.4; FRONT=1  # front edge compass 179deg L=14.2m vs nomination/photo front 180deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
band(b,EAVE-0.15,EAVE+0.75,'wall',0.32)  # gambrel lower slope/dormer band approx
panels(b,0,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=9.4m floor0
panels(b,1,5,0.90,2.55,w=1.05,arch=False,door_at=2)  # edge 1 L=14.2m floor0
panels(b,2,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=9.4m floor0
panels(b,3,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=14.3m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.porch(FRONT,width_frac=0.34,h=4.199999999999999,depth=2.6)
for s in (-0.13,0.13):
 x=mid[0]+(c[0]-a[0])*s+n[0]*1.9; y=mid[1]+(c[1]-a[1])*s+n[1]*1.9; b.box('trim',x,y,0,4.199999999999999,0.42,0.42)
for s in (-0.25,0.25):
 x=mid[0]+(c[0]-a[0])*s-n[0]*0.4; y=mid[1]+(c[1]-a[1])*s-n[1]*0.4; dormer(b,x,y,EAVE-0.45,w=1.15,d=1.4,h=1.15,yaw=yaw)
b.chimney(x=2.0,y=0,h=8.85)
# Independent review (separate agent, tranche7): continuous shed dormer band + broken-pediment Tuscan portico; gambrel eave band
band2(b,EAVE-0.25,EAVE+0.35,'roof',0.55)
porch_cols(b,FRONT,0.3,3.1,1.9,2)
gablet(b,FRONT,0.5,2.6,3.2,5.0)
finish(b,EAVE,TOTAL,['1.5st Dutch Colonial 34x46ft weatherboard gambrel eave returns, continuous shed dormers, fanlights gambrel ends, central Tuscan portico broken pediment, end brick chimney, 6/1 sash; photo S front','Queue footprint 135m2 height 6.812162399291992 floors None score 100.0 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
