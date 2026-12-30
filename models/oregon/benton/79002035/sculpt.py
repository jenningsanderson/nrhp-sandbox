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
 {'gersId':'49568af9-4e75-4264-98de-4d0b1cb0bc68','version':1,
  'outline':[[-123.2597927,44.5630714],[-123.2597226,44.5632089],[-123.2600899,44.5633039],[-123.2601599,44.5631663],[-123.2597927,44.5630714]]},
]
footprints.use(FOOTPRINTS, name='Benton County State Bank Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='79002035'
# Benton County State Bank Building, Corvallis — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: 2st Richardsonian buff pressed brick 57x101ft, rock-cut stone trim, rounded projecting corner bay entrance w/ granite columns, round-arch ground openings, trabeated 2nd, corbelled arcade + shallow parapet, belt courses, 4-bay 2nd St / 7-bay Madison; photos SW corner round bay, arches, arcade
EV='Sec7: 2st Richardsonian buff pressed brick 57x101ft, rock-cut stone trim, rounded projecting corner bay entrance w/ granite columns, round-arch ground openings, trabeated 2nd, corbelled arcade + shallow parapet, belt courses, 4-bay 2nd St / 7-bay Madison; photos SW corner round bay, arches, arcade'
FP='Queue footprint 504m2 height None floors 2 score 55.0 front azimuth 200 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.76, 0.64, 0.45),roof=(0.3, 0.26, 0.22),trim=(0.8, 0.76, 0.68),accent=(0.3, 0.26, 0.22))

EAVE=8.2; TOTAL=9.0; AZ=200
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.3,arch=True,storefront=True,win_h=1.5)
band(b,3.9,4.3,'trim',0.16)
band(b,7.5,8.2,'trim',0.18)
tower_corner(b,FRONT,side=-1,size=3.4,h=EAVE,roof_h=0.4,octagon=True)
columns_front(b,FRONT,2,3.8,1.4,0.18)
# Independent review fix (separate reviewer, did not sculpt): rounded corner entrance bay/granite columns hidden at far end; enlarged corner bay with columns and round-arch arcade panels on both street fronts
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
tower_corner(b,FRONT,side=-1,size=4.2,h=EAVE,roof_h=0.5,octagon=True); columns_front(b,FRONT,2,3.9,1.7,0.2); panels(b,FRONT,7,0.35,3.6,w=1.7,arch=True,door_at=3)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=None,held=False,held_reason=None,mismatch=None,az=15,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
