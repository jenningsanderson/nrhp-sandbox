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
from footprint_builder import B,record
import footprints
FOOTPRINTS=[
 {'gersId':'096fd26b-b855-426d-a1d1-1b47e11c5b7d','version':2,
  'outline':[[-123.0856213,44.0453863],[-123.0856845,44.0453862],[-123.0856842,44.0453588],[-123.0856835,44.0452037],[-123.0856835,44.0451898],[-123.0856833,44.0451877],[-123.0856831,44.0451091],[-123.0856345,44.0451092],[-123.0856298,44.0451092],[-123.0856298,44.045114],[-123.08563,44.0451572],[-123.08563,44.0451596],[-123.085507,44.0451599],[-123.0855007,44.0451599],[-123.0855007,44.0451577],[-123.0855007,44.0451567],[-123.0855004,44.0451009],[-123.0855061,44.0451009],[-123.0856344,44.0451006],[-123.0856394,44.0451006],[-123.0856394,44.0450905],[-123.0856605,44.0450905],[-123.0856821,44.0450758],[-123.0856829,44.0450493],[-123.0856637,44.0450327],[-123.0856385,44.0450328],[-123.0856384,44.0450222],[-123.0853661,44.0450229],[-123.0853674,44.0452997],[-123.0855766,44.0452992],[-123.0855837,44.0452992],[-123.0855843,44.0453865],[-123.0856213,44.0453863]]},
]
footprints.use(FOOTPRINTS, name='First Congregational Church')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='80003333'; AZ=0
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# First Congregational modified-H plan, gunite/stucco, sanctuary W leg 4/12 gable cavetto cornice, classroom E leg, N entry pent roof brackets, large segmental-arch window above, tall narrow side windows, courtyard notch in footprint; photos viewed
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.48, 0.44, 0.4),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.86, 0.82, 0.74)
EAVE=9; TOTAL=12; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,axis=[0,1])
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.2,arch=True,win_h=2.2)
porch_front(b,FRONT,0.55,2.2,3.8,4)
a,c=b.edges()[FRONT]; mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2
b.box('accent',mx,my,TOTAL-0.5,TOTAL+1.3,0.18,0.18)
# Independent review (separate agent, did not sculpt): large segmental-arch sanctuary window + pent-roof entry porch widened per N photo
from _oregon_review_helpers import arch_front
arch_front(b,FRONT,0.5,3.8,3.8,8.6)
finish(b,EAVE,TOTAL,['First Congregational modified-H plan, gunite/stucco, sanctuary W leg 4/12 gable cavetto cornice, classroom E leg, N entry pent roof brackets, large segmental-arch window above, tall narrow side windows, courtyard notch in footprint; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=145,height_note='Eave/total from nomination stories/form and photos; see evidence')
