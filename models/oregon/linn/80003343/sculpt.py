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
 {'gersId':'934e1271-f9c5-48f8-9135-11e71446013f','version':1,
  'outline':[[-122.9841863,44.3941703],[-122.9843003,44.3941691],[-122.9842993,44.3939241],[-122.9841825,44.3939261],[-122.9841863,44.3941703]]},
]
footprints.use(FOOTPRINTS, name='Howe, C. J., Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='80003343'; AZ=55
# Howe, C. J., Building, Brownsville — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: brick commercial 2st 90x30ft 26ft high stone foundation, tar roof concealed freestanding parapet 4ft, west wall brick pilasters long panel, segmental arches 2nd windows decorative brick coursing checkerboard/sawtooth/diamond parapet, large plate glass north opaque transom, iron cylindrical posts main entry; photos historic Spaulding Ave commercial row
b=B(REF,wall=(0.56, 0.36, 0.29),roof=(0.36, 0.34, 0.33),trim=(0.82, 0.78, 0.7),accent=(0.45, 0.4, 0.36))
EAVE=7.9; TOTAL=8.6; FRONT=0  # front edge outward azimuth ~0deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
flat_roof2(b,EAVE)
band(b,EAVE-0.45,EAVE,'trim',0.16)  # cornice/parapet cap
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=True,storefront=True,win_h=1.55)
band(b,4.11,4.43,'trim',0.13)  # belt course between stories
# 4ft parapet, no cresting (Sec7)
# Independent review fix (separate reviewer, did not sculpt): free-standing parapet is 4ft high concealing tar roof (Sec7), cresting not evidenced; parapet raised, cresting removed, checkerboard transition band added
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
band(b,EAVE+0.3,EAVE+1.25,'wall',0.22)
band(b,4.11,4.55,'accent',0.16)
AZ=146  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: brick commercial 2st 90x30ft 26ft high stone foundation, tar roof concealed freestanding parapet 4ft, west wall brick pilasters long panel, segmental arches 2nd windows decorative brick coursing checkerboard/sawtooth/diamond parapet, large plate glass north opaque transom, iron cylindrical posts main entry; photos historic Spaulding Ave commercial row', 'Queue footprint 250m2 height None score 71.5 front edge 0 (az 0)'],['Patterned brick parapet schematic crest/band', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
