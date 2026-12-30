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
 {'gersId':'c925e3c6-876b-4ead-9e5e-fa7cd06da3eb','version':2,
  'outline':[[-123.2328144,44.6560645],[-123.2329358,44.6560417],[-123.2328547,44.6558232],[-123.2327333,44.655846],[-123.2328144,44.6560645]]},
]
footprints.use(FOOTPRINTS, name='Camp Arboretum Sign Shop')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='08000544'
# Camp Arboretum Sign Shop, Corvallis — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: 1936 CCC rustic sign shop 2st wood 80x29.25ft 27ft to apex, gable cedar-shake roof, log-post framing, gray paint blue window framing, plain brick chimney center, N front w/ two 10.5ft sliding doors, 6-light single-hung windows; Photos PDF not digitized stub, photos embedded in Text nomination
EV='Sec7: 1936 CCC rustic sign shop 2st wood 80x29.25ft 27ft to apex, gable cedar-shake roof, log-post framing, gray paint blue window framing, plain brick chimney center, N front w/ two 10.5ft sliding doors, 6-light single-hung windows; Photos PDF not digitized stub, photos embedded in Text nomination'
FP='Queue footprint 250m2 height 4.12468147277832 floors None score 55.0 front azimuth 75 (NE long facade; reviewer corrected from 345 gable end) (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.55, 0.53, 0.5),roof=(0.4, 0.34, 0.28),trim=(0.25, 0.35, 0.55),accent=(0.3, 0.26, 0.22))

EAVE=5.4; TOTAL=8.2; AZ=75
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.0,arch=False,storefront=False,win_h=1.5)
panels(b,FRONT,2,0.1,3.4,w=3.0,doors=[0,1])
chimneys(b,1,TOTAL+0.3)
band(b,0,0.6,'stone',0.1)
# Independent review fix (separate reviewer, did not sculpt): sliding doors were on gable end; Sec7/embedded drawings put two 10.5ft sliding doors on north long facade - moved doors there with blue-trim windows and center brick chimney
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
panels(b,FRONT,2,0.1,3.3,w=3.2,doors=[0,1]); _pil(7,0.6,5.0,0.22); chimneys(b,1,TOTAL+0.5)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=[{'kind': 'nominationText', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000544.pdf', 'cache': 'conflation/oregon/cache/08000544-Text.pdf', 'note': 'photos embedded in Text; Photos PDF is not-digitized stub'}, {'kind': 'nominationPhotos', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000544.pdf', 'cache': 'conflation/oregon/cache/08000544-Photos.pdf', 'note': 'not digitized stub'}],held=False,held_reason=None,mismatch=None,az=140,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
