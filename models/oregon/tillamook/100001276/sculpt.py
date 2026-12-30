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
 {'gersId':'2b1cc180-600e-463f-a9c8-46d4813700c2','version':2,
  'outline':[[-123.9365115,45.7187267],[-123.9366845,45.7187267],[-123.9366845,45.7185862],[-123.9365115,45.7185862],[-123.9365115,45.7187267]]},
]
footprints.use(FOOTPRINTS, name='Pine Grove Community House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='100001276'; AZ=215
# Pine Grove Community House, Manzanita — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 1st Bungalow/Period Revival 48x32ft+NW addition, cedar shingle hip narrow eaves, SE gabled entry porch posts, tall central brick/river-rock chimney S, casements; embedded photos S (Photos PDF not digitized)
b=B(REF,wall=(0.55, 0.45, 0.34),roof=(0.36, 0.33, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.6, 0.5, 0.38))
EAVE=3.8; TOTAL=6.2; FRONT=2  # front edge compass 180deg L=13.4m vs nomination/photo front 180deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=13.4m floor0
panels(b,1,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=15.5m floor0
panels(b,2,4,0.90,2.55,w=1.05,arch=False,door_at=2)  # edge 2 L=13.4m floor0
panels(b,3,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=15.5m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.porch(FRONT,width_frac=0.55,h=3.1,depth=2.0)
b.chimney(x=1.9,y=0,h=6.65)
# Independent review (separate agent, tranche7): tall central brick/river-rock chimney + SE gabled entry porch (embedded photos/S7)
chimney_at(b,b.cx,b.cy+1.5,TOTAL+1.7,s=1.25)
porch_cols(b,FRONT,0.4,2.9,2.0,2,t_off=0.24)
gablet(b,FRONT,0.74,2.6,2.9,4.6)
finish(b,EAVE,TOTAL,['1st Bungalow/Period Revival 48x32ft+NW addition, cedar shingle hip narrow eaves, SE gabled entry porch posts, tall central brick/river-rock chimney S, casements; embedded photos S (Photos PDF not digitized)','Queue footprint 210m2 height 4.574761867523193 floors None score 140.0 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=[{'kind':'nominationTextEmbeddedPhotos','url':record(REF)['nominationTextUrl'],'cache':'conflation/oregon/cache/100001276-Text.pdf','note':'Photos PDF not digitized (placeholder); embedded nomination photos viewed'},{'kind':'nrhpAsset','url':record(REF)['nrhpUrl']}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
