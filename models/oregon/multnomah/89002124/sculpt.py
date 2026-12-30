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
 {'gersId':'41cb078b-15b3-4a13-a504-7a63af51e0d3','version':1,
  'outline':[[-122.6803816,45.5271999],[-122.6807732,45.5271946],[-122.6807655,45.5269146],[-122.6803738,45.5269199],[-122.6803816,45.5271999]]},
]
footprints.use(FOOTPRINTS, name='Honeyman Hardware Company Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='89002124'
# Honeyman Hardware Company Building, Portland — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: Honeyman complex whole 200x200ft block: 1903 1st brick stable, 1912 7st RC warehouse deep-red basketweave brick 6 bays tripartite windows base/shaft/cornice-attic penthouses+water tank, 1920 retail S; footprint is only part; photos to verify which mass
EV='Sec7: Honeyman complex whole 200x200ft block: 1903 1st brick stable, 1912 7st RC warehouse deep-red basketweave brick 6 bays tripartite windows base/shaft/cornice-attic penthouses+water tank, 1920 retail S; footprint is only part; photos to verify which mass'
FP='Queue footprint 952m2 height 10.5 floors 2 score 55.0 front azimuth 0 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.48, 0.26, 0.2),roof=(0.3, 0.26, 0.22),trim=(0.72, 0.7, 0.66),accent=(0.3, 0.26, 0.22))

EAVE=23.0; TOTAL=24.0; AZ=0
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,7,EAVE,spacing=4.2,w=1.5,arch=False,storefront=False,win_h=1.5)
band(b,3.4,3.9,'trim',0.16)
band(b,21.8,23.0,'trim',0.18)
# Independent review fix (separate reviewer, did not sculpt): warehouse penthouses/water tank and tripartite bays missing on fragment footprint; added penthouse, water tank, cornice-attic band and tripartite panels; held confirmed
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
_fb(0.5,-5.0,10.0,6.0,EAVE,EAVE+2.2,'wall'); _x,_y=_fp(0.82,-4.0); prism(b,_x,_y,1.8,EAVE+2.6,EAVE+5.2,'accent',n=12); cone(b,_x,_y,2.0,EAVE+5.2,EAVE+6.2,'roof',n=12); panels(b,FRONT,6,4.2,7.2,w=2.2); band(b,21.7,23.05,'trim',0.26)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=None,held=True,held_reason='Footprint 952m2 31x31m h10.5/2fl is only a fragment of 200x200ft complex (7st warehouse+stable+retail); needs rematch/split by mass',mismatch='footprint-fragment',az=215,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
