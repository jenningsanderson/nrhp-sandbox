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
 {'gersId':'da6acccf-e3ad-473b-863b-1d9e129e4736','version':1,
  'outline':[[-122.6378485,45.5234957],[-122.6380658,45.5234976],[-122.6380752,45.5229911],[-122.6378593,45.5229883],[-122.6378485,45.5234957]]},
]
footprints.use(FOOTPRINTS, name='Bay E, West Ankeny Car Barns')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='78002307'
# Bay E, West Ankeny Car Barns, Portland — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: 1911 Bay E car barn 1st brick 50x185ft, continuous monitor skylight on truss roof, S face projecting brick courses, metal sash, N end open to Couch St (now enclosed); photos S face arched/monitor profile, long brick side, tall industrial windows
EV='Sec7: 1911 Bay E car barn 1st brick 50x185ft, continuous monitor skylight on truss roof, S face projecting brick courses, metal sash, N end open to Couch St (now enclosed); photos S face arched/monitor profile, long brick side, tall industrial windows'
FP='Queue footprint 953m2 height 7.1 floors 2 score 55.0 front azimuth 180 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.35, 0.32, 0.3),trim=(0.72, 0.7, 0.66),accent=(0.3, 0.26, 0.22))

EAVE=5.6; TOTAL=7.4; AZ=180
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
openings(b,FRONT,1,EAVE,spacing=4.2,w=1.4,arch=False,storefront=False,win_h=2.2)
band(b,5.2,5.6,'trim',0.14)
panels(b,FRONT,5,0.4,3.2,w=2.2,door_at=2)
# Independent review fix (separate reviewer, did not sculpt): barrel roof misstated monitor-skylight truss roof; replaced with low gable planes plus continuous raised monitor with clerestory glazing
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
_gable_overlay(); _ax=b._axis(); _yaw2=math.atan2(_ax[1],_ax[0]); _pr=[(p[0]-b.cx)*_ax[0]+(p[1]-b.cy)*_ax[1] for p in b.pts]; _ln=max(_pr)-min(_pr); b.box('glass',b.cx,b.cy,TOTAL-1.15,TOTAL-0.35,_ln*0.82,3.2,yaw=_yaw2); b.box('roof',b.cx,b.cy,TOTAL-0.35,TOTAL-0.12,_ln*0.86,3.7,yaw=_yaw2)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=None,held=False,held_reason=None,mismatch=None,az=35,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
