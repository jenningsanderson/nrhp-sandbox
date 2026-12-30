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
 {'gersId':'b1f75ab5-d324-4635-b733-d1e6be6de796','version':3,
  'outline':[[-122.8769393,42.3250759],[-122.877048,42.3251904],[-122.8771117,42.3251571],[-122.876931,42.3249667],[-122.8768026,42.3248314],[-122.8764709,42.3244818],[-122.8763133,42.3245642],[-122.876333,42.3245849],[-122.8764215,42.3246781],[-122.8762663,42.3247592],[-122.8765001,42.3250056],[-122.8764816,42.3250153],[-122.8766299,42.3251716],[-122.8767737,42.3250964],[-122.8768156,42.3251405],[-122.8769393,42.3250759]]},
]
footprints.use(FOOTPRINTS, name='Fluhrer Bakery Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='83002152'
# Fluhrer Bakery Building, Medford — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: Fluhrer Bakery Art Deco 1-2st RC white stucco main 178x110ft + boiler L NW + SE extension, NE Holly facade fluted pilasters finials chevron parapet vertical scoring, plate-glass bays, 1933+1941 sections setback; photos to verify
EV='Sec7: Fluhrer Bakery Art Deco 1-2st RC white stucco main 178x110ft + boiler L NW + SE extension, NE Holly facade fluted pilasters finials chevron parapet vertical scoring, plate-glass bays, 1933+1941 sections setback; photos to verify'
FP='Queue footprint 2222m2 height 4.255404949188232 floors None score 55.0 front azimuth 55 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.9, 0.87, 0.82),roof=(0.3, 0.26, 0.22),trim=(0.72, 0.7, 0.66),accent=(0.35, 0.4, 0.42))

EAVE=6.4; TOTAL=7.2; AZ=55
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=4.4,w=1.8,arch=False,storefront=False,win_h=1.8)
band(b,5.7,6.4,'accent',0.16)
crests(b,FRONT,EAVE,8)
# Independent review fix (separate reviewer, did not sculpt): render2 top-down roof, NE facade pilasters/finials/chevron parapet illegible; render3 NE front, added pilasters, finial crests and plate-glass bays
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
_pil(10,0,EAVE,0.45); crests(b,FRONT,EAVE,9); panels(b,FRONT,8,0.4,3.4,w=2.4); band(b,5.6,6.45,'accent',0.22)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=None,held=False,held_reason=None,mismatch=None,az=160,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
