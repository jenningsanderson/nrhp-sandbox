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
 {'gersId':'6b7bd257-2adf-4a2a-9066-0e6ff809e5f3','version':1,
  'outline':[[-122.7175825,45.2524053],[-122.7175539,45.2524381],[-122.7175306,45.2524648],[-122.7175443,45.2524708],[-122.7175489,45.2524656],[-122.7176173,45.2524953],[-122.7177383,45.2523566],[-122.7176066,45.2522993],[-122.717588,45.2523208],[-122.7175679,45.252312],[-122.717513,45.252375],[-122.7175825,45.2524053]]},
]
footprints.use(FOOTPRINTS, name='Barlow, William, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='77001098'
# Barlow, William, House, Canby — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: 1885 High Victorian Italianate 2st clapboard main 35x45ft + 2st ell 20x25ft SE rear, truncated hip roofs, two slant-sided bays flanking entry, bracketed cornice/paneled frieze, segmental windows, added W+N porch with segmental arches; photos front(W) looking NE arched porch/bays, rear ell
EV='Sec7: 1885 High Victorian Italianate 2st clapboard main 35x45ft + 2st ell 20x25ft SE rear, truncated hip roofs, two slant-sided bays flanking entry, bracketed cornice/paneled frieze, segmental windows, added W+N porch with segmental arches; photos front(W) looking NE arched porch/bays, rear ell'
FP='Queue footprint 203m2 height 7.6 floors None score 55.0 front azimuth 250 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.84, 0.8, 0.7),roof=(0.45, 0.4, 0.34),trim=(0.94, 0.92, 0.86),accent=(0.3, 0.26, 0.22))

EAVE=6.6; TOTAL=9.0; AZ=250
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,2,EAVE,spacing=3.0,w=1.0,arch=True,storefront=False,win_h=1.5)
band(b,6.0,6.6,'trim',0.18)
porch_front(b,FRONT,0.85,2.0,3.1,5)
bay_front(b,FRONT,2,EAVE,side=0.2,size=2.6)
bay_front(b,FRONT,2,EAVE,side=0.8,size=2.6)
chimneys(b,2,TOTAL+0.3)
# Independent review fix (separate reviewer, did not sculpt): render2 showed rear long elevation, slant bays/entry porch hidden; render3 front azimuth, enlarged flanking bays and bracketed porch, truncated-hip cap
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
bay_front(b,FRONT,2,EAVE,side=0.18,size=3.2); bay_front(b,FRONT,2,EAVE,side=0.82,size=3.2); porch_front(b,FRONT,0.9,2.3,3.2,6); band(b,6.15,6.6,'trim',0.22)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=None,held=False,held_reason=None,mismatch=None,az=325,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
