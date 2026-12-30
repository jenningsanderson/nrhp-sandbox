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
 {'gersId':'b1917c69-5f30-4306-9448-c3b7f6c5c222','version':1,
  'outline':[[-122.6971086,45.5121848],[-122.6971262,45.5121872],[-122.6971226,45.5121941],[-122.6971718,45.5122096],[-122.697159,45.5122304],[-122.6972082,45.5122445],[-122.6972351,45.5121865],[-122.6972155,45.5121828],[-122.6972243,45.512158],[-122.697236,45.5121592],[-122.6972998,45.5120486],[-122.6971856,45.5120138],[-122.6971891,45.5120042],[-122.6971067,45.5119839],[-122.6970762,45.5120501],[-122.6970899,45.5120539],[-122.697072,45.5120939],[-122.6970347,45.5120851],[-122.6970019,45.5121404],[-122.6969466,45.5121196],[-122.6969174,45.512168],[-122.6970079,45.512195],[-122.6970239,45.5121577],[-122.6970358,45.5121616],[-122.6970285,45.5121741],[-122.697105,45.5121917],[-122.6971086,45.5121848]]},
]
footprints.use(FOOTPRINTS, name='Nicholas-Lang House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='79002137'; AZ=305
# Nicholas-Lang House, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 3st Queen Anne wood/stone basement asymmetrical roof, pyramidal observation tower, wrap veranda/porch, bays, massive W end chimney, flare-top chimneys; photo N/W historic
b=B(REF,wall=(0.85, 0.8, 0.7),roof=(0.36, 0.32, 0.28),trim=(0.95, 0.92, 0.86),accent=(0.55, 0.4, 0.3))
EAVE=9.0; TOTAL=12.8; FRONT=9  # front edge compass 292deg L=13.2m vs nomination/photo front 270deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,2,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=4.2m floor0
panels(b,2,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 2 L=4.2m floor1
panels(b,2,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 2 L=4.2m floor2
panels(b,3,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=2.5m floor0
panels(b,3,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 3 L=2.5m floor1
panels(b,3,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 3 L=2.5m floor2
panels(b,4,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=4.1m floor0
panels(b,4,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 4 L=4.1m floor1
panels(b,4,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 4 L=4.1m floor2
panels(b,5,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 5 L=6.7m floor0
panels(b,5,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 5 L=6.7m floor1
panels(b,5,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 5 L=6.7m floor2
panels(b,7,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 7 L=2.8m floor0
panels(b,7,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 7 L=2.8m floor1
panels(b,7,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 7 L=2.8m floor2
panels(b,9,4,0.90,2.55,w=1.05,arch=False,door_at=2)  # edge 9 L=13.2m floor0
panels(b,9,4,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 9 L=13.2m floor1
panels(b,9,4,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 9 L=13.2m floor2
panels(b,10,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 10 L=9.7m floor0
panels(b,10,3,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 10 L=9.7m floor1
panels(b,10,3,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 10 L=9.7m floor2
panels(b,12,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 12 L=6.8m floor0
panels(b,12,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 12 L=6.8m floor1
panels(b,12,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 12 L=6.8m floor2
panels(b,13,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 13 L=7.7m floor0
panels(b,13,3,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 13 L=7.7m floor1
panels(b,13,3,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 13 L=7.7m floor2
panels(b,15,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 15 L=4.6m floor0
panels(b,15,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 15 L=4.6m floor1
panels(b,15,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 15 L=4.6m floor2
panels(b,16,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 16 L=3.1m floor0
panels(b,16,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 16 L=3.1m floor1
panels(b,16,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 16 L=3.1m floor2
panels(b,17,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 17 L=6.6m floor0
panels(b,17,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 17 L=6.6m floor1
panels(b,17,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 17 L=6.6m floor2
panels(b,18,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 18 L=4.9m floor0
panels(b,18,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 18 L=4.9m floor1
panels(b,18,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 18 L=4.9m floor2
panels(b,19,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 19 L=5.8m floor0
panels(b,19,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 19 L=5.8m floor1
panels(b,19,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 19 L=5.8m floor2
panels(b,20,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 20 L=7.7m floor0
panels(b,20,3,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 20 L=7.7m floor1
panels(b,20,3,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 20 L=7.7m floor2
panels(b,21,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 21 L=4.3m floor0
panels(b,21,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 21 L=4.3m floor1
panels(b,21,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 21 L=4.3m floor2
panels(b,24,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 24 L=6.3m floor0
panels(b,24,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 24 L=6.3m floor1
panels(b,24,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 24 L=6.3m floor2
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
tx,ty=a[0]+(c[0]-a[0])*0.82,b.cy+(a[1]+(c[1]-a[1])*0.82-b.cy)*0.82
b.tower(tx-b.cx,ty-b.cy,4.0,12.0,roof_h=3.4)
b.porch(FRONT,width_frac=0.55,h=3.1,depth=2.0)
b.chimney(x=4.2,y=0,h=13.25)
for s in (-0.25,0.25):
 x=mid[0]+(c[0]-a[0])*s-n[0]*0.4; y=mid[1]+(c[1]-a[1])*s-n[1]*0.4; dormer(b,x,y,EAVE-0.45,w=1.15,d=1.4,h=1.15,yaw=yaw)
# Independent review (separate agent, tranche7): observation tower REMOVED c.1924 per S7: no new tower; wrap veranda + massive end chimney instead
porch_cols(b,FRONT,0.8,3.4,2.3,6)
chimney_at(b,b.cx-6.0,b.cy,TOTAL+1.2,s=1.3)
band2(b,EAVE-0.4,EAVE,'trim',0.2)
finish(b,EAVE,TOTAL,['3st Queen Anne wood/stone basement asymmetrical roof, pyramidal observation tower, wrap veranda/porch, bays, massive W end chimney, flare-top chimneys; photo N/W historic','Queue footprint 395m2 height 6.1 floors 2 score 100.0 front edge 9'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
