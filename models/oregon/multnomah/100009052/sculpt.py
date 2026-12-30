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
 {'gersId':'7dd82618-0613-489d-ba2a-2ff9d6ccfbb6','version':1,
  'outline':[[-122.666821,45.5399507],[-122.6668205,45.5400726],[-122.667038,45.540073],[-122.6670385,45.5399511],[-122.666821,45.5399507]]},
]
footprints.use(FOOTPRINTS, name='Marshall, Dr. John D., Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='100009052'; AZ=35
# Marshall, Dr. John D., Building, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: SUBSTITUTE Oregon SHPO Modern 1st flat parapet Roman brick tile wood 3 bays inset porch CMU glass block chimney
b=B(REF,wall=(0.62, 0.42, 0.34),roof=(0.38, 0.36, 0.33),trim=(0.85, 0.8, 0.7),accent=(0.3, 0.45, 0.45))
EAVE=3.8; TOTAL=4.4; FRONT=0  # front edge chosen by compass 0deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
# Iteration3 independent review: single reverse-wound flat fan (render2 double fan z-fought) + parapet
for _i in range(len(b.pts)):
 _a,_c=b.pts[_i],b.pts[(_i+1)%len(b.pts)]; b.tri('roof',[b.cx,EAVE,-b.cy],b.P(_a,EAVE),b.P(_c,EAVE))
b.walls(EAVE+0.35,EAVE,'roof',b._offset(0.18))
band(b,EAVE-0.45,EAVE,'trim',0.14)
panels(b,0,3,0.8,3.0,w=2.0,arch=False,door_at=1)  # edge 0 L=13.5m floor0
panels(b,1,3,0.8,3.0,w=2.0,arch=False,door_at=None)  # edge 1 L=17.0m floor0
panels(b,2,3,0.8,3.0,w=2.0,arch=False,door_at=None)  # edge 2 L=13.5m floor0
panels(b,3,3,0.8,3.0,w=2.0,arch=False,door_at=None)  # edge 3 L=17.0m floor0
for _dx,_dy in [(-3, 0)]: b.box('accent',b.cx+_dx,b.cy+_dy,TOTAL-1.8,TOTAL+0.7,0.85,0.85)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
x=(a[0]+c[0])/2+n[0]*0.35; y=(a[1]+c[1])/2+n[1]*0.35; b.box('trim',x,y,0,3.6,3.2,0.7,yaw=yaw); b.box('door',x+n[0]*0.4,y+n[1]*0.4,0,3.0,1.4,0.15,yaw=yaw); b.box('accent',x+n[0]*0.45,y+n[1]*0.45,3.7,4.25,4.2,0.18,yaw=yaw)
finish(b,EAVE,TOTAL,['SUBSTITUTE Oregon SHPO Modern 1st flat parapet Roman brick tile wood 3 bays inset porch CMU glass block chimney', 'Queue footprint 230m2 height 3.8 floors 1 score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=[{'kind': 'substituteWeb', 'note': 'NPS nomination Text/Photos not digitized (.bad/blank in cache); substitute labelled', 'urls': ['https://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/MP100009052.pdf']}, {'kind': 'nominationText', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009052.pdf', 'cache': 'conflation/oregon/cache/100009052-Text.pdf.bad'}, {'kind': 'nrhpAsset', 'url': 'https://npgallery.nps.gov/AssetDetail/NRIS/100009052'}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
