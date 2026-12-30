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
 {'gersId':'ec7f17b8-8892-49ac-abf8-8ffbe6049705','version':1,
  'outline':[[-122.373323,45.4867929],[-122.3733258,45.4869113],[-122.3736146,45.4869078],[-122.3736061,45.4865577],[-122.3733867,45.4865603],[-122.3733894,45.4866748],[-122.3734431,45.4866741],[-122.3734459,45.4867915],[-122.373323,45.4867929]]},
]
footprints.use(FOOTPRINTS, name='Hamlin, Charles Hunter, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='16000346'
# Hamlin, Charles Hunter, House, Gresham — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: Gothic Revival/Queen Anne 1.5st cross-gable steep front gable W, full-width hipped front porch spindlework turned posts brackets, enclosed sun porch S, N porch, drop siding shingle small gable, 2 corbelled chimneys, tall narrow 1/1; photos embedded in Text
EV='Sec7: Gothic Revival/Queen Anne 1.5st cross-gable steep front gable W, full-width hipped front porch spindlework turned posts brackets, enclosed sun porch S, N porch, drop siding shingle small gable, 2 corbelled chimneys, tall narrow 1/1; photos embedded in Text'
FP='Queue footprint 684m2 height 10.4 floors None score 55.0 front azimuth 270 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.45, 0.4, 0.34),trim=(0.94, 0.92, 0.86),accent=(0.3, 0.26, 0.22))

EAVE=5.0; TOTAL=8.8; AZ=270
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL)
openings(b,FRONT,2,EAVE,spacing=3.0,w=1.0,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.95,2.0,3.0,5)
pediment_front(b,FRONT,EAVE,TOTAL,0.4,0.8)
chimneys(b,2,TOTAL+0.2)
# Independent review fix (separate reviewer, did not sculpt): steep front gable and full-width spindle porch undersized; added front gable pediment, porch posts/rail and two corbelled chimneys; held confirmed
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
pediment_front(b,FRONT,EAVE,TOTAL+0.4,0.4,1.1); porch_front(b,FRONT,0.97,2.4,3.1,7); _rail(0.92,2.2,0.93); chimneys(b,2,TOTAL+0.5)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=[{'kind': 'nominationText', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000346.pdf', 'cache': 'conflation/oregon/cache/16000346-Text.pdf', 'note': 'photos embedded in Text; Photos URL returned placeholder image, saved .bad'}],held=True,held_reason='Footprint 684m2 L-plan 22.8x39.1m vs 1.5st house; merges barn/accessory masses, needs rematch/split',mismatch='footprint-oversize',az=305,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
