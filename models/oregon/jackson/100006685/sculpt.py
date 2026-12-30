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
 {'gersId':'45e6ca30-e18c-42d0-9f20-0b7b750c6ae5','version':2,
  'outline':[[-122.8396358,42.3247562],[-122.8396383,42.3247652],[-122.839823,42.3247378],[-122.8398299,42.3247665],[-122.8398351,42.3247793],[-122.8398454,42.3247912],[-122.8398582,42.3248002],[-122.839984,42.324865],[-122.8399935,42.3248548],[-122.8401341,42.3249262],[-122.8401843,42.3248729],[-122.8399854,42.3247704],[-122.8399815,42.3247748],[-122.8399046,42.3247359],[-122.8399028,42.3247257],[-122.8398799,42.3247279],[-122.839877,42.3247138],[-122.8398988,42.3247113],[-122.8398975,42.3247053],[-122.8399443,42.3246997],[-122.8399527,42.3247123],[-122.8401411,42.3246433],[-122.8401299,42.3246263],[-122.8401563,42.3246168],[-122.8401251,42.324569],[-122.8400979,42.3245788],[-122.840086,42.3245607],[-122.8400191,42.3245847],[-122.8400158,42.3245796],[-122.8400092,42.3245819],[-122.8400005,42.3245681],[-122.8399852,42.3245711],[-122.8399708,42.3245762],[-122.8399611,42.3245828],[-122.8399701,42.3245958],[-122.8399632,42.3245983],[-122.8399664,42.3246035],[-122.8398986,42.3246278],[-122.839903,42.3246349],[-122.8398793,42.3246362],[-122.8398739,42.3246148],[-122.839814,42.3246232],[-122.8398125,42.3246178],[-122.8397975,42.3246097],[-122.8397054,42.3246226],[-122.8396907,42.3246347],[-122.8396921,42.3246401],[-122.8396077,42.3246526],[-122.8396199,42.3246977],[-122.8395779,42.3247045],[-122.8395796,42.324711],[-122.839575,42.3247171],[-122.8395715,42.324726],[-122.8395713,42.3247351],[-122.839577,42.3247442],[-122.8395844,42.3247493],[-122.839592,42.3247536],[-122.8395946,42.3247626],[-122.8396358,42.3247562]]},
]
footprints.use(FOOTPRINTS, name='Holmes, Harry and Eleanor, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='100006685'; AZ=35
# Holmes, Harry and Eleanor, House, Medford — bespoke manual sculpt, tranche6
# Evidence read/viewed: SUBSTITUTE Oregon SHPO nomination PDF: 1939 Paul R Williams Georgian/Colonial Revival 2st stucco masonry, 1st garage wing, pedimented column portico, stucco chimneys
# HELD footprint 790m2/58pts merged hospice wing+garage oversize
b=B(REF,wall=(0.88, 0.84, 0.76),roof=(0.35, 0.33, 0.3),trim=(0.95, 0.93, 0.88),accent=(0.5, 0.25, 0.18))
EAVE=6.2; TOTAL=8.2; FRONT=52  # front edge chosen by compass 0deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,1,4,1,2.6,w=1.1,arch=False,door_at=None)  # edge 1 L=15.5m floor0
panels(b,1,4,3.8,5.4,w=1.1,arch=False,door_at=None)  # edge 1 L=15.5m floor1
panels(b,2,1,1,2.6,w=1.1,arch=False,door_at=None)  # edge 2 L=3.2m floor0
panels(b,2,1,3.8,5.4,w=1.1,arch=False,door_at=None)  # edge 2 L=3.2m floor1
panels(b,6,3,1,2.6,w=1.1,arch=False,door_at=None)  # edge 6 L=12.6m floor0
panels(b,6,3,3.8,5.4,w=1.1,arch=False,door_at=None)  # edge 6 L=12.6m floor1
panels(b,8,4,1,2.6,w=1.1,arch=False,door_at=None)  # edge 8 L=14.0m floor0
panels(b,8,4,3.8,5.4,w=1.1,arch=False,door_at=None)  # edge 8 L=14.0m floor1
panels(b,9,2,1,2.6,w=1.1,arch=False,door_at=None)  # edge 9 L=7.2m floor0
panels(b,9,2,3.8,5.4,w=1.1,arch=False,door_at=None)  # edge 9 L=7.2m floor1
panels(b,10,5,1,2.6,w=1.1,arch=False,door_at=None)  # edge 10 L=19.9m floor0
panels(b,10,5,3.8,5.4,w=1.1,arch=False,door_at=None)  # edge 10 L=19.9m floor1
panels(b,12,2,1,2.6,w=1.1,arch=False,door_at=None)  # edge 12 L=7.7m floor0
panels(b,12,2,3.8,5.4,w=1.1,arch=False,door_at=None)  # edge 12 L=7.7m floor1
panels(b,18,1,1,2.6,w=1.1,arch=False,door_at=None)  # edge 18 L=3.9m floor0
panels(b,18,1,3.8,5.4,w=1.1,arch=False,door_at=None)  # edge 18 L=3.9m floor1
panels(b,20,4,1,2.6,w=1.1,arch=False,door_at=None)  # edge 20 L=17.3m floor0
panels(b,20,4,3.8,5.4,w=1.1,arch=False,door_at=None)  # edge 20 L=17.3m floor1
panels(b,23,1,1,2.6,w=1.1,arch=False,door_at=None)  # edge 23 L=5.9m floor0
panels(b,23,1,3.8,5.4,w=1.1,arch=False,door_at=None)  # edge 23 L=5.9m floor1
panels(b,26,2,1,2.6,w=1.1,arch=False,door_at=None)  # edge 26 L=6.1m floor0
panels(b,26,2,3.8,5.4,w=1.1,arch=False,door_at=None)  # edge 26 L=6.1m floor1
panels(b,36,2,1,2.6,w=1.1,arch=False,door_at=None)  # edge 36 L=6.2m floor0
panels(b,36,2,3.8,5.4,w=1.1,arch=False,door_at=None)  # edge 36 L=6.2m floor1
panels(b,40,1,1,2.6,w=1.1,arch=False,door_at=None)  # edge 40 L=5.0m floor0
panels(b,40,1,3.8,5.4,w=1.1,arch=False,door_at=None)  # edge 40 L=5.0m floor1
panels(b,43,2,1,2.6,w=1.1,arch=False,door_at=None)  # edge 43 L=7.7m floor0
panels(b,43,2,3.8,5.4,w=1.1,arch=False,door_at=None)  # edge 43 L=7.7m floor1
panels(b,46,2,1,2.6,w=1.1,arch=False,door_at=None)  # edge 46 L=7.1m floor0
panels(b,46,2,3.8,5.4,w=1.1,arch=False,door_at=None)  # edge 46 L=7.1m floor1
panels(b,47,1,1,2.6,w=1.1,arch=False,door_at=None)  # edge 47 L=5.1m floor0
panels(b,47,1,3.8,5.4,w=1.1,arch=False,door_at=None)  # edge 47 L=5.1m floor1
panels(b,48,1,1,2.6,w=1.1,arch=False,door_at=None)  # edge 48 L=3.5m floor0
panels(b,48,1,3.8,5.4,w=1.1,arch=False,door_at=None)  # edge 48 L=3.5m floor1
panels(b,57,1,1,2.6,w=1.1,arch=False,door_at=None)  # edge 57 L=3.5m floor0
panels(b,57,1,3.8,5.4,w=1.1,arch=False,door_at=None)  # edge 57 L=3.5m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.62,h=3.4,depth=2.6)
for k in range(4):
 t=0.24+0.52*k/3; x=a[0]+(c[0]-a[0])*t+n[0]*2.45; y=a[1]+(c[1]-a[1])*t+n[1]*2.45; b.box('trim',x,y,0,3.4,0.42,0.42)
band(b,3.4,3.95,'trim',0.05)  # entablature (approx, front-weighted in render)
for _dx,_dy in [(-3, 0), (3, 0)]: b.box('accent',b.cx+_dx,b.cy+_dy,TOTAL-1.8,TOTAL+0.7,0.85,0.85)
finish(b,EAVE,TOTAL,['SUBSTITUTE Oregon SHPO nomination PDF: 1939 Paul R Williams Georgian/Colonial Revival 2st stucco masonry, 1st garage wing, pedimented column portico, stucco chimneys', 'Queue footprint 790m2 height 6.269778728485107 floors None score 100.0 front edge 52'],['HELD footprint 790m2/58pts merged hospice wing+garage oversize', 'Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=[{'kind': 'substituteWeb', 'note': 'NPS nomination Text/Photos not digitized (.bad/blank in cache); substitute labelled', 'urls': ['https://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/SG100006685.pdf']}, {'kind': 'nominationText', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006685.pdf', 'cache': 'conflation/oregon/cache/100006685-Text.pdf.bad'}, {'kind': 'nrhpAsset', 'url': 'https://npgallery.nps.gov/AssetDetail/NRIS/100006685'}],held=True,held_reason='HELD footprint 790m2/58pts merged hospice wing+garage oversize',mismatch='HELD footprint 790m2/58pts merged hospice wing+garage oversize',az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
