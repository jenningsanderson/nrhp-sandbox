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
 {'gersId':'51d7838b-ddd6-43ea-b474-501c7f9d9fbf','version':1,
  'outline':[[-123.0400259,44.9326655],[-123.0398347,44.9326155],[-123.0398033,44.9326757],[-123.0398482,44.9326874],[-123.0398368,44.9327092],[-123.0399832,44.9327474],[-123.0400259,44.9326655]]},
]
footprints.use(FOOTPRINTS, name='Gaiety Hollow')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='14000895'
# Gaiety Hollow, Salem — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: Colonial Revival L-plan steep side-gable no eaves, attached garage E lower ridge, 2 gabled wall dormers front S +1 garage, painted brick W+lower S, shingle elsewhere, entry E side front shed canopy carved brackets, 5-ganged casement focal window, flush chimney W; Photos stub, embedded in Text
EV='Sec7: Colonial Revival L-plan steep side-gable no eaves, attached garage E lower ridge, 2 gabled wall dormers front S +1 garage, painted brick W+lower S, shingle elsewhere, entry E side front shed canopy carved brackets, 5-ganged casement focal window, flush chimney W; Photos stub, embedded in Text'
FP='Queue footprint 146m2 height None floors None score 55.0 front azimuth 180 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.62, 0.55, 0.47),roof=(0.45, 0.4, 0.34),trim=(0.94, 0.92, 0.86),accent=(0.55, 0.35, 0.3))

EAVE=5.6; TOTAL=8.8; AZ=180
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL)
openings(b,FRONT,2,EAVE,spacing=3.0,w=1.0,arch=False,storefront=False,win_h=1.5)
dormers_front(b,FRONT,2,EAVE,TOTAL)
awning_front(b,FRONT,2.9,0.22,1.0)
panels(b,FRONT,5,0.9,2.6,w=0.7)
chimneys(b,1,TOTAL)
# Independent review fix (separate reviewer, did not sculpt): gabled wall dormers tiny, painted-brick lower front and attached garage missing; enlarged dormers, brick lower band and garage block with dormer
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
dormers_front(b,FRONT,2,EAVE-0.4,TOTAL+0.4); band(b,0,2.7,'brick',0.09); _fb(0.9,0.4,4.6,3.6,0,3.1,'wall'); _fb(0.9,2.3,3.2,0.16,0.3,2.5,'door'); panels(b,FRONT,5,0.9,2.7,w=0.75)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=[{'kind': 'nominationText', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000895.pdf', 'cache': 'conflation/oregon/cache/14000895-Text.pdf', 'note': 'photos embedded in Text; Photos PDF not-digitized stub'}, {'kind': 'nominationPhotos', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000895.pdf', 'cache': 'conflation/oregon/cache/14000895-Photos.pdf', 'note': 'not digitized stub'}],held=False,held_reason=None,mismatch=None,az=35,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
