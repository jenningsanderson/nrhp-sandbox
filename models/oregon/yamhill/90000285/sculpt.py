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
 {'gersId':'63179617-e6dc-4a07-b1a3-dc61d31543ed','version':4,
  'outline':[[-123.2888724,45.2310264],[-123.2888722,45.2310226],[-123.2890436,45.2310177],[-123.2890387,45.2309347],[-123.2889263,45.2309379],[-123.2889269,45.2309493],[-123.2887743,45.2309537],[-123.2887787,45.2310291],[-123.2888724,45.2310264]]},
]
footprints.use(FOOTPRINTS, name='Cate, Asa F., Farm Ensemble')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='90000285'
# Cate, Asa F., Farm Ensemble, McMinnville — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: Cate farm ensemble; house 2st balloon-frame T-plan gable boxed eaves shiplap, 2 brick chimneys, small 1-bay hipped porch on E facade chamfered posts/turned balustrade, bulls-eye window above porch, 1/1 sash (woodshed/barn separate); photos E facade porch/bulls-eye, S elevation
EV='Sec7: Cate farm ensemble; house 2st balloon-frame T-plan gable boxed eaves shiplap, 2 brick chimneys, small 1-bay hipped porch on E facade chamfered posts/turned balustrade, bulls-eye window above porch, 1/1 sash (woodshed/barn separate); photos E facade porch/bulls-eye, S elevation'
FP='Queue footprint 180m2 height 4.466159820556641 floors None score 55.0 front azimuth 90 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.66, 0.6, 0.52),roof=(0.45, 0.4, 0.34),trim=(0.94, 0.92, 0.86),accent=(0.3, 0.26, 0.22))

EAVE=5.8; TOTAL=8.2; AZ=90
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL)
openings(b,FRONT,2,EAVE,spacing=3.0,w=1.0,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.3,1.7,2.9,2)
chimneys(b,2,TOTAL+0.2)
# Independent review fix (separate reviewer, did not sculpt): east facade small hipped porch and bulls-eye window missing; added 1-bay porch, round window and second brick chimney emphasis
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
porch_front(b,FRONT,0.34,1.9,3.0,3); _fb(0.5,0.16,0.8,0.16,4.5,5.3,'glass'); chimneys(b,2,TOTAL+0.45)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=None,held=False,held_reason=None,mismatch=None,az=125,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
