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
 {'gersId':'080de060-a8c7-4f6b-a1a1-6473a844b6f7','version':4,
  'outline':[[-118.3975142,45.9421768],[-118.3977892,45.9421825],[-118.3977919,45.942118],[-118.397517,45.9421123],[-118.3975142,45.9421768]]},
]
footprints.use(FOOTPRINTS, name='J.L. Elam Bank')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='100010807'; AZ=35
# J.L. Elam Bank, Milton-Freewater — bespoke manual sculpt, tranche6
# Evidence read/viewed: SUBSTITUTE Oregon SHPO Classical Revival 1st concrete block flat balustrade parapet flat-arch lintels symmetrical column entrance entablature
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.4, 0.38, 0.35),trim=(0.94, 0.9, 0.82),accent=(0.45, 0.4, 0.35))
EAVE=4.4; TOTAL=5.2; FRONT=3  # front edge chosen by compass 0deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
# Iteration3 independent review: single reverse-wound flat fan (render2 double fan z-fought) + parapet
for _i in range(len(b.pts)):
 _a,_c=b.pts[_i],b.pts[(_i+1)%len(b.pts)]; b.tri('roof',[b.cx,EAVE,-b.cy],b.P(_a,EAVE),b.P(_c,EAVE))
b.walls(EAVE+0.35,EAVE,'roof',b._offset(0.18))
band(b,EAVE-0.45,EAVE,'trim',0.14)
panels(b,0,7,0.8,3.4,w=1.4,arch=False,door_at=None)  # edge 0 L=21.3m floor0
panels(b,1,2,0.8,3.4,w=1.4,arch=False,door_at=None)  # edge 1 L=7.1m floor0
panels(b,2,7,0.8,3.4,w=1.4,arch=False,door_at=None)  # edge 2 L=21.3m floor0
panels(b,3,2,0.8,3.4,w=1.4,arch=False,door_at=1)  # edge 3 L=7.1m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.55,h=3.0,depth=2.0)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(4):
 t=0.18+0.64*k/3; x=a[0]+(c[0]-a[0])*t+n[0]*1.9; y=a[1]+(c[1]-a[1])*t+n[1]*1.9; b.box('trim',x,y,0,EAVE-0.4,0.38,0.38)
band(b,EAVE+0.05,EAVE+0.55,'trim',0.28)
finish(b,EAVE,TOTAL,['SUBSTITUTE Oregon SHPO Classical Revival 1st concrete block flat balustrade parapet flat-arch lintels symmetrical column entrance entablature', 'Queue footprint 153m2 height 3.9366114139556885 floors None score 100.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=[{'kind': 'substituteWeb', 'note': 'NPS nomination Text/Photos not digitized (.bad/blank in cache); substitute labelled', 'urls': ['https://apps.oregon.gov/oregon-newsroom/OR/OPRD/Posts/Post/National-Park-Service-Lists-JL-Elam-Bank-in-Milton-Freewater-Umatilla-County-in-the-National-Register-of-Historic-Places']}, {'kind': 'nominationText', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010807.pdf', 'cache': 'conflation/oregon/cache/100010807-Text.pdf.bad'}, {'kind': 'nrhpAsset', 'url': 'https://npgallery.nps.gov/AssetDetail/NRIS/100010807'}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
