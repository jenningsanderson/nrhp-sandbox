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
 {'gersId':'d2acad44-73e7-4603-96a5-8b5f63f2280a','version':1,
  'outline':[[-117.2294415,45.3508465],[-117.2294471,45.3509542],[-117.2296059,45.3509501],[-117.2296026,45.3508871],[-117.2296554,45.3508857],[-117.2296498,45.3507784],[-117.2296066,45.3507795],[-117.2296027,45.3507057],[-117.2293482,45.3507122],[-117.2293553,45.3508487],[-117.2294415,45.3508465]]},
]
footprints.use(FOOTPRINTS, name='First Bank of Joseph')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='78002324'
# First Bank of Joseph, Joseph — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: 1887 First Bank of Joseph 2st High Victorian Italianate 25x91ft, stilted flat arches 1st, rectangular arches moldings 2nd, metal bracket cornice, belt course, truncated S/W corner entrance cast-iron crocketed columns portico; photos to verify material/corner
EV='Sec7: 1887 First Bank of Joseph 2st High Victorian Italianate 25x91ft, stilted flat arches 1st, rectangular arches moldings 2nd, metal bracket cornice, belt course, truncated S/W corner entrance cast-iron crocketed columns portico; photos to verify material/corner'
FP='Queue footprint 498m2 height None floors None score 55.0 front azimuth 225 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.76, 0.64, 0.45),roof=(0.3, 0.26, 0.22),trim=(0.94, 0.92, 0.86),accent=(0.3, 0.26, 0.22))

EAVE=7.0; TOTAL=7.8; AZ=225
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=3.2,w=1.0,arch=True,storefront=True,win_h=1.5)
band(b,3.4,3.8,'trim',0.16)
band(b,6.4,7.0,'trim',0.2)
columns_front(b,FRONT,2,3.4,1.4,0.2)
# Independent review fix (separate reviewer, did not sculpt): truncated corner entrance portico with cast-iron columns missing; added corner columns/portico slab, bracket cornice and belt course; held confirmed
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
columns_front(b,FRONT,2,3.6,1.9,0.18); _fb(0.08,1.2,3.6,2.4,3.55,3.95,'trim'); band(b,6.35,7.05,'trim',0.26); panels(b,FRONT,5,0.5,3.2,w=1.3,arch=True,door_at=0)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=None,held=True,held_reason='Footprint 498m2 stepped 24x27.5m vs nomination 25x91ft (211m2); merges adjacent masses, needs rematch',mismatch='footprint-oversize',az=350,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
