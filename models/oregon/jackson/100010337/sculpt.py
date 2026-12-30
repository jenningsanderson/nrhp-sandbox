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
 {'gersId':'263bf987-f1b3-4319-8c00-e987f2ef167a','version':3,
  'outline':[[-122.7862446,42.2445368],[-122.7865453,42.2444435],[-122.7864772,42.2443232],[-122.7861765,42.2444165],[-122.7862446,42.2445368]]},
]
footprints.use(FOOTPRINTS, name='Malmgren Garage')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='100010337'; AZ=35
# Malmgren Garage, Talent — bespoke manual sculpt, tranche6
# Evidence read/viewed: SUBSTITUTE Oregon SHPO nomination concrete stucco garage metal roof stepped parapet large opening
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.45, 0.45, 0.44),trim=(0.9, 0.87, 0.8),accent=(0.35, 0.3, 0.25))
EAVE=4.8; TOTAL=6.4; FRONT=2  # front edge chosen by compass -90deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
# Iteration3 independent review: single reverse-wound flat fan (render2 double fan z-fought) + parapet
for _i in range(len(b.pts)):
 _a,_c=b.pts[_i],b.pts[(_i+1)%len(b.pts)]; b.tri('roof',[b.cx,EAVE,-b.cy],b.P(_a,EAVE),b.P(_c,EAVE))
b.walls(EAVE+0.35,EAVE,'roof',b._offset(0.18))
band(b,EAVE-0.45,EAVE,'trim',0.14)
panels(b,0,4,0.4,3.6,w=2.6,arch=False,door_at=None)  # edge 0 L=26.8m floor0
panels(b,1,2,0.4,3.6,w=2.6,arch=False,door_at=None)  # edge 1 L=14.4m floor0
panels(b,2,4,0.4,3.6,w=2.6,arch=False,door_at=None)  # edge 2 L=26.8m floor0
panels(b,3,2,0.4,3.6,w=2.6,arch=False,door_at=None)  # edge 3 L=14.4m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k,hh in enumerate([5.4,6.4,5.4]):
 t=0.22+0.28*k; x=a[0]+(c[0]-a[0])*t+n[0]*0.25; y=a[1]+(c[1]-a[1])*t+n[1]*0.25; b.box('wall',x,y,EAVE,hh,L*0.26,0.5,yaw=yaw)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
x=(a[0]+c[0])/2+n[0]*0.18; y=(a[1]+c[1])/2+n[1]*0.18; b.box('door',x,y,0.1,3.7,4.6,0.18,yaw=yaw)
finish(b,EAVE,TOTAL,['SUBSTITUTE Oregon SHPO nomination concrete stucco garage metal roof stepped parapet large opening', 'Queue footprint 390m2 height 5.461429595947266 floors None score 140.0 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=[{'kind': 'substituteWeb', 'note': 'NPS nomination Text/Photos not digitized (.bad/blank in cache); substitute labelled', 'urls': ['https://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/SG100010337.pdf']}, {'kind': 'nominationText', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010337.pdf', 'cache': 'conflation/oregon/cache/100010337-Text.pdf.bad'}, {'kind': 'nrhpAsset', 'url': 'https://npgallery.nps.gov/AssetDetail/NRIS/100010337'}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
