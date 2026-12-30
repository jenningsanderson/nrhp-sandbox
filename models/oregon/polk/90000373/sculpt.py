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
 {'gersId':'0eb520d0-def9-4e09-b34f-d96180388e10','version':4,
  'outline':[[-123.2067236,45.0538779],[-123.2065199,45.053882],[-123.2065247,45.0540013],[-123.2067283,45.0539972],[-123.2067236,45.0538779]]},
]
footprints.use(FOOTPRINTS, name='Domes, Walter J., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='90000373'
# Domes, Walter J., House, Rickreall — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: 1919 Craftsman 2.5st+basement square plan truncated hip, dormers all 4 elevations, large rounded wraparound porch N+W balustrade elephantine columns brick bases half-round pediments, porte cochere N, white w/ blue+burgundy trim (orig gray/white), front W; photos to verify porch/dormers
EV='Sec7: 1919 Craftsman 2.5st+basement square plan truncated hip, dormers all 4 elevations, large rounded wraparound porch N+W balustrade elephantine columns brick bases half-round pediments, porte cochere N, white w/ blue+burgundy trim (orig gray/white), front W; photos to verify porch/dormers'
FP='Queue footprint 213m2 height 7.101170539855957 floors None score 55.0 front azimuth 270 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.45, 0.4, 0.34),trim=(0.35, 0.4, 0.6),accent=(0.4, 0.15, 0.2))

EAVE=6.8; TOTAL=9.8; AZ=270
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,2,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.95,2.4,3.2,6)
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,1,TOTAL)
# Independent review fix (separate reviewer, did not sculpt): rounded wraparound porch, porte cochere, half-round pediments and dormers on all elevations missing; added porch/porte-cochere block, pediment and dormers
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
porch_front(b,FRONT,0.97,2.7,3.3,7); _fb(0.5,3.4,5.2,3.4,3.05,3.35,'roof'); _cols(2,3.05,4.9,0.3,0.3); pediment_front(b,FRONT,3.3,4.6,0.34,2.6); dormers_front(b,FRONT,3,EAVE,TOTAL+0.3)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=None,held=False,held_reason=None,mismatch=None,az=305,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
