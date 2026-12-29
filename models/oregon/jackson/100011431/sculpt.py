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
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='100011431'; AZ=35
# Lee-Janouch House, Medford — bespoke manual sculpt, tranche6
# Evidence read/viewed: SUBSTITUTE Oregon SHPO NPS Rustic battered stone redwood board batten gables 1.5st basement
b=B(REF,wall=(0.52, 0.48, 0.42),roof=(0.32, 0.3, 0.26),trim=(0.65, 0.4, 0.28),accent=(0.4, 0.3, 0.22))
EAVE=3.8; TOTAL=6.2; FRONT=7  # front edge chosen by compass -90deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,4,0.8,2.8,w=1.0,arch=False,door_at=None)  # edge 0 L=13.4m floor0
panels(b,1,1,0.8,2.8,w=1.0,arch=False,door_at=None)  # edge 1 L=4.9m floor0
panels(b,3,2,0.8,2.8,w=1.0,arch=False,door_at=None)  # edge 3 L=7.6m floor0
panels(b,4,3,0.8,2.8,w=1.0,arch=False,door_at=None)  # edge 4 L=8.6m floor0
panels(b,5,1,0.8,2.8,w=1.0,arch=False,door_at=None)  # edge 5 L=3.5m floor0
panels(b,7,2,0.8,2.8,w=1.0,arch=False,door_at=1)  # edge 7 L=8.3m floor0
panels(b,9,1,0.8,2.8,w=1.0,arch=False,door_at=None)  # edge 9 L=4.2m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.55,h=3.0,depth=2.0)
for _dx,_dy in [(-3, 0)]: b.box('accent',b.cx+_dx,b.cy+_dy,TOTAL-1.8,TOTAL+0.7,0.85,0.85)
band(b,0,3.4,'stone',0.22)  # battered stone lower walls
finish(b,EAVE,TOTAL,['SUBSTITUTE Oregon SHPO NPS Rustic battered stone redwood board batten gables 1.5st basement', 'Queue footprint 166m2 height 4.96957540512085 floors None score 100.0 front edge 7'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=[{'kind': 'substituteWeb', 'note': 'NPS nomination Text/Photos not digitized (.bad/blank in cache); substitute labelled', 'urls': ['https://apps.oregon.gov/oregon-newsroom/OR/OPRD/Posts/Post/National-Park-Service-Lists-Lee-Janouch-House-in-Medford-Jackson-County-in-the-National-Register-of-Historic-Places']}, {'kind': 'nominationText', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011431.pdf', 'cache': 'conflation/oregon/cache/100011431-Text.pdf.bad'}, {'kind': 'nrhpAsset', 'url': 'https://npgallery.nps.gov/AssetDetail/NRIS/100011431'}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
