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
 {'gersId':'d1005e1e-9fc6-4661-813a-8a7cf7e4578d','version':1,
  'outline':[[-122.6846096,45.5225857],[-122.6844758,45.5228376],[-122.685111,45.5228259],[-122.6851656,45.5227306],[-122.6847934,45.5226336],[-122.6846096,45.5225857]]},
]
footprints.use(FOOTPRINTS, name='Cotillion Hall')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='79002130'
# Cotillion Hall, Portland — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: 1914 Cotillion Hall 3st+balcony trapezoidal dark-red brick Renaissance, N Burnside 9 bays pilasters round-arch 3rd windows, end pavilions paneled parapets, sloped parapet eyebrow dormers standing-seam, belt course, W entry vaulted canopy; photos N/W elevations arches/pavilion/canopy
EV='Sec7: 1914 Cotillion Hall 3st+balcony trapezoidal dark-red brick Renaissance, N Burnside 9 bays pilasters round-arch 3rd windows, end pavilions paneled parapets, sloped parapet eyebrow dormers standing-seam, belt course, W entry vaulted canopy; photos N/W elevations arches/pavilion/canopy'
FP='Queue footprint 952m2 height 15.4 floors 3 score 55.0 front azimuth 0 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.42, 0.24, 0.2),roof=(0.4, 0.42, 0.44),trim=(0.72, 0.7, 0.66),accent=(0.3, 0.26, 0.22))

EAVE=13.8; TOTAL=15.2; AZ=0
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,3,EAVE,spacing=3.8,w=1.3,arch=True,storefront=True,win_h=2.0)
band(b,4.4,4.8,'trim',0.16)
crests(b,FRONT,EAVE,7)
awning_front(b,FRONT,3.6,0.3,2.0)
# Independent review fix (separate reviewer, did not sculpt): end pavilions, eyebrow dormers and W entry canopy missing; added pavilion parapets, dormer row and vaulted-entry canopy block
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
crests(b,FRONT,EAVE,7); dormers_front(b,FRONT,5,EAVE-0.6,TOTAL+0.4); _fb(0.08,1.4,4.4,2.8,3.4,3.85,'accent'); _cols(2,3.4,2.5,0.14,0.2); band(b,11.8,12.3,'trim',0.2)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=None,held=False,held_reason=None,mismatch=None,az=215,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
