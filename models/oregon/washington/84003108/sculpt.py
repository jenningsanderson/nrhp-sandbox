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
 {'gersId':'c69e01ca-9080-491c-b0b3-4da7151ac093','version':1,
  'outline':[[-122.9875435,45.5244706],[-122.987659,45.5244706],[-122.987659,45.5243582],[-122.9876056,45.5243582],[-122.9876056,45.5243313],[-122.9875435,45.5243313],[-122.9875435,45.524396],[-122.9875254,45.524396],[-122.9875254,45.5244305],[-122.9875435,45.5244305],[-122.9875435,45.5244706]]},
]
footprints.use(FOOTPRINTS, name='Linklater, Zula, House')
from _t10_helpers import *
from _oregon_finish import finish
REF='84003108'; AZ=270
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Linklater House 1923 Mediterranean concrete 2st main 38x26ft+2st S wing 11x9ft,stucco/concrete,low hip roof,front patio,W facade grouped multi-light windows central French doors small entry hood,photo W front (1983) +1923
b=B(REF,wall=(0.88, 0.84, 0.74),roof=(0.44, 0.4, 0.36),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=6.4; TOTAL=7.8; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.0,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.42,1.8,3.1,2)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): mission parapet crest added (photo 2), entry hood enlarged
crests(b,FRONT,7.0,3)
finish(b,EAVE,TOTAL,['Linklater House 1923 Mediterranean concrete 2st main 38x26ft+2st S wing 11x9ft,stucco/concrete,low hip roof,front patio,W facade grouped multi-light windows central French doors small entry hood,photo W front (1983) +1923','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
