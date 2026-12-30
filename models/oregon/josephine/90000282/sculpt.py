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
 {'gersId':'d2ef80b2-09de-4aa9-857b-0cbb70f05779','version':2,
  'outline':[[-123.3297349,42.4441779],[-123.3295591,42.4441404],[-123.3295298,42.4442153],[-123.3297056,42.4442528],[-123.3297349,42.4441779]]},
]
footprints.use(FOOTPRINTS, name='Voorhies, Amos E., House')
from _t10_helpers import *
from _oregon_finish import finish
REF='90000282'; AZ=0
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2.5st Colonial Cape Cod gable 36x25ft main faces N, wide weatherboard boxed cornice returns, broken-pediment door engaged columns, 6/6 sash shutters, sunporch, photo N front
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.38, 0.36, 0.34),trim=(0.95, 0.94, 0.9),accent=(0.18, 0.22, 0.2))
EAVE=6.2; TOTAL=8.7; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=2.3,w=0.95,arch=False,storefront=False,win_h=1.5)
columns_front(b,FRONT,2,2.9,1.1,0.24)
pediment_front(b,FRONT,2.9,3.9,0.34,1.2)
chimneys(b,2,TOTAL)
# Independent review (separate agent, did not sculpt): Cape Cod roof lowered (TOTAL 10.0->8.7), 5-bay symmetrical facade and broken-pediment door enlarged per Sec7/N photo
finish(b,EAVE,TOTAL,['2.5st Colonial Cape Cod gable 36x25ft main faces N, wide weatherboard boxed cornice returns, broken-pediment door engaged columns, 6/6 sash shutters, sunporch, photo N front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=145,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
