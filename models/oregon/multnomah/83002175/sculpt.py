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
 {'gersId':'e358ed53-9aed-4940-9b07-a5a4ee6e61d2','version':1,
  'outline':[[-122.6975007,45.5281641],[-122.6975041,45.5282402],[-122.6975856,45.5282385],[-122.6975845,45.5282128],[-122.6976215,45.528212],[-122.697619,45.5281553],[-122.6976372,45.5281549],[-122.6976332,45.5280656],[-122.6974973,45.5280686],[-122.6974997,45.5281234],[-122.6974815,45.5281238],[-122.6974833,45.5281645],[-122.6975007,45.5281641]]},
]
footprints.use(FOOTPRINTS, name='Tanner, Albert H., House')
from _t10_helpers import *
from _oregon_finish import finish
REF='83002175'; AZ=0
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2.5st Stick shiplap hip bracketed eaves, N veranda wrap NE turned posts, gable 2st bay shingle pediment bullseye, 3 brick chimneys, dormers, photo N front
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.72, 0.66, 0.58),roof=(0.35, 0.32, 0.3),trim=(0.92, 0.89, 0.82),accent=(0.3, 0.35, 0.32))
EAVE=6.8; TOTAL=11.9; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.95,2.5,3.4,6)
bay_front(b,FRONT,2,EAVE,0.72,3.4)
chimneys(b,3,TOTAL)
dormers_front(b,FRONT,1,EAVE,TOTAL)
# Independent review (separate agent, did not sculpt): wrap veranda deepened and 2st gabled bay enlarged per Sec7/N photo
balconies_front(b,FRONT,2,EAVE,2)
finish(b,EAVE,TOTAL,['2.5st Stick shiplap hip bracketed eaves, N veranda wrap NE turned posts, gable 2st bay shingle pediment bullseye, 3 brick chimneys, dormers, photo N front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=145,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
