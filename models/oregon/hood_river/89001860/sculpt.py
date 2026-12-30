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
 {'gersId':'f3ec13f4-5af8-4536-b140-19ebccafe9a9','version':2,
  'outline':[[-121.523068,45.707723],[-121.523065,45.707618],[-121.522998,45.707619],[-121.522997,45.7076],[-121.522933,45.707601],[-121.522933,45.707618],[-121.522874,45.707618],[-121.522877,45.707723],[-121.522936,45.707722],[-121.522937,45.707747],[-121.523012,45.707746],[-121.523011,45.707723],[-121.523068,45.707723]]},
]
footprints.use(FOOTPRINTS, name='Hartley, Orrin B., House')
from _t10_helpers import *
from _oregon_finish import finish
REF='89001860'; AZ=0
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2.5st Colonial Revival 47.5x31.5ft hip front hip dormer, central 1st porch Tuscan posts balustrade, symmetrical front bays, modillion cornice, leaded glass, photo N front hillside
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.36, 0.34, 0.32),trim=(0.94, 0.92, 0.86),accent=(0.4, 0.36, 0.3))
EAVE=6.8; TOTAL=10.9; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.52,2.6,3.6,4)
bay_front(b,FRONT,2,EAVE,0.16,3.0)
bay_front(b,FRONT,2,EAVE,0.84,3.0)
dormers_front(b,FRONT,1,EAVE,TOTAL)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): central Tuscan porch enlarged with balustrade, symmetrical front bays enlarged per Sec7/N photo
balconies_front(b,FRONT,2,3.6,1)
finish(b,EAVE,TOTAL,['2.5st Colonial Revival 47.5x31.5ft hip front hip dormer, central 1st porch Tuscan posts balustrade, symmetrical front bays, modillion cornice, leaded glass, photo N front hillside','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=145,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
