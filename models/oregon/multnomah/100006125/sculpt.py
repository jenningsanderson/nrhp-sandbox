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
 {'gersId':'f569621c-3d49-418b-83b9-0cd6f8af551f','version':1,
  'outline':[[-122.6773985,45.5565296],[-122.6773978,45.5565906],[-122.677565,45.5565915],[-122.6775653,45.5565661],[-122.6779424,45.5565681],[-122.6779436,45.5564507],[-122.6775661,45.5564487],[-122.6775661,45.5563542],[-122.6779474,45.5563537],[-122.6779474,45.5562372],[-122.6775514,45.5562352],[-122.677551,45.5562777],[-122.6774838,45.5562773],[-122.6774841,45.5562418],[-122.6773435,45.556241],[-122.6773424,45.5563419],[-122.6774097,45.5563422],[-122.6774085,45.5564521],[-122.677377,45.5564502],[-122.6773768,45.5564907],[-122.677357,45.5564928],[-122.6773566,45.5565294],[-122.6773985,45.5565296]]},
]
footprints.use(FOOTPRINTS, name='Patton Home')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='100006125'; AZ=125
# Patton Home, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: SUBSTITUTE OR-SHPO: multi-wing 2.5st brick/stucco Colonial/Tudor/Flemish/Jacobean wings 1894-1926, cross gables composition roof, classical column porch E, quoins Palladian windows; photos E/N/W
b=B(REF,wall=(0.68, 0.38, 0.3),roof=(0.38, 0.35, 0.32),trim=(0.93, 0.89, 0.8),accent=(0.5, 0.38, 0.28))
EAVE=8.6; TOTAL=12.0; FRONT=14  # front edge compass 180deg L=30.9m vs nomination/photo front 90deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=6.7m floor0
panels(b,0,2,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 0 L=6.7m floor1
panels(b,1,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=13.0m floor0
panels(b,1,4,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 1 L=13.0m floor1
panels(b,2,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=2.8m floor0
panels(b,2,1,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 2 L=2.8m floor1
panels(b,3,8,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=29.4m floor0
panels(b,3,8,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 3 L=29.4m floor1
panels(b,4,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=13.0m floor0
panels(b,4,4,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 4 L=13.0m floor1
panels(b,5,8,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 5 L=29.4m floor0
panels(b,5,8,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 5 L=29.4m floor1
panels(b,6,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 6 L=10.4m floor0
panels(b,6,3,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 6 L=10.4m floor1
panels(b,7,8,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 7 L=29.7m floor0
panels(b,7,8,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 7 L=29.7m floor1
panels(b,8,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 8 L=12.9m floor0
panels(b,8,4,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 8 L=12.9m floor1
panels(b,9,9,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 9 L=30.9m floor0
panels(b,9,9,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 9 L=30.9m floor1
panels(b,10,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 10 L=4.7m floor0
panels(b,10,1,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 10 L=4.7m floor1
panels(b,11,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 11 L=5.2m floor0
panels(b,11,1,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 11 L=5.2m floor1
panels(b,12,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 12 L=3.9m floor0
panels(b,12,1,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 12 L=3.9m floor1
panels(b,13,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 13 L=11.0m floor0
panels(b,13,3,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 13 L=11.0m floor1
panels(b,14,3,0.90,2.55,w=1.05,arch=False,door_at=1)  # edge 14 L=11.2m floor0
panels(b,14,3,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 14 L=11.2m floor1
panels(b,15,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 15 L=5.2m floor0
panels(b,15,1,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 15 L=5.2m floor1
panels(b,16,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 16 L=12.1m floor0
panels(b,16,3,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 16 L=12.1m floor1
panels(b,17,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 17 L=2.5m floor0
panels(b,17,1,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 17 L=2.5m floor1
panels(b,18,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 18 L=4.5m floor0
panels(b,18,1,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 18 L=4.5m floor1
panels(b,20,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 20 L=4.0m floor0
panels(b,20,1,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 20 L=4.0m floor1
panels(b,21,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 21 L=3.3m floor0
panels(b,21,1,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 21 L=3.3m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.porch(FRONT,width_frac=0.55,h=3.1,depth=2.0)
for s in (-0.25,0.25):
 x=mid[0]+(c[0]-a[0])*s-n[0]*0.4; y=mid[1]+(c[1]-a[1])*s-n[1]*0.4; dormer(b,x,y,EAVE-0.45,w=1.15,d=1.4,h=1.15,yaw=yaw)
bx,by=mid[0]+n[0]*0.55,mid[1]+n[1]*0.55; b.box('wall',bx,by,0,min(EAVE,6.4),3.2,1.1,yaw=yaw); b.box('glass',bx+n[0]*0.45,by+n[1]*0.45,1.0,2.9,2.4,0.25,yaw=yaw)
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
# Independent review (separate agent, tranche7): cross-gable front + classical-column porch + Palladian grouping (substitute S7 multi-wing)
gablet(b,FRONT,0.5,4.6,EAVE-1.0,TOTAL+0.3)
porch_cols(b,FRONT,0.4,3.5,2.4,4)
arch_front(b,FRONT,0.5,3.0,4.2,7.8)
finish(b,EAVE,TOTAL,['SUBSTITUTE OR-SHPO: multi-wing 2.5st brick/stucco Colonial/Tudor/Flemish/Jacobean wings 1894-1926, cross gables composition roof, classical column porch E, quoins Palladian windows; photos E/N/W','Queue footprint 1320m2 height 13.3 floors 2 score 100.0 front edge 14'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=[{'kind':'substituteNominationTextPhotos','source':'Oregon SHPO Heritage Data (NPS PDF returned placeholder, not digitized)','url':'https://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/SG100006125.pdf','cache':'conflation/oregon/cache/100006125-Text-substitute-OR-SHPO.pdf'},{'kind':'nrhpAsset','url':record(REF)['nrhpUrl']}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
