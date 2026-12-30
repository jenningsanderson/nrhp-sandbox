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
 {'gersId':'0918a2f0-ce77-43d2-8650-a3efa0a814c2','version':2,
  'outline':[[-121.3207296,44.0574104],[-121.3207307,44.0574094],[-121.3207776,44.0574352],[-121.3208189,44.0573965],[-121.3208368,44.0574064],[-121.3208996,44.0573475],[-121.3208085,44.0572973],[-121.3208409,44.057267],[-121.3207789,44.0572328],[-121.3207156,44.0572922],[-121.3207478,44.0573099],[-121.3207417,44.0573157],[-121.3205962,44.0572355],[-121.3205281,44.0572993],[-121.3207296,44.0574104]]},
]
footprints.use(FOOTPRINTS, name='Hamilton, Benjamin, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='00000228'
# Hamilton, Benjamin, House, Bend — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: Craftsman double-front-gable bungalow clapboard, A-frame eave brackets exposed rafter tails front porch, blond brick chimney, large triplet windows 12/1 flanked 6/1, 9/1 sash, garage rear separate 12x18ft; photos to verify front
EV='Sec7: Craftsman double-front-gable bungalow clapboard, A-frame eave brackets exposed rafter tails front porch, blond brick chimney, large triplet windows 12/1 flanked 6/1, 9/1 sash, garage rear separate 12x18ft; photos to verify front'
FP='Queue footprint 329m2 height 6.138310432434082 floors None score 55.0 front azimuth 270 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.74, 0.68, 0.58),roof=(0.45, 0.4, 0.34),trim=(0.94, 0.92, 0.86),accent=(0.3, 0.26, 0.22))

EAVE=3.4; TOTAL=6.4; AZ=270
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL)
openings(b,FRONT,1,EAVE,spacing=3.0,w=1.2,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.6,2.0,2.9,3)
pediment_front(b,FRONT,EAVE,TOTAL,0.55,0.8)
chimneys(b,1,TOTAL+0.3)
# Independent review fix (separate reviewer, did not sculpt): double front gables and porch hidden under roof mass; added twin gable pediments, front porch and tall blond-brick chimney; held confirmed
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
pediment_front(b,FRONT,EAVE,TOTAL+0.3,0.62,1.1); porch_front(b,FRONT,0.66,2.3,3.0,4); chimneys(b,1,TOTAL+0.9); panels(b,FRONT,3,0.9,2.7,w=1.5)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=None,held=True,held_reason='Footprint 329m2 complex diagonal 29.7x22.4m vs bungalow (basement 23.5x26.5ft) + separate garage; merges house/garage/adjacent, needs rematch/split',mismatch='footprint-oversize',az=305,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
