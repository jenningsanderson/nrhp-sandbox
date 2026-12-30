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
 {'gersId':'5be3dae4-0a10-4881-9a7d-c27b56ddf482','version':3,
  'outline':[[-123.0353569,42.4304837],[-123.0353535,42.4304838],[-123.0353515,42.4304476],[-123.0352906,42.4304495],[-123.0352915,42.4304664],[-123.035289,42.4304665],[-123.0352888,42.4304615],[-123.0352524,42.4304626],[-123.0352527,42.4304678],[-123.035235,42.4304683],[-123.0352394,42.4305465],[-123.035229,42.4305498],[-123.0352209,42.4305582],[-123.035217,42.4305672],[-123.0352176,42.4305778],[-123.0352219,42.4305857],[-123.0352293,42.4305912],[-123.0352404,42.4305944],[-123.0352443,42.4305959],[-123.0352509,42.4305957],[-123.0352516,42.4306077],[-123.035342,42.4306049],[-123.0353403,42.4305741],[-123.0353633,42.4305734],[-123.0353606,42.4305251],[-123.0353679,42.4305248],[-123.0353666,42.4305002],[-123.0353578,42.4305004],[-123.0353569,42.4304837]]},
]
footprints.use(FOOTPRINTS, name='Chavner Family House')
from _t10_helpers import *
from _oregon_finish import finish
REF='96000628'; AZ=180
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 3st Queen Anne siding1st cedar shingle upper, S L porch wrap W turned posts balustrade, bay ornate gable, granite foundation, steep tower/gables in photo S front
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.8, 0.72, 0.6),roof=(0.38, 0.34, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.5, 0.42, 0.34))
EAVE=7.4; TOTAL=11.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,3,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
tower_corner(b,FRONT,-1,3.8,10.8,3.8,mat='wall',octagon=False)
porch_front(b,FRONT,0.9,2.6,3.4,7)
bay_front(b,FRONT,2,EAVE,0.25,2.7)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): square tower moved/enlarged to front, L porch widened per Sec7/S photo
finish(b,EAVE,TOTAL,['3st Queen Anne siding1st cedar shingle upper, S L porch wrap W turned posts balustrade, bay ornate gable, granite foundation, steep tower/gables in photo S front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=325,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
