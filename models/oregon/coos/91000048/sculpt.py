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
 {'gersId':'7f802703-badf-49f2-ba98-a64c085efbee','version':1,
  'outline':[[-124.2135936,43.368449],[-124.2139792,43.3684464],[-124.2139792,43.3681705],[-124.2135931,43.3681705],[-124.213593,43.3681705],[-124.2135936,43.368449]]},
]
footprints.use(FOOTPRINTS, name='Coke, J. S., Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='91000048'
# Coke, J. S., Building, Coos Bay — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: 1910 Coke Bldg orig 3st 50x100ft yellow California brick S/W, cornice+parapet, belt course, Chicago windows SW, pedimented Ionic portico removed (outline), 1.5st additions N wrapping lots 3/6/7; photos brick window detail, S elevation belt/storefront
EV='Sec7: 1910 Coke Bldg orig 3st 50x100ft yellow California brick S/W, cornice+parapet, belt course, Chicago windows SW, pedimented Ionic portico removed (outline), 1.5st additions N wrapping lots 3/6/7; photos brick window detail, S elevation belt/storefront'
FP='Queue footprint 963m2 height None floors 2 score 55.0 front azimuth 180 (nomination/photo)'
GAPS=['Stepped inset approximates 3st original + 1.5st additions within square merged footprint; exact lot-line split undocumented in footprint', 'Portico removed historically, not modelled as extant', 'Unseen elevations inferred']
b=B(REF,wall=(0.78, 0.66, 0.42),roof=(0.3, 0.26, 0.22),trim=(0.72, 0.7, 0.66),accent=(0.3, 0.26, 0.22))

EAVE=5.0; TOTAL=11.2; AZ=180
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
# custom roof in features below
openings(b,FRONT,1,EAVE,spacing=3.4,w=1.0,arch=False,storefront=True,win_h=1.5)
# stepped massing: 1.5st additions full footprint, 3st original block inset to S portion
_pts=b._offset(-1.6); b.walls(TOTAL-0.8,EAVE,'wall',_pts); _sv=b.pts; b.pts=_pts; flat_roof2(b,TOTAL-0.8); b.pts=_sv
band(b,4.6,5.0,'trim',0.16)
panels(b,FRONT,8,6.2,8.0,w=1.1)
panels(b,FRONT,8,9.0,10.6,w=1.1)
# Independent review fix (separate reviewer, did not sculpt): upper block set back 4.5m as podium misstated flush 3-story street facade with 1.5-story additions; added flush cornice/parapet, belt course and Chicago-window panels on front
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
band(b,9.9,10.6,'trim',0.2); band(b,4.6,5.1,'trim',0.2); panels(b,FRONT,6,6.0,8.1,w=1.7); panels(b,FRONT,6,8.7,10.4,w=1.7); _pil(7,0,10.6,0.4)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=None,held=False,held_reason=None,mismatch=None,az=35,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
