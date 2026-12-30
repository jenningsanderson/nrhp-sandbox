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
 {'gersId':'e1e2106a-5d6b-4e83-990e-823f6ed64c65','version':1,
  'outline':[[-118.7856957,45.6735733],[-118.7855754,45.6733798],[-118.7854814,45.6734083],[-118.7856016,45.6736018],[-118.7856957,45.6735733]]},
]
footprints.use(FOOTPRINTS, name='LaDow Block')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='92001381'; AZ=259
# LaDow Block, Pendleton — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: two 2st brick Late Victorian Italianate buildings limestone foundation slate roof, primary 200ft facade north side Court St oriented 24deg east of south, eight storefront bays speculative commercial post office bay one, later building few feet taller; photos in PDF historic town/portrait, building views later pages
b=B(REF,wall=(0.56, 0.36, 0.29),roof=(0.38, 0.36, 0.36),trim=(0.84, 0.8, 0.72),accent=(0.46, 0.4, 0.36))
EAVE=8.0; TOTAL=8.8; FRONT=0  # front edge outward azimuth ~204deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
flat_roof2(b,EAVE)
band(b,EAVE-0.45,EAVE,'trim',0.16)  # cornice/parapet cap
openings(b,FRONT,2,EAVE,spacing=3.4,w=0.95,arch=True,storefront=True,win_h=1.55)
band(b,4.16,4.48,'trim',0.13)  # belt course between stories
# Independent review fix (separate reviewer, did not sculpt): held confirmed (fragment of two-building 200ft block); eight-bay pilaster rhythm and taller later-building parapet step added, held flag retained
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
band(b,EAVE+0.3,TOTAL,'wall',0.22)
for _k in range(8):
 _x,_y=_front_pt(_k/7,0.16); b.box('trim',_x,_y,0,EAVE,0.5,0.2,yaw=_yaw)
AZ=259  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: two 2st brick Late Victorian Italianate buildings limestone foundation slate roof, primary 200ft facade north side Court St oriented 24deg east of south, eight storefront bays speculative commercial post office bay one, later building few feet taller; photos in PDF historic town/portrait, building views later pages', 'Queue footprint 188m2 height None score 71.1 front edge 0 (az 204)'],['Only fragment modelled; height step between buildings absent', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 188m2/23x8m fragment vs nomination two buildings with primary 200ft (61m) facade eight bays; only part of LaDow Block, needs rematch/multi-packet',mismatch='footprint-fragment',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
