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
 {'gersId':'54542116-6a68-4272-a8d7-693bf50ada2e','version':2,
  'outline':[[-122.926957,45.313001],[-122.927091,45.312991],[-122.927078,45.312906],[-122.927167,45.312899],[-122.92717,45.312921],[-122.927284,45.312913],[-122.927261,45.312753],[-122.926924,45.312777],[-122.926957,45.313001]]},
]
footprints.use(FOOTPRINTS, name='Chambers, Joseph and Virginia, Farmstead')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='92000136'
# Chambers, Joseph and Virginia, Farmstead, Newberg — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: 1912 Craftsman primary dwelling 2st clapboard white w/ red composition roof, multi-gable clipped ends deep eaves purlins, 3 brick chimneys, 2 broad shed dormers, polygonal bay E, flat-roof porch half S facade paired columns + enclosed sunroom E half, 6/6 sash (carriage/barn/secondary separate); photo S elevation porch/dormers
EV='Sec7: 1912 Craftsman primary dwelling 2st clapboard white w/ red composition roof, multi-gable clipped ends deep eaves purlins, 3 brick chimneys, 2 broad shed dormers, polygonal bay E, flat-roof porch half S facade paired columns + enclosed sunroom E half, 6/6 sash (carriage/barn/secondary separate); photo S elevation porch/dormers'
FP='Queue footprint 532m2 height 5.437608242034912 floors None score 55.0 front azimuth 180 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.55, 0.25, 0.2),trim=(0.94, 0.92, 0.86),accent=(0.3, 0.26, 0.22))

EAVE=5.6; TOTAL=8.4; AZ=180
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.0,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.5,2.2,3.0,4,roof_mat='trim')
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,3,TOTAL)
bay_front(b,FRONT,2,EAVE,side=0.85,size=2.6)
# Independent review fix (separate reviewer, did not sculpt): broad shed dormers/flat porch/sunroom undersized; enlarged dormers, paired-column porch and enclosed sunroom bay; held confirmed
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
dormers_front(b,FRONT,2,EAVE,TOTAL+0.3); porch_front(b,FRONT,0.55,2.5,3.1,5,roof_mat='trim'); bay_front(b,FRONT,1,3.2,side=0.86,size=3.4); chimneys(b,3,TOTAL+0.4)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=None,held=True,held_reason='Footprint 532m2 L-plan 28x27m vs primary dwelling mass in photos/Sec7; merges secondary farm mass, needs rematch/split',mismatch='footprint-oversize',az=35,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
