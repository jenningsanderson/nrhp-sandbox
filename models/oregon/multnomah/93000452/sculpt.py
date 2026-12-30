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
 {'gersId':'729f00ff-bb01-4bf2-8f9a-308f49363898','version':1,
  'outline':[[-122.69426,45.5288073],[-122.6944044,45.5288043],[-122.6943943,45.5285265],[-122.694251,45.5285299],[-122.6942576,45.5286734],[-122.6941679,45.5286744],[-122.6941642,45.5285306],[-122.6940221,45.5285337],[-122.6940226,45.5285453],[-122.694032,45.5287595],[-122.6940102,45.5287767],[-122.6940118,45.5288105],[-122.6941752,45.5288071],[-122.6941749,45.5287892],[-122.6941873,45.5287805],[-122.6942498,45.52878],[-122.694259,45.5287894],[-122.69426,45.5288073]]},
]
footprints.use(FOOTPRINTS, name='American Apartment Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='93000452'
# American Apartment Building, Portland — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: 1911 5st+basement H-plan red brick, rusticated base/1st story, belt courses at 2nd+5th, brick parapet (cornice removed), paired polygonal bays + balconies fl2-4 and larger 5th balcony, S Johnson St courtyard entry, W 21st Ave; photos W/S elevations, bays/balconies, light belt bands
EV='Sec7: 1911 5st+basement H-plan red brick, rusticated base/1st story, belt courses at 2nd+5th, brick parapet (cornice removed), paired polygonal bays + balconies fl2-4 and larger 5th balcony, S Johnson St courtyard entry, W 21st Ave; photos W/S elevations, bays/balconies, light belt bands'
FP='Queue footprint 772m2 height 18.6 floors 6 score 55.0 front azimuth 180 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.3, 0.26, 0.22),trim=(0.88, 0.84, 0.76),accent=(0.3, 0.26, 0.22))

EAVE=16.8; TOTAL=17.6; AZ=180
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,5,EAVE,spacing=3.2,w=1.1,arch=False,storefront=False,win_h=1.5)
band(b,0,3.2,'stone',0.14)
band(b,3.2,3.7,'trim',0.16)
band(b,13.6,14.1,'trim',0.16)
bay_front(b,FRONT,5,EAVE,side=0.22,size=3.0)
bay_front(b,FRONT,5,EAVE,side=0.78,size=3.0)
balconies_front(b,FRONT,5,EAVE,3)
# Independent review fix (separate reviewer, did not sculpt): paired bays/balconies not legible on render2 elevation; added balcony slabs/rails at both bay positions floors 2-5 and courtyard entry canopy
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
balconies_front(b,FRONT,5,EAVE,2); bay_front(b,FRONT,5,EAVE,side=0.22,size=3.4); bay_front(b,FRONT,5,EAVE,side=0.78,size=3.4); _fb(0.5,0.9,3.2,1.8,3.1,3.35,'accent')

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=None,held=False,held_reason=None,mismatch=None,az=35,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
