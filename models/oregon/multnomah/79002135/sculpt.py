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
 {'gersId':'73b5a1a6-7ab3-4a12-aff7-51dbecbdaa64','version':2,
  'outline':[[-122.6428942,45.5262146],[-122.6428937,45.5262806],[-122.6429981,45.5262809],[-122.6429979,45.5263125],[-122.6431339,45.526313],[-122.6431364,45.5259552],[-122.643004,45.5259547],[-122.6430037,45.5259876],[-122.6428973,45.5259872],[-122.6428968,45.5260521],[-122.6429672,45.5260523],[-122.642966,45.5262148],[-122.6428942,45.5262146]]},
]
footprints.use(FOOTPRINTS, name='Kerr, Albertina, Nursery')
from _t10_helpers import *
from _oregon_finish import finish
REF='79002135'; AZ=270
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 3st Georgian brick U wings E facade145'8 depth42/60ft gable roof flat dormers 3rd, central pedimented 2st portico colossal Corinthian modillions, 6/6+4/4 sash, chimneys front slope, faces W, photos W/rear
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.6, 0.4, 0.34),roof=(0.36, 0.33, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.45, 0.36, 0.3))
EAVE=7.7; TOTAL=11.3; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=True,storefront=False,win_h=1.5)
columns_front(b,FRONT,4,7.7,2.2,0.32)
pediment_front(b,FRONT,7.7,9.7,0.36,2.2)
dormers_front(b,FRONT,5,EAVE,TOTAL)
chimneys(b,2,TOTAL)
# Independent review (separate agent, did not sculpt): 3st Georgian massing lowered (EAVE 9.0->7.7,TOTAL 13.9->11.3), colossal portico pediment raised per Sec7/W photo
band(b,5.2,5.5,'trim',0.15)
finish(b,EAVE,TOTAL,["3st Georgian brick U wings E facade145'8 depth42/60ft gable roof flat dormers 3rd, central pedimented 2st portico colossal Corinthian modillions, 6/6+4/4 sash, chimneys front slope, faces W, photos W/rear",'Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch='footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation',az=235,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
