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
 {'gersId':'84c85a08-453c-4414-a74e-1e6586925637','version':1,
  'outline':[[-122.6052196,45.513002],[-122.6052234,45.5130998],[-122.6053946,45.5130974],[-122.605395,45.5130788],[-122.6054256,45.513078],[-122.6054241,45.5130222],[-122.6053921,45.513023],[-122.6053922,45.5129995],[-122.6052196,45.513002]]},
]
footprints.use(FOOTPRINTS, name='Cobb, Samuel, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='99000607'
# Cobb, Samuel, House, Portland — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: 1911 Craftsman 2.5st weatherboard/shingled half-story ground plan 60.5x53ft, gabled wall dormer over W entrance, gabled pavilion+sunporch/balcony S, 3-bay entrance porch, pedimented gables wide eaves brackets bargeboards, oriel, 4 ashlar chimneys; photos W front + S pavilion/balcony
EV='Sec7: 1911 Craftsman 2.5st weatherboard/shingled half-story ground plan 60.5x53ft, gabled wall dormer over W entrance, gabled pavilion+sunporch/balcony S, 3-bay entrance porch, pedimented gables wide eaves brackets bargeboards, oriel, 4 ashlar chimneys; photos W front + S pavilion/balcony'
FP='Queue footprint 161m2 height 8.2 floors 2 score 55.0 front azimuth 270 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.62, 0.54, 0.44),roof=(0.45, 0.4, 0.34),trim=(0.94, 0.92, 0.86),accent=(0.3, 0.26, 0.22))

EAVE=6.8; TOTAL=10.4; AZ=270
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL)
openings(b,FRONT,2,EAVE,spacing=3.0,w=1.0,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.72,2.2,3.2,4)
pediment_front(b,FRONT,EAVE,TOTAL,0.5,0.8)
dormers_front(b,FRONT,1,EAVE,TOTAL)
chimneys(b,2,TOTAL+0.3)
# Independent review fix (separate reviewer, did not sculpt): render2 rear plain block; W entrance gabled dormer, 3-bay porch, south pavilion/balcony and four ashlar chimneys added/emphasized; held confirmed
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
porch_front(b,FRONT,0.78,2.5,3.4,5); pediment_front(b,FRONT,EAVE,TOTAL+0.2,0.46,1.0); dormers_front(b,FRONT,1,EAVE,TOTAL+0.3); balconies_front(b,FRONT,2,6.4,1); chimneys(b,4,TOTAL+0.5,mat='stone')

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=None,held=True,held_reason='Footprint 161m2 vs nomination ground plan 60.5x53ft (297m2); fragment of house, needs rematch',mismatch='footprint-fragment',az=305,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
