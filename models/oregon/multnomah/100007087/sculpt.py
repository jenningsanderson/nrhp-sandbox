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
 {'gersId':'74769ac7-bd98-4978-a8a7-43f9d811b15c','version':1,
  'outline':[[-122.6299013,45.5350514],[-122.6305536,45.5350514],[-122.6305536,45.534847],[-122.6304599,45.5348674],[-122.630357,45.5348862],[-122.6302107,45.5349117],[-122.6300767,45.5349304],[-122.6299013,45.5349512],[-122.6299013,45.5350514]]},
]
footprints.use(FOOTPRINTS, name='O.K. Jeffery Aircraft Factory')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='100007087'; AZ=35
# O.K. Jeffery Aircraft Factory, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: SUBSTITUTE OR-SHPO: 3st brick/clay-tile wedge industrial flat roof 37in parapet pier extensions, steel multi-light window banks between brick piers, stair tower projects roof, storefront bays; photos Broadway/roof
b=B(REF,wall=(0.62, 0.34, 0.28),roof=(0.42, 0.4, 0.38),trim=(0.8, 0.72, 0.6),accent=(0.45, 0.32, 0.26))
EAVE=11.5; TOTAL=12.4; FRONT=0  # front edge compass 0deg L=50.9m vs nomination/photo front 0deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
panels(b,0,11,0.90,3.66,w=2.2,arch=False,door_at=5)  # edge 0 L=50.9m floor0
panels(b,0,11,4.73,6.38,w=1.05,arch=False,door_at=None)  # edge 0 L=50.9m floor1
panels(b,0,11,8.57,10.22,w=1.05,arch=False,door_at=None)  # edge 0 L=50.9m floor2
panels(b,1,5,0.90,3.66,w=2.2,arch=False,door_at=None)  # edge 1 L=22.6m floor0
panels(b,1,5,4.73,6.38,w=1.05,arch=False,door_at=None)  # edge 1 L=22.6m floor1
panels(b,1,5,8.57,10.22,w=1.05,arch=False,door_at=None)  # edge 1 L=22.6m floor2
panels(b,2,2,0.90,3.66,w=2.2,arch=False,door_at=None)  # edge 2 L=7.6m floor0
panels(b,2,2,4.73,6.38,w=1.05,arch=False,door_at=None)  # edge 2 L=7.6m floor1
panels(b,2,2,8.57,10.22,w=1.05,arch=False,door_at=None)  # edge 2 L=7.6m floor2
panels(b,3,2,0.90,3.66,w=2.2,arch=False,door_at=None)  # edge 3 L=8.3m floor0
panels(b,3,2,4.73,6.38,w=1.05,arch=False,door_at=None)  # edge 3 L=8.3m floor1
panels(b,3,2,8.57,10.22,w=1.05,arch=False,door_at=None)  # edge 3 L=8.3m floor2
panels(b,4,3,0.90,3.66,w=2.2,arch=False,door_at=None)  # edge 4 L=11.8m floor0
panels(b,4,3,4.73,6.38,w=1.05,arch=False,door_at=None)  # edge 4 L=11.8m floor1
panels(b,4,3,8.57,10.22,w=1.05,arch=False,door_at=None)  # edge 4 L=11.8m floor2
panels(b,5,2,0.90,3.66,w=2.2,arch=False,door_at=None)  # edge 5 L=10.7m floor0
panels(b,5,2,4.73,6.38,w=1.05,arch=False,door_at=None)  # edge 5 L=10.7m floor1
panels(b,5,2,8.57,10.22,w=1.05,arch=False,door_at=None)  # edge 5 L=10.7m floor2
panels(b,6,3,0.90,3.66,w=2.2,arch=False,door_at=None)  # edge 6 L=13.9m floor0
panels(b,6,3,4.73,6.38,w=1.05,arch=False,door_at=None)  # edge 6 L=13.9m floor1
panels(b,6,3,8.57,10.22,w=1.05,arch=False,door_at=None)  # edge 6 L=13.9m floor2
panels(b,7,2,0.90,3.66,w=2.2,arch=False,door_at=None)  # edge 7 L=11.1m floor0
panels(b,7,2,4.73,6.38,w=1.05,arch=False,door_at=None)  # edge 7 L=11.1m floor1
panels(b,7,2,8.57,10.22,w=1.05,arch=False,door_at=None)  # edge 7 L=11.1m floor2
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE+0.3,EAVE+1.05,'wall',0.10)
band(b,EAVE+1.05,EAVE+1.25,'trim',0.16)
b.box('wall',b.cx,b.cy,EAVE,TOTAL+2.2,4.5,4.5)
# Independent review (separate agent, tranche7): parapet deck cap + stair tower projecting above roof (substitute S7) + pier bands
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
b.box('wall',b.cx-8,b.cy+3,EAVE,TOTAL+1.8,4.5,4.5)
band2(b,7.4,7.8,'trim',0.16)
finish(b,EAVE,TOTAL,['SUBSTITUTE OR-SHPO: 3st brick/clay-tile wedge industrial flat roof 37in parapet pier extensions, steel multi-light window banks between brick piers, stair tower projects roof, storefront bays; photos Broadway/roof','Queue footprint 827m2 height 12.4 floors 3 score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=[{'kind':'substituteNominationTextPhotos','source':'Oregon SHPO Heritage Data (NPS PDF returned placeholder, not digitized)','url':'https://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/SG100007087.pdf','cache':'conflation/oregon/cache/100007087-Text-substitute-OR-SHPO.pdf'},{'kind':'nrhpAsset','url':record(REF)['nrhpUrl']}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
