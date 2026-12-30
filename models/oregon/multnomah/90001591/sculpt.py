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
 {'gersId':'912368dd-9542-440d-9e4a-6b4305f14e51','version':1,
  'outline':[[-122.6813234,45.5178959],[-122.681229,45.5178708],[-122.6810888,45.5181296],[-122.6812784,45.5181801],[-122.6814125,45.5179325],[-122.6813173,45.5179072],[-122.6813234,45.5178959]]},
]
footprints.use(FOOTPRINTS, name='Wheeldon Apartment Building')
from _t10_helpers import *
from _oregon_finish import finish
REF='90001591'; AZ=90
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 5st Tudor Revival base+3st red-brick shaft+top, crenelated parapet, cast-stone trim flat pointed arches, cement-plaster base, corner Park/Taylor, photo looking SE
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.55, 0.28, 0.22),roof=(0.3, 0.28, 0.26),trim=(0.85, 0.8, 0.7),accent=(0.35, 0.3, 0.28))
EAVE=15.5; TOTAL=16.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,5,EAVE,spacing=3.0,w=1.05,arch=False,storefront=False,win_h=1.5)
crenellate(b,FRONT,EAVE,16)
band(b,0,3.2,'stone',0.14)
bay_front(b,FRONT,5,EAVE,0.5,2.4)
# Independent review (separate agent, did not sculpt): differentiated top story band + crenelated parapet strengthened, centre bay reduced per Sec7/SE photo
band(b,12.3,12.7,'trim',0.16); crenellate(b,FRONT,EAVE+0.35,16)
finish(b,EAVE,TOTAL,['5st Tudor Revival base+3st red-brick shaft+top, crenelated parapet, cast-stone trim flat pointed arches, cement-plaster base, corner Park/Taylor, photo looking SE','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=55,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
