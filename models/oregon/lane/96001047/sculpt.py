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
 {'gersId':'2a227080-84b0-4d37-b983-25f117e184d1','version':2,
  'outline':[[-123.1542456,44.1037347],[-123.1542458,44.1037413],[-123.1543077,44.1037406],[-123.1543059,44.1036591],[-123.154264,44.1036596],[-123.1542637,44.1036462],[-123.1541471,44.1036476],[-123.1541477,44.103672],[-123.1540817,44.1036728],[-123.1540818,44.1036801],[-123.1540399,44.1036806],[-123.1540408,44.1037198],[-123.1540816,44.1037193],[-123.1540836,44.1038111],[-123.1539872,44.1038762],[-123.1539967,44.1038835],[-123.1539766,44.1038834],[-123.1539769,44.1038668],[-123.1538328,44.1038657],[-123.1538318,44.103935],[-123.1539901,44.1039361],[-123.1539904,44.1039144],[-123.1540161,44.1039146],[-123.1540269,44.1039057],[-123.1540588,44.1039259],[-123.1541506,44.103851],[-123.1541351,44.1038412],[-123.1541624,44.1038189],[-123.1541605,44.1037357],[-123.1542456,44.1037347]]},
]
footprints.use(FOOTPRINTS, name='Chambers, Fred E. House and Grounds')
from _t10_helpers import *
from _oregon_finish import finish
REF='96001047'; AZ=180
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2st Colonial Revival wood comp roof brick, porte-cochere paired square columns corbelled brick pedestals baluster roof, French doors, 2 tan-brick chimneys, photo S front through trees; footprint 422m2 incl wings/porte-cochere
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.38, 0.35, 0.32),trim=(0.94, 0.92, 0.86),accent=(0.55, 0.44, 0.34))
EAVE=6.6; TOTAL=11.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True,axis=[1,0])
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
columns_front(b,FRONT,4,3.7,3.0,0.6)
porch_front(b,FRONT,0.58,2.8,3.7,5)
chimneys(b,2,TOTAL)
dormers_front(b,FRONT,2,EAVE,TOTAL)
# Independent review (separate agent, did not sculpt): porte-cochere columns/depth enlarged per Sec7/S photo
balconies_front(b,FRONT,2,3.7,2)
finish(b,EAVE,TOTAL,['2st Colonial Revival wood comp roof brick, porte-cochere paired square columns corbelled brick pedestals baluster roof, French doors, 2 tan-brick chimneys, photo S front through trees; footprint 422m2 incl wings/porte-cochere','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch='footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation',az=325,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
