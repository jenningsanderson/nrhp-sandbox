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
 {'gersId':'66478de6-d6c5-48e3-b8f6-40257bf70380','version':2,
  'outline':[[-122.6934952,45.5253257],[-122.6934935,45.5252615],[-122.693259,45.5252646],[-122.6932618,45.5253688],[-122.6932816,45.5253685],[-122.6932859,45.5255304],[-122.6933414,45.5255297],[-122.6933415,45.5255352],[-122.6934319,45.525534],[-122.6934317,45.5255278],[-122.6934877,45.5255271],[-122.6934826,45.5253369],[-122.6934952,45.5253257]]},
]
footprints.use(FOOTPRINTS, name='Ormonde Apartment Building')
from _t10_helpers import *
from _oregon_finish import finish
REF='87001493'; AZ=0
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 3st+basement Colonial Revival shiplap hip, N 3-bay, central colossal Corinthian portico bracketed pediment porthole, recessed porches, full-height side bays, ashlar basement, photo N elevation
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.78, 0.72, 0.62),roof=(0.32, 0.3, 0.28),trim=(0.93, 0.9, 0.84),accent=(0.4, 0.35, 0.3))
EAVE=10.2; TOTAL=13.4; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,3,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
columns_front(b,FRONT,4,10.2,2.0,0.38)
pediment_front(b,FRONT,10.2,12.6,0.42,2.0)
bay_front(b,FRONT,3,EAVE,0.14,2.6)
bay_front(b,FRONT,3,EAVE,0.86,2.6)
band(b,0,1.1,'stone',0.12)
# Independent review (separate agent, did not sculpt): colossal N portico raised to full eave with bracketed pediment at roofline per Sec7/photo1
band(b,6.7,7.0,'trim',0.14)
finish(b,EAVE,TOTAL,['3st+basement Colonial Revival shiplap hip, N 3-bay, central colossal Corinthian portico bracketed pediment porthole, recessed porches, full-height side bays, ashlar basement, photo N elevation','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=145,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
