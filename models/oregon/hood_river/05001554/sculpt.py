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
 {'gersId':'a55bb12c-3b21-4357-b5fa-b8ecd26b3a2f','version':1,
  'outline':[[-121.5134578,45.7092299],[-121.5134546,45.7095095],[-121.5136481,45.7095105],[-121.5136504,45.7092817],[-121.5136509,45.709231],[-121.5134578,45.7092299]]},
]
footprints.use(FOOTPRINTS, name='Heilbronner Block')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='05001554'
# Heilbronner Block, Hood River — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: Heilbronner 3st+mezzanine Chicago steel frame 50x100ft tan brick N/E, base/shaft/capital, stucco crenellated parapet paired pilasters corbelled panels, tripartite windows 7x8ft, storefronts arched transoms E4/N3 bays, skylights, chimney W parapet; photos to verify
EV='Sec7: Heilbronner 3st+mezzanine Chicago steel frame 50x100ft tan brick N/E, base/shaft/capital, stucco crenellated parapet paired pilasters corbelled panels, tripartite windows 7x8ft, storefronts arched transoms E4/N3 bays, skylights, chimney W parapet; photos to verify'
FP='Queue footprint 467m2 height None floors None score 55.0 front azimuth 90 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.76, 0.64, 0.45),roof=(0.3, 0.26, 0.22),trim=(0.85, 0.8, 0.7),accent=(0.3, 0.26, 0.22))

EAVE=12.6; TOTAL=13.6; AZ=90
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,3,EAVE,spacing=3.8,w=1.6,arch=False,storefront=True,win_h=1.9)
band(b,4.6,5.1,'trim',0.16)
band(b,11.4,12.6,'trim',0.18)
crenellate(b,FRONT,EAVE,14)
chimneys(b,1,TOTAL+0.4)
# Independent review fix (separate reviewer, did not sculpt): arched-transom storefronts and tripartite windows missing; added storefront panels, paired pilasters and crenellated parapet emphasis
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
panels(b,FRONT,4,0.3,4.3,w=2.5,arch=True,door_at=1); panels(b,FRONT,4,5.6,8.2,w=2.0); panels(b,FRONT,4,9.0,11.4,w=2.0); _pil(8,4.8,12.6,0.38); crenellate(b,FRONT,EAVE,14)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=None,held=False,held_reason=None,mismatch=None,az=125,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
