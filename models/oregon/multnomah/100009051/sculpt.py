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
 {'gersId':'a012b6ec-d423-4ce1-ad77-d9dcb724ff0e','version':1,
  'outline':[[-122.5513731,45.5484963],[-122.551372,45.5486392],[-122.551461,45.5486396],[-122.5514614,45.5485913],[-122.5514919,45.5485915],[-122.5514926,45.5484968],[-122.5513731,45.5484963]]},
]
footprints.use(FOOTPRINTS, name='Pepper, Jim, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='100009051'; AZ=215
# Pepper, Jim, House, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: SUBSTITUTE OR-SHPO: 1.5st Minimal Traditional cedar shingle L-plan side gable gable-front wing, shed porch posts, rear additions shed dormer, brick chimney; photos S/E porch
b=B(REF,wall=(0.45, 0.58, 0.52),roof=(0.36, 0.34, 0.32),trim=(0.92, 0.9, 0.84),accent=(0.55, 0.38, 0.26))
EAVE=4.4; TOTAL=7.2; FRONT=5  # front edge compass 180deg L=9.3m vs nomination/photo front 180deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=15.8m floor0
panels(b,1,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=6.9m floor0
panels(b,2,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=5.3m floor0
panels(b,4,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=10.5m floor0
panels(b,5,3,0.90,2.55,w=1.05,arch=False,door_at=1)  # edge 5 L=9.3m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.porch(FRONT,width_frac=0.55,h=3.1,depth=2.0)
for s in (-0.25,0.25):
 x=mid[0]+(c[0]-a[0])*s-n[0]*0.4; y=mid[1]+(c[1]-a[1])*s-n[1]*0.4; dormer(b,x,y,EAVE-0.45,w=1.15,d=1.4,h=1.15,yaw=yaw)
b.chimney(x=1.3,y=0,h=7.65)
# Independent review (separate agent, tranche7): cedar-shingle colour (was mint) + shed porch posts + gable-front wing emphasis
b.colors['wall']=(0.62,0.55,0.46)
porch_cols(b,FRONT,0.45,2.8,1.9,3)
gablet(b,FRONT,0.78,2.8,EAVE-1.4,TOTAL+0.1)
finish(b,EAVE,TOTAL,['SUBSTITUTE OR-SHPO: 1.5st Minimal Traditional cedar shingle L-plan side gable gable-front wing, shed porch posts, rear additions shed dormer, brick chimney; photos S/E porch','Queue footprint 135m2 height 6.6 floors 1 score 100.0 front edge 5'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=[{'kind':'substituteNominationTextPhotos','source':'Oregon SHPO Heritage Data (NPS PDF returned placeholder, not digitized)','url':'https://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/SG100009051.pdf','cache':'conflation/oregon/cache/100009051-Text-substitute-OR-SHPO.pdf'},{'kind':'nrhpAsset','url':record(REF)['nrhpUrl']}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
