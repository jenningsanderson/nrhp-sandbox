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
 {'gersId':'e5d1a635-74d7-4ed7-8833-d00397c15cef','version':1,
  'outline':[[-122.6049688,45.400407],[-122.6051597,45.4003489],[-122.6050575,45.4002073],[-122.6049948,45.4002298],[-122.6049314,45.4001421],[-122.6047028,45.4001306],[-122.6046914,45.4002436],[-122.6048839,45.4002532],[-122.6049688,45.400407]]},
]
footprints.use(FOOTPRINTS, name='Kinsman, John and Elizabeth, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='100006185'; AZ=35
# Kinsman, John and Elizabeth, House, Milwaukie — bespoke manual sculpt, tranche6
# Evidence read/viewed: SUBSTITUTE Oregon SHPO Contemporary multi-level irregular wood board glass log cabin treehouse garage site
# HELD footprint 528m2 likely merged house treehouse cabin garage
b=B(REF,wall=(0.55, 0.45, 0.35),roof=(0.3, 0.28, 0.25),trim=(0.8, 0.72, 0.6),accent=(0.25, 0.35, 0.3))
EAVE=4.2; TOTAL=6.0; FRONT=1  # front edge chosen by compass 180deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,4,0.8,3.2,w=1.8,arch=False,door_at=None)  # edge 0 L=16.2m floor0
panels(b,1,4,0.8,3.2,w=1.8,arch=False,door_at=2)  # edge 1 L=17.6m floor0
panels(b,2,1,0.8,3.2,w=1.8,arch=False,door_at=None)  # edge 2 L=5.5m floor0
panels(b,3,2,0.8,3.2,w=1.8,arch=False,door_at=None)  # edge 3 L=10.9m floor0
panels(b,4,4,0.8,3.2,w=1.8,arch=False,door_at=None)  # edge 4 L=17.9m floor0
panels(b,5,3,0.8,3.2,w=1.8,arch=False,door_at=None)  # edge 5 L=12.5m floor0
panels(b,6,3,0.8,3.2,w=1.8,arch=False,door_at=None)  # edge 6 L=15.1m floor0
panels(b,7,4,0.8,3.2,w=1.8,arch=False,door_at=None)  # edge 7 L=18.3m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
x=(a[0]+c[0])/2+n[0]*0.2; y=(a[1]+c[1])/2+n[1]*0.2; b.box('glass',x,y,0.6,3.6,L*0.55,0.18,yaw=yaw)
finish(b,EAVE,TOTAL,['SUBSTITUTE Oregon SHPO Contemporary multi-level irregular wood board glass log cabin treehouse garage site', 'Queue footprint 528m2 height None floors None score 100.0 front edge 1'],['HELD footprint 528m2 likely merged house treehouse cabin garage', 'Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=[{'kind': 'substituteWeb', 'note': 'NPS nomination Text/Photos not digitized (.bad/blank in cache); substitute labelled', 'urls': ['https://heritagedata.prd.state.or.us/historic/index.cfm?do=v.dsp_siteSummary&resultDisplay=678828']}, {'kind': 'nominationText', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006185.pdf', 'cache': 'conflation/oregon/cache/100006185-Text.pdf.bad'}, {'kind': 'nrhpAsset', 'url': 'https://npgallery.nps.gov/AssetDetail/NRIS/100006185'}],held=True,held_reason='HELD footprint 528m2 likely merged house treehouse cabin garage',mismatch='HELD footprint 528m2 likely merged house treehouse cabin garage',az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
