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
 {'gersId':'3e14a810-7d8e-4844-aff8-c537251b9307','version':2,
  'outline':[[-123.3254809,42.4479966],[-123.3254821,42.448048],[-123.3254589,42.4480483],[-123.3254608,42.4481255],[-123.3256002,42.4481237],[-123.3256008,42.4481494],[-123.3256508,42.4481487],[-123.3256471,42.4479944],[-123.3254809,42.4479966]]},
]
footprints.use(FOOTPRINTS, name='Croxton, Thomas, House')
from _t10_helpers import *
from _oregon_finish import finish
REF='79002076'; AZ=180
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 42x52ft clapboard, old 1.5st S lateral gable shed porch full front +1889 L 2st gable wrap E/N, E hip porch deck chamfered posts, vergeboard returns, cedar shake, photos S/E
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.4, 0.36, 0.3),trim=(0.94, 0.92, 0.86),accent=(0.45, 0.42, 0.36))
EAVE=6.4; TOTAL=10.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.95,2.6,3.3,7)
balconies_front(b,FRONT,2,EAVE,2)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): full-front shed porch + E hip porch deck/balustrade enlarged per Sec7/S-E photos
balconies_front(b,FRONT,2,3.3,3)
finish(b,EAVE,TOTAL,['42x52ft clapboard, old 1.5st S lateral gable shed porch full front +1889 L 2st gable wrap E/N, E hip porch deck chamfered posts, vergeboard returns, cedar shake, photos S/E','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=325,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
