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
 {'gersId':'24e0545a-5c1e-47c0-b7e5-f5f6c2770bb4','version':1,
  'outline':[[-122.6750828,45.5180437],[-122.6754577,45.5181434],[-122.6756646,45.5177618],[-122.6755408,45.5177288],[-122.6752898,45.517662],[-122.6752246,45.5177821],[-122.6750828,45.5180437]]},
]
footprints.use(FOOTPRINTS, name='Mohawk Building')
from _t10_helpers import *
from _oregon_finish import finish
REF='96001002'; AZ=291
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Mohawk 1903 4st masonry +c1940 addition,primary Third Ave 150ft 11 bays cast-stone fluted pilasters doubled corners,secondary Morrison 100ft 7 bays,rusticated outer/center bays,storefronts awnings,terra-cotta egg-dart belt,photo N+W elevations
b=B(REF,wall=(0.58, 0.4, 0.33),roof=(0.38, 0.35, 0.32),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=15.5; TOTAL=16.4; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,4,EAVE,spacing=4.0,w=1.05,arch=False,storefront=True,win_h=1.5)
band(b,4.3,4.9,'trim',0.16)
band(b,14.7,15.6,'trim',0.18)
awning_front(b,FRONT,3.9,0.96,2.0)
# Independent review (separate agent, did not sculpt): awnings deepened, cornice strengthened
band(b,15.5,16.1,'trim',0.22)
finish(b,EAVE,TOTAL,['Mohawk 1903 4st masonry +c1940 addition,primary Third Ave 150ft 11 bays cast-stone fluted pilasters doubled corners,secondary Morrison 100ft 7 bays,rusticated outer/center bays,storefronts awnings,terra-cotta egg-dart belt,photo N+W elevations','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 291'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
