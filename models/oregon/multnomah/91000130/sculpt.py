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
 {'gersId':'265cdcf4-abbc-4b69-b135-c14461ac949c','version':3,
  'outline':[[-122.6741979,45.4696834],[-122.6740892,45.4696833],[-122.6740889,45.4697884],[-122.6742938,45.4697887],[-122.6742942,45.4696335],[-122.674198,45.4696334],[-122.6741979,45.4696834]]},
]
footprints.use(FOOTPRINTS, name='Cardwell--Parrish House')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='91000130'
# Cardwell--Parrish House, Portland — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: 1888 Queen Anne/Stick 2.5st+attic+basement 30x55ft, irregular gables/hips, 2+3st polygonal towers N+E, wraparound veranda 1st+2nd turned posts, shingle upper/shiplap 1st, corbelled chimney center, stained glass, front N; photo E elevation towers/veranda
EV='Sec7: 1888 Queen Anne/Stick 2.5st+attic+basement 30x55ft, irregular gables/hips, 2+3st polygonal towers N+E, wraparound veranda 1st+2nd turned posts, shingle upper/shiplap 1st, corbelled chimney center, stained glass, front N; photo E elevation towers/veranda'
FP='Queue footprint 229m2 height 5.112215518951416 floors None score 55.0 front azimuth 0 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.7, 0.62, 0.5),roof=(0.36, 0.34, 0.34),trim=(0.94, 0.92, 0.86),accent=(0.3, 0.26, 0.22))

EAVE=6.6; TOTAL=10.2; AZ=0
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,2,EAVE,spacing=3.0,w=1.0,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.9,2.0,3.0,6)
tower_corner(b,FRONT,side=1,size=3.4,h=9.2,roof_h=2.2,octagon=True)
tower_corner(b,FRONT,side=-1,size=3.0,h=7.6,roof_h=1.9,octagon=True)
chimneys(b,1,TOTAL+0.4)
band(b,3.2,3.5,'trim',0.14)
# Independent review fix (separate reviewer, did not sculpt): only one tower and flat porch slab read in render2; added second-story veranda rail/posts, cross-gable pediment and enlarged towers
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
porch_front(b,FRONT,0.94,2.3,3.1,7); _rail(4.05,2.1,0.9); _cols(6,6.1,2.1,0.9,0.14); pediment_front(b,FRONT,EAVE,TOTAL+0.2,0.4,0.9); tower_corner(b,FRONT,side=1,size=3.8,h=9.4,roof_h=2.4,octagon=True)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=None,held=False,held_reason=None,mismatch=None,az=215,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
