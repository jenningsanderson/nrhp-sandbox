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
 {'gersId':'79660a49-c344-4619-8614-ac8e86c98bd1','version':1,
  'outline':[[-122.6355265,45.5504883],[-122.6356838,45.5505459],[-122.635736,45.5504756],[-122.6355787,45.550418],[-122.6355265,45.5504883]]},
]
footprints.use(FOOTPRINTS, name='Prince, Thomas, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='86002911'; AZ=215
# Prince, Thomas, House, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 3st Georgian brick slate roof dentil cornice, S gable wings hip centre, balconied Doric portico W wing, polygonal bay balcony, pedimented dormers, massive W chimney; photo S
b=B(REF,wall=(0.62, 0.36, 0.3),roof=(0.34, 0.36, 0.4),trim=(0.94, 0.9, 0.82),accent=(0.5, 0.38, 0.28))
EAVE=9.6; TOTAL=13.2; FRONT=2  # front edge compass 207deg L=13.8m vs nomination/photo front 180deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=13.8m floor0
panels(b,0,4,4.10,5.75,w=1.05,arch=False,door_at=None)  # edge 0 L=13.8m floor1
panels(b,0,4,7.30,8.95,w=1.05,arch=False,door_at=None)  # edge 0 L=13.8m floor2
panels(b,1,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=8.8m floor0
panels(b,1,3,4.10,5.75,w=1.05,arch=False,door_at=None)  # edge 1 L=8.8m floor1
panels(b,1,3,7.30,8.95,w=1.05,arch=False,door_at=None)  # edge 1 L=8.8m floor2
panels(b,2,4,0.90,2.55,w=1.05,arch=False,door_at=2)  # edge 2 L=13.8m floor0
panels(b,2,4,4.10,5.75,w=1.05,arch=False,door_at=None)  # edge 2 L=13.8m floor1
panels(b,2,4,7.30,8.95,w=1.05,arch=False,door_at=None)  # edge 2 L=13.8m floor2
panels(b,3,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=8.8m floor0
panels(b,3,3,4.10,5.75,w=1.05,arch=False,door_at=None)  # edge 3 L=8.8m floor1
panels(b,3,3,7.30,8.95,w=1.05,arch=False,door_at=None)  # edge 3 L=8.8m floor2
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.porch(FRONT,width_frac=0.34,h=6.8,depth=2.6)
for s in (-0.13,0.13):
 x=mid[0]+(c[0]-a[0])*s+n[0]*1.9; y=mid[1]+(c[1]-a[1])*s+n[1]*1.9; b.box('trim',x,y,0,6.8,0.42,0.42)
for s in (-0.25,0.25):
 x=mid[0]+(c[0]-a[0])*s-n[0]*0.4; y=mid[1]+(c[1]-a[1])*s-n[1]*0.4; dormer(b,x,y,EAVE-0.45,w=1.15,d=1.4,h=1.15,yaw=yaw)
bx,by=mid[0]+n[0]*0.55,mid[1]+n[1]*0.55; b.box('wall',bx,by,0,min(EAVE,6.4),3.2,1.1,yaw=yaw); b.box('glass',bx+n[0]*0.45,by+n[1]*0.45,1.0,2.9,2.4,0.25,yaw=yaw)
b.chimney(x=2.3,y=0,h=13.649999999999999)
# Independent review (separate agent, tranche7): balconied Doric portico + pedimented dormers + dentil cornice band (slate roof)
porch_cols(b,FRONT,0.5,4.0,2.4,2)
porch_cols(b,FRONT,0.5,7.2,2.0,2)
band2(b,EAVE-0.5,EAVE,'trim',0.3)
gablet(b,FRONT,0.5,2.6,EAVE-0.3,TOTAL+0.1)
finish(b,EAVE,TOTAL,['3st Georgian brick slate roof dentil cornice, S gable wings hip centre, balconied Doric portico W wing, polygonal bay balcony, pedimented dormers, massive W chimney; photo S','Queue footprint 122m2 height 10.6 floors 3 score 100.0 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
