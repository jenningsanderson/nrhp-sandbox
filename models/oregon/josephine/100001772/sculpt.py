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
 {'gersId':'6129151b-3194-43b3-9215-078300ead096','version':4,
  'outline':[[-123.3981297,42.5054091],[-123.3980379,42.5054678],[-123.3981268,42.5055434],[-123.3981697,42.505516],[-123.3982122,42.5055521],[-123.3983759,42.5054474],[-123.398283,42.5053684],[-123.3981682,42.5054418],[-123.3981297,42.5054091]]},
]
footprints.use(FOOTPRINTS, name='Reed-Cobb-Bowser House and Barn')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='100001772'; AZ=215
# Reed-Cobb-Bowser House and Barn, Merlin — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 2.5st Craftsman wood drop/shingle siding, shed+gable full-width front porch columns, flared shingle half-story dentil band brackets, shed/gable dormers, brick chimney; embedded photos (barn separate, Photos PDF not digitized)
b=B(REF,wall=(0.82, 0.74, 0.6),roof=(0.38, 0.34, 0.3),trim=(0.94, 0.91, 0.85),accent=(0.55, 0.42, 0.3))
EAVE=6.4; TOTAL=9.6; FRONT=6  # front edge compass 139deg L=12.4m vs nomination/photo front 180deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=9.9m floor0
panels(b,0,3,4.10,5.75,w=1.05,arch=False,door_at=None)  # edge 0 L=9.9m floor1
panels(b,1,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=11.1m floor0
panels(b,1,3,4.10,5.75,w=1.05,arch=False,door_at=None)  # edge 1 L=11.1m floor1
panels(b,2,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=4.6m floor0
panels(b,2,1,4.10,5.75,w=1.05,arch=False,door_at=None)  # edge 2 L=4.6m floor1
panels(b,3,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=5.3m floor0
panels(b,3,2,4.10,5.75,w=1.05,arch=False,door_at=None)  # edge 3 L=5.3m floor1
panels(b,4,6,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=17.7m floor0
panels(b,4,6,4.10,5.75,w=1.05,arch=False,door_at=None)  # edge 4 L=17.7m floor1
panels(b,5,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 5 L=11.6m floor0
panels(b,5,4,4.10,5.75,w=1.05,arch=False,door_at=None)  # edge 5 L=11.6m floor1
panels(b,6,4,0.90,2.55,w=1.05,arch=False,door_at=2)  # edge 6 L=12.4m floor0
panels(b,6,4,4.10,5.75,w=1.05,arch=False,door_at=None)  # edge 6 L=12.4m floor1
panels(b,7,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 7 L=4.8m floor0
panels(b,7,2,4.10,5.75,w=1.05,arch=False,door_at=None)  # edge 7 L=4.8m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.porch(FRONT,width_frac=0.88,h=3.2,depth=2.4)
band(b,3.2,3.55,'trim',0.06)
for s in (-0.25,0.25):
 x=mid[0]+(c[0]-a[0])*s-n[0]*0.4; y=mid[1]+(c[1]-a[1])*s-n[1]*0.4; dormer(b,x,y,EAVE-0.45,w=1.15,d=1.4,h=1.15,yaw=yaw)
b.chimney(x=3.9,y=0,h=10.049999999999999)
# Independent review (separate agent, tranche7): full-width front porch columns + flared shingle half-story/dentil band + shed dormer
porch_cols(b,FRONT,0.95,3.2,2.3,6)
band2(b,EAVE-1.5,EAVE-1.15,'trim',0.22)
gablet(b,FRONT,0.72,2.8,EAVE-0.8,TOTAL+0.1)
finish(b,EAVE,TOTAL,['2.5st Craftsman wood drop/shingle siding, shed+gable full-width front porch columns, flared shingle half-story dentil band brackets, shed/gable dormers, brick chimney; embedded photos (barn separate, Photos PDF not digitized)','Queue footprint 284m2 height 6.426410675048828 floors None score 112.5 front edge 6'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=[{'kind':'nominationTextEmbeddedPhotos','url':record(REF)['nominationTextUrl'],'cache':'conflation/oregon/cache/100001772-Text.pdf','note':'Photos PDF not digitized (placeholder); embedded nomination photos viewed'},{'kind':'nrhpAsset','url':record(REF)['nrhpUrl']}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
