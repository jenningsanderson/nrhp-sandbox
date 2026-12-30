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
 {'gersId':'fae0496e-4b94-4f9c-b790-cf79d4c51c4b','version':1,
  'outline':[[-122.7097223,45.5313616],[-122.709786,45.5313859],[-122.7098509,45.5313014],[-122.7097831,45.5312753],[-122.709799,45.5312554],[-122.7097269,45.5312274],[-122.709711,45.5312493],[-122.7096488,45.531225],[-122.7096448,45.5312309],[-122.7095473,45.5311946],[-122.7095182,45.5312334],[-122.7094842,45.5312203],[-122.7094696,45.5312382],[-122.7095077,45.5312522],[-122.7095051,45.5312562],[-122.7095985,45.5312925],[-122.7095839,45.5313114],[-122.7096461,45.5313357],[-122.7096435,45.5313396],[-122.709652,45.5313424],[-122.7096427,45.5313553],[-122.7096504,45.5313738],[-122.7096757,45.5313801],[-122.7096993,45.5313768],[-122.7097099,45.5313628],[-122.7097184,45.5313666],[-122.7097223,45.5313616]]},
]
footprints.use(FOOTPRINTS, name='Braly, J. C., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='91000132'
# Braly, J. C., House, Portland — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: 1926 Georgian Colonial brick 2st+attic+daylight basement, formal symmetrical main block + 1st garage wing, 2st entrance porch 4 Corinthian columns + pediment w/ shield window, Palladian window over entry, white woodwork/shutters, fanlights in gable ends, polygonal sunroom rear; photo W elevation portico/pediment
EV='Sec7: 1926 Georgian Colonial brick 2st+attic+daylight basement, formal symmetrical main block + 1st garage wing, 2st entrance porch 4 Corinthian columns + pediment w/ shield window, Palladian window over entry, white woodwork/shutters, fanlights in gable ends, polygonal sunroom rear; photo W elevation portico/pediment'
FP='Queue footprint 298m2 height 6.1 floors 2 score 55.0 front azimuth 240 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.45, 0.4, 0.34),trim=(0.94, 0.92, 0.86),accent=(0.3, 0.26, 0.22))

EAVE=6.8; TOTAL=9.6; AZ=240
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,2,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.5)
columns_front(b,FRONT,4,EAVE,2.0,0.42)
pediment_front(b,FRONT,EAVE,TOTAL,0.46,1.2)
band(b,6.3,6.8,'trim',0.16)
chimneys(b,2,TOTAL+0.2)
# Independent review fix (separate reviewer, did not sculpt): two-story Corinthian portico/pediment hidden on rear render; render3 west front, enlarged columns/pediment and Palladian window, garage wing retained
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
columns_front(b,FRONT,4,EAVE,2.4,0.46); pediment_front(b,FRONT,EAVE,TOTAL+0.2,0.5,1.5); _fb(0.5,0.18,1.5,0.16,4.2,6.2,'glass')

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=None,held=False,held_reason=None,mismatch=None,az=335,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
