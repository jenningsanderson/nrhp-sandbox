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
 {'gersId':'3c826b55-ab9b-4f72-8aca-5fa0b261ae8e','version':4,
  'outline':[[-121.1871868,45.5974646],[-121.1869669,45.597367],[-121.1869133,45.5974271],[-121.1871332,45.5975209],[-121.1871868,45.5974646]]},
]
footprints.use(FOOTPRINTS, name='Humason, Orlando, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='91000809'
# Humason, Orlando, House, The Dalles — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: Humason 1860 1.5st Gothic Revival cottage steep gable intersecting front gables, full-width front porch + upper veranda spindle railing 6 columns, pointed-arch entry+gable portal, cedar siding (orig board&batten), 2 ridge brick chimneys, rear lean-to, front W; photos to verify
EV='Sec7: Humason 1860 1.5st Gothic Revival cottage steep gable intersecting front gables, full-width front porch + upper veranda spindle railing 6 columns, pointed-arch entry+gable portal, cedar siding (orig board&batten), 2 ridge brick chimneys, rear lean-to, front W; photos to verify'
FP='Queue footprint 155m2 height 6.568168640136719 floors None score 55.0 front azimuth 240 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.45, 0.4, 0.34),trim=(0.94, 0.92, 0.86),accent=(0.3, 0.26, 0.22))

EAVE=4.6; TOTAL=7.8; AZ=240
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL)
openings(b,FRONT,2,EAVE,spacing=2.9,w=1.0,arch=True,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.95,1.8,2.7,6)
balconies_front(b,FRONT,2,5.4,3)
pediment_front(b,FRONT,EAVE,TOTAL,0.36,0.7)
chimneys(b,2,TOTAL+0.2)
# Independent review fix (separate reviewer, did not sculpt): upper veranda rail/posts and pointed-arch gable portal missing, porch slabs floating; added veranda rail/posts, front gable pediment and porch columns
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
porch_front(b,FRONT,0.97,2.1,2.8,7); _rail(3.75,1.95,0.93); _cols(6,5.35,1.95,0.93,0.13); pediment_front(b,FRONT,EAVE,TOTAL+0.35,0.34,0.9); _fb(0.5,0.18,1.0,0.16,0.05,2.6,'door')

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=None,held=False,held_reason=None,mismatch=None,az=335,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
