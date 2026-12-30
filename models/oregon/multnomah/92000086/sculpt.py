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
 {'gersId':'97117bc5-e980-4182-9a9b-c215bd4ee2fe','version':1,
  'outline':[[-122.7052877,45.5316774],[-122.7052881,45.5316967],[-122.7053455,45.5316961],[-122.7053451,45.5316767],[-122.7053967,45.5316762],[-122.7053947,45.5315746],[-122.7053864,45.5315747],[-122.7053859,45.5315464],[-122.7052922,45.5315473],[-122.7052924,45.5315569],[-122.70524,45.5315574],[-122.7052424,45.5316778],[-122.7052877,45.5316774]]},
]
footprints.use(FOOTPRINTS, name='Ricen, Dr. Leo, House')
from _t10_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import arch_front,gablet
REF='92000086'; AZ=0
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 1.5st stucco bungalow hip, barrel-vault porch 4 Ionic columns, eyebrow eaves, large barrel dormer strip windows, side barrel dormers, shallow bays, curved chimney, photos front/side
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.36, 0.33, 0.3),trim=(0.94, 0.92, 0.86),accent=(0.42, 0.38, 0.32))
EAVE=3.8; TOTAL=7.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,1,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.52,2.0,3.1,4)
dormers_front(b,FRONT,1,EAVE,TOTAL)
bay_front(b,FRONT,1,EAVE,0.82,2.6)
chimneys(b,1,TOTAL+1.6)
# Independent review (separate agent, did not sculpt): barrel-vault porch arch + large barrel dormer + tall curved chimney added per Sec7/photos
arch_front(b,FRONT,0.5,4.4,0.1,4.4); dormers_front(b,FRONT,1,EAVE+0.4,TOTAL+0.6)
finish(b,EAVE,TOTAL,['1.5st stucco bungalow hip, barrel-vault porch 4 Ionic columns, eyebrow eaves, large barrel dormer strip windows, side barrel dormers, shallow bays, curved chimney, photos front/side','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=145,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
