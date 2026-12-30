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
 {'gersId':'4159d7f8-6a92-4ddb-8713-1f5d11aa864c','version':2,
  'outline':[[-122.6455963,45.5275677],[-122.6463785,45.5275691],[-122.6463818,45.5266701],[-122.6455996,45.5266687],[-122.6455963,45.5275677]]},
]
footprints.use(FOOTPRINTS, name='Jantzen Knitting Mills Company Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='91000812'
# Jantzen Knitting Mills Company Building, Portland — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: Jantzen Art Deco 2st RC textured stucco stages 1929 100x180ft +1937 copy +1945, pilasters 20ft steel sash spandrel, zigzag cornice parapet fan/shell panels, Diving Girl medallions corners, sawtooth clerestory roof concealed by parapet, entrance canopies; photos to verify
EV='Sec7: Jantzen Art Deco 2st RC textured stucco stages 1929 100x180ft +1937 copy +1945, pilasters 20ft steel sash spandrel, zigzag cornice parapet fan/shell panels, Diving Girl medallions corners, sawtooth clerestory roof concealed by parapet, entrance canopies; photos to verify'
FP='Queue footprint 6101m2 height 9.092231750488281 floors None score 55.0 front azimuth 180 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.85, 0.8, 0.7),roof=(0.3, 0.26, 0.22),trim=(0.72, 0.7, 0.66),accent=(0.3, 0.45, 0.5))

EAVE=8.6; TOTAL=9.4; AZ=180
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
# custom roof in features below
openings(b,FRONT,2,EAVE,spacing=6.0,w=2.6,arch=False,storefront=False,win_h=2.0)
# sawtooth clerestory ridges behind parapet (concealed in elevation, visible in model top)
for _k in range(6):
 _t=(_k+0.5)/6; _x=b.cx+( _t-0.5)*(max(p[0] for p in b.pts)-min(p[0] for p in b.pts))*0.86; shed(b,_x,b.cy,7.0,(max(p[1] for p in b.pts)-min(p[1] for p in b.pts))*0.9,EAVE+1.1,EAVE+0.2,1,0,mat='roof')
band(b,4.1,4.7,'trim',0.16)
band(b,8.0,8.6,'accent',0.18)
awning_front(b,FRONT,3.4,0.25,1.8)
# Independent review fix (separate reviewer, did not sculpt): sawtooth roof exposed as dark slabs contrary to parapet-concealed clerestory; raised parapet band, corner medallions and entrance canopies added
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
band(b,7.9,9.15,'trim',0.3); _fb(0.04,0.25,1.6,0.35,5.6,7.4,'accent'); _fb(0.96,0.25,1.6,0.35,5.6,7.4,'accent'); awning_front(b,FRONT,3.6,0.3,2.0); _pil(12,0,EAVE,0.45)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=None,held=False,held_reason=None,mismatch=None,az=35,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
