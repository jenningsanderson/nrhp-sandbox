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
 {'gersId':'05e3d5c2-41a2-4b7a-aabc-b45e5824aa70','version':1,
  'outline':[[-122.656956,45.5448805],[-122.6568892,45.5448808],[-122.6568897,45.5449372],[-122.6568628,45.5449373],[-122.6568629,45.5449471],[-122.6568215,45.5449473],[-122.6568228,45.5450859],[-122.6570269,45.545085],[-122.6570261,45.5449961],[-122.6569928,45.5449962],[-122.6569925,45.5449623],[-122.6569616,45.5449624],[-122.6569615,45.5449512],[-122.6569741,45.5449511],[-122.6569737,45.5449083],[-122.6569562,45.5449083],[-122.656956,45.5448805]]},
]
footprints.use(FOOTPRINTS, name='Pipes Family House')
from _t10_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import arch_front,gablet
REF='05001150'; AZ=90
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2.5st Arts&Crafts rough stucco 1st shingle upper hip main, E front cross-gable parapeted triangular dormer, pergola entrance SE recessed arched porch, S additions, photos E/S
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.76, 0.68, 0.58),roof=(0.36, 0.33, 0.3),trim=(0.92, 0.89, 0.82),accent=(0.42, 0.36, 0.3))
EAVE=7.0; TOTAL=12.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.52,2.4,3.4,4)
dormers_front(b,FRONT,1,EAVE,TOTAL)
bay_front(b,FRONT,2,EAVE,0.82,2.6)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): front cross-gable + pergola entrance enlarged, stucco/shingle belt per Sec7/E photo
gablet(b,FRONT,0.5,4.4,4.6,11.4); band(b,3.4,3.65,'trim',0.15)
finish(b,EAVE,TOTAL,['2.5st Arts&Crafts rough stucco 1st shingle upper hip main, E front cross-gable parapeted triangular dormer, pergola entrance SE recessed arched porch, S additions, photos E/S','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch='footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation',az=55,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
