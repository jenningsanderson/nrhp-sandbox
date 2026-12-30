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
 {'gersId':'fe316df3-e5db-4b98-9cfd-4fbb34610f87','version':4,
  'outline':[[-117.277301,45.427898],[-117.2773,45.427819],[-117.277032,45.42782],[-117.277032,45.427887],[-117.276958,45.427888],[-117.276959,45.427952],[-117.277207,45.427951],[-117.277207,45.427898],[-117.277301,45.427898]]},
]
footprints.use(FOOTPRINTS, name='Enterprise IOOF Hall')
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='12000083'
# Enterprise IOOF Hall, Enterprise — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: Enterprise IOOF 2st+daylight basement 60x75ft red brick/concrete, W front 4 bays 5 pilasters stepped parapet central raised IOOF panel checkerboard Flemish panels, concrete lintels, S 5 bays parapet steps down E, barrel-vault roof concealed by parapets, brick chimney; photos embedded in Text
EV='Sec7: Enterprise IOOF 2st+daylight basement 60x75ft red brick/concrete, W front 4 bays 5 pilasters stepped parapet central raised IOOF panel checkerboard Flemish panels, concrete lintels, S 5 bays parapet steps down E, barrel-vault roof concealed by parapets, brick chimney; photos embedded in Text'
FP='Queue footprint 307m2 height 3.002720594406128 floors None score 55.0 front azimuth 270 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.35, 0.32, 0.3),trim=(0.72, 0.7, 0.66),accent=(0.3, 0.26, 0.22))

EAVE=7.4; TOTAL=8.6; AZ=270
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE+0.4)
openings(b,FRONT,2,EAVE,spacing=3.6,w=1.2,arch=False,storefront=False,win_h=1.5)
band(b,0,1.8,'stone',0.14)
crests(b,FRONT,EAVE,5)
chimneys(b,1,TOTAL+0.6)
# Independent review fix (separate reviewer, did not sculpt): barrel vault exposed above parapet contrary to Sec7/embedded IOOF photos; flattened vault behind stepped parapet with central raised IOOF panel and pilasters; held confirmed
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
flat_roof2(b,EAVE+0.55); crests(b,FRONT,EAVE+0.5,5); _fb(0.5,0.22,5.2,0.4,EAVE+0.4,EAVE+1.7,'trim'); _pil(5,0,EAVE+0.5,0.55)

finish(b,EAVE,TOTAL,[EV,FP],GAPS,materials=[{'kind': 'nominationText', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000083.pdf', 'cache': 'conflation/oregon/cache/12000083-Text.pdf', 'note': 'photos embedded in Text; Photos URL returned placeholder image, saved .bad'}],held=True,held_reason='Footprint 307m2 stepped 26.8x14.7m vs nomination 60x75ft (419m2) rectangle; shape/area mismatch, needs rematch',mismatch='footprint-shape-mismatch',az=305,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
