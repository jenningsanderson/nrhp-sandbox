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
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='81000509'; AZ=145
# Minto, John and Douglas, Houses, Salem — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: ensemble three Minto houses; John Minto 841 2st frame vernacular farmhouse L-plan gable roof inner angle to street hip-roofed front porch square posts solid railing lapped weatherboards tall 1-over-1 sash; Douglas houses 835 Colonial Bungalow hip jerkinhead gables Doric porch and 821 English Cottage stucco rolled eaves eyebrow dormer; photos ensemble + John Minto gable/porch
b=B(REF,wall=(0.86, 0.83, 0.74),roof=(0.36, 0.33, 0.3),trim=(0.94, 0.92, 0.86),accent=(0.5, 0.43, 0.35))
EAVE=6.4; TOTAL=8.8; FRONT=0  # front edge outward azimuth ~90deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[0.050,0.999])  # footprint-following gable, ridge parallel front
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.5,depth=1.9,h=2.75,cols=4)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): held confirmed (three-house ensemble, single footprint); John Minto hip-roofed porch with solid railing emphasised, held flag retained
from _oregon_review_helpers import gablet as _gablet, arch_front as _arch, bay as _bay2
def _edge_az(_target):
 _best=None
 for _i,(_a,_c) in enumerate(b.edges()):
  _nn,_L=b.outward(_a,_c); _eaz=math.degrees(math.atan2(_nn[0],_nn[1]))%360
  _d=min(abs(_eaz-_target),360-abs(_eaz-_target))
  if _best is None or _d<_best[0]: _best=(_d,_i)
 return _best[1]
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _front_pt(_t,_off=0):
 return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_x,_y=_front_pt(0.5,1.9); b.box('trim',_x,_y,0.15,0.95,3.4,0.14,yaw=_yaw)
AZ=52  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: ensemble three Minto houses; John Minto 841 2st frame vernacular farmhouse L-plan gable roof inner angle to street hip-roofed front porch square posts solid railing lapped weatherboards tall 1-over-1 sash; Douglas houses 835 Colonial Bungalow hip jerkinhead gables Doric porch and 821 English Cottage stucco rolled eaves eyebrow dormer; photos ensemble + John Minto gable/porch', 'Queue footprint 198m2 height 7.038941383361816 score 72.4 front edge 0 (az 90)'],['Only one footprint modelled; other two houses absent', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Listing is ensemble of three houses (841/835/821 Saginaw); single 198m2 footprint is only one house fragment of ensemble, needs rematch/multi-packet',mismatch='footprint-ensemble-fragment',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
