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
 {'gersId':'549c3934-ad99-4377-a1e9-c5f603c48531','version':1,
  'outline':[[-122.6643089,45.5391377],[-122.6643081,45.539281],[-122.6644274,45.5392813],[-122.6644283,45.5391239],[-122.6643419,45.5391236],[-122.6643418,45.5391378],[-122.6643089,45.5391377]]},
]
footprints.use(FOOTPRINTS, name='Miller, Elmer and Linnie, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='100005017'; AZ=215
# Miller, Elmer and Linnie, House, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: SUBSTITUTE OR-SHPO nomination (NPS PDF not digitized): 2.5st Queen Anne wood/drop siding steep hip, octagonal SE turret steep spire, gabled dormers over polygonal bays, wrap porch Doric columns, brick chimney; photos S/E
b=B(REF,wall=(0.88, 0.76, 0.45),roof=(0.32, 0.28, 0.25),trim=(0.96, 0.94, 0.88),accent=(0.55, 0.35, 0.25))
EAVE=7.4; TOTAL=11.0; FRONT=3  # front edge compass 270deg L=17.4m vs nomination/photo front 180deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=15.8m floor0
panels(b,0,5,4.60,6.25,w=1.05,arch=False,door_at=None)  # edge 0 L=15.8m floor1
panels(b,1,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=9.3m floor0
panels(b,1,3,4.60,6.25,w=1.05,arch=False,door_at=None)  # edge 1 L=9.3m floor1
panels(b,2,6,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=17.4m floor0
panels(b,2,6,4.60,6.25,w=1.05,arch=False,door_at=None)  # edge 2 L=17.4m floor1
panels(b,3,2,0.90,2.55,w=1.05,arch=False,door_at=1)  # edge 3 L=6.7m floor0
panels(b,3,2,4.60,6.25,w=1.05,arch=False,door_at=None)  # edge 3 L=6.7m floor1
panels(b,5,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 5 L=2.6m floor0
panels(b,5,1,4.60,6.25,w=1.05,arch=False,door_at=None)  # edge 5 L=2.6m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
tx,ty=a[0]+(c[0]-a[0])*0.82,b.cy+(a[1]+(c[1]-a[1])*0.82-b.cy)*0.82
b.tower(tx-b.cx,ty-b.cy,4.0,10.2,roof_h=3.4)
b.porch(FRONT,width_frac=0.55,h=3.1,depth=2.0)
for s in (-0.25,0.25):
 x=mid[0]+(c[0]-a[0])*s-n[0]*0.4; y=mid[1]+(c[1]-a[1])*s-n[1]*0.4; dormer(b,x,y,EAVE-0.45,w=1.15,d=1.4,h=1.15,yaw=yaw)
b.chimney(x=1.3,y=0,h=11.45)
# Independent review (separate agent, tranche7): octagonal SE turret w/ steep spire + wrap porch; wall colour off saturated yellow to pale siding
b.colors['wall']=(0.86,0.82,0.72)
_p=b.pts[FRONT]; turret(b,_p[0],_p[1],1.8,EAVE+0.6,3.6)
porch_cols(b,FRONT,0.85,3.1,2.0,5)
finish(b,EAVE,TOTAL,['SUBSTITUTE OR-SHPO nomination (NPS PDF not digitized): 2.5st Queen Anne wood/drop siding steep hip, octagonal SE turret steep spire, gabled dormers over polygonal bays, wrap porch Doric columns, brick chimney; photos S/E','Queue footprint 159m2 height 12.2 floors 3 score 100.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=[{'kind':'substituteNominationTextPhotos','source':'Oregon SHPO Heritage Data (NPS PDF returned placeholder, not digitized)','url':'https://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/MP100005017.pdf','cache':'conflation/oregon/cache/100005017-Text-substitute-OR-SHPO.pdf'},{'kind':'nrhpAsset','url':record(REF)['nrhpUrl']}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
