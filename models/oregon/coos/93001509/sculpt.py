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
 {'gersId':'75dd8fce-5934-4c5f-a731-e28e45eeecd8','version':1,
  'outline':[[-124.2135927,43.3680399],[-124.2132182,43.3680399],[-124.2132182,43.3683152],[-124.2135928,43.3683152],[-124.2135927,43.3680399]]},
]
footprints.use(FOOTPRINTS, name='Koski Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='93001509'
# Koski Building, Coos Bay — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: Koski 1926 2st+mezzanine RC stucco 50x100ft lot E front Broadway, triple brackets pseudo-tile trim, centered flat arch KOSKI BLDG, 2ft parapet, diagonal storefront entrances, mezzanine window band, 8/1 sash, party wall Tioga Hotel N; photos to verify
EV='Sec7: Koski 1926 2st+mezzanine RC stucco 50x100ft lot E front Broadway, triple brackets pseudo-tile trim, centered flat arch KOSKI BLDG, 2ft parapet, diagonal storefront entrances, mezzanine window band, 8/1 sash, party wall Tioga Hotel N; photos to verify'
FP='Queue footprint 928m2 height None floors None score 55.0 front azimuth 90 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.85, 0.8, 0.7),roof=(0.3, 0.26, 0.22),trim=(0.72, 0.7, 0.66),accent=(0.3, 0.26, 0.22))

EAVE=9.6; TOTAL=10.4; AZ=90
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,3,EAVE,spacing=3.6,w=1.1,arch=False,storefront=True,win_h=1.5)
band(b,3.2,3.7,'trim',0.16)
band(b,8.8,9.6,'accent',0.18)
crests(b,FRONT,EAVE,4)
# Independent review fix (separate reviewer, did not sculpt): east front mezzanine band, centered KOSKI arch panel and diagonal entries not legible; added mezzanine glazing, arch panel, brackets and storefront; held confirmed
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
panels(b,FRONT,5,3.5,5.1,w=1.7); _fb(0.5,0.22,4.6,0.4,7.6,9.3,'trim'); panels(b,FRONT,3,0.3,3.3,w=2.3,door_at=1); crests(b,FRONT,EAVE,5); band(b,8.7,9.65,'accent',0.24)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=None,held=True,held_reason='Footprint 928m2 square 30.3x30.4m vs nomination 50x100ft lot (464m2); merges Tioga Hotel/adjacent mass N, needs rematch/split',mismatch='footprint-oversize',az=125,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
