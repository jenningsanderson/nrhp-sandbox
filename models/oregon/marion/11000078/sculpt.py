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
 {'gersId':'04b1c872-c149-4084-a6d7-8108cef0209b','version':2,
  'outline':[[-122.7821115,45.0054319],[-122.7829912,45.0051133],[-122.7828403,45.004905],[-122.7828048,45.0049179],[-122.7826986,45.0047713],[-122.7825971,45.004808],[-122.7825566,45.0047522],[-122.7824414,45.0047939],[-122.782588,45.0049964],[-122.7824948,45.0050301],[-122.7823463,45.004825],[-122.7821139,45.0049091],[-122.7822433,45.0050878],[-122.7819413,45.0051971],[-122.7821115,45.0054319]]},
]
footprints.use(FOOTPRINTS, name='Drake, June D., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='11000078'
# Drake, June D., House, Silverton — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: Queen Anne 1.5st side-gable main + forward gable S half of W(SW) front, porch N half turned posts, canted bay ground S hipped bay roof, gabled dormer over porch, weatherboard/shingle granite foundation, 1st gabled addition S; photos embedded in Text (Photos fetch failed placeholder)
EV='Sec7: Queen Anne 1.5st side-gable main + forward gable S half of W(SW) front, porch N half turned posts, canted bay ground S hipped bay roof, gabled dormer over porch, weatherboard/shingle granite foundation, 1st gabled addition S; photos embedded in Text (Photos fetch failed placeholder)'
FP='Queue footprint 3063m2 height 9.222939491271973 floors None score 55.0 front azimuth 240 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.45, 0.4, 0.34),trim=(0.94, 0.92, 0.86),accent=(0.3, 0.26, 0.22))

EAVE=5.2; TOTAL=8.4; AZ=240
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL)
openings(b,FRONT,2,EAVE,spacing=3.0,w=1.0,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.45,2.0,2.9,3)
bay_front(b,FRONT,1,3.2,side=0.75,size=2.6)
dormers_front(b,FRONT,1,EAVE,TOTAL)
chimneys(b,1,TOTAL)
# Independent review fix (separate reviewer, did not sculpt): whole-block footprint flattened house form; forward gable, canted bay, porch and gabled dormer emphasized from embedded photos; held confirmed
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off=0): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off,_a[1]+(_c[1]-_a[1])*t+_n[1]*off)
def _fb(t,off,w,dep,h0,h1,mat='trim'):
 x,y=_fp(t,off); b.box(mat,x,y,h0,h1,w,dep,yaw=_yaw)
def _cols(cnt,h,off=1.8,wf=0.85,r=0.18):
 for k in range(cnt):
  t=(1-wf)/2+wf*(k/(cnt-1) if cnt>1 else .5); _fb(t,off,r*2,r*2,0,h,'trim')
def _rail(h=0.9,off=1.8,wf=0.85): _fb(.5,off,_L*wf,0.08,h-0.12,h,'trim')
def _pil(cnt,h0,h1,w=0.45):
 for k in range(cnt): _fb((k+.5)/cnt,0.16,w,0.3,h0,h1,'trim')
def _gable_overlay():
 ax=b._axis(); yaw=math.atan2(ax[1],ax[0]); proj=[(p[0]-b.cx)*ax[0]+(p[1]-b.cy)*ax[1] for p in b.pts]; perp=[-ax[1],ax[0]]; pp=[(p[0]-b.cx)*perp[0]+(p[1]-b.cy)*perp[1] for p in b.pts]
 gable_prism(b,b.cx,b.cy,max(proj)-min(proj),max(pp)-min(pp),EAVE,TOTAL,yaw=yaw)
pediment_front(b,FRONT,EAVE,TOTAL+0.3,0.42,1.1); porch_front(b,FRONT,0.52,2.3,3.0,4); bay_front(b,FRONT,1,3.4,side=0.78,size=3.2); dormers_front(b,FRONT,1,EAVE,TOTAL+0.3)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=[{'kind': 'nominationText', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000078.pdf', 'cache': 'conflation/oregon/cache/11000078-Text.pdf', 'note': 'photos embedded in Text; Photos URL returned placeholder image, saved .bad'}],held=True,held_reason='Footprint 3063m2 82.6x75.1m whole-block polygon vs 1.5st house; needs rematch/split',mismatch='footprint-oversize',az=335,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
