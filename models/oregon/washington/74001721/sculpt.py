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
 {'gersId':'96dadb84-cdb1-48ab-8fa5-0b4d1aa8a908','version':1,
  'outline':[[-123.1039857,45.5044028],[-123.1039778,45.5045079],[-123.1041652,45.5045148],[-123.1041731,45.5044094],[-123.1041308,45.5044078],[-123.1041337,45.504369],[-123.1040837,45.5043672],[-123.1040808,45.5044063],[-123.1039857,45.5044028]]},
]
footprints.use(FOOTPRINTS, name='Smith, Alvin T., House')
from _t10_helpers import *
from _oregon_finish import finish
REF='74001721'; AZ=93
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Alvin Smith c1850s Classical Revival 2.5st rectangular side-hall gable-end facade E,clapboard corner pilasters,broad frieze deep cornice eave returns,1st hip extension S/W,brick foundation,6/6 sash,photo E gable facade + 1st wing
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.36, 0.34, 0.32),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=6.8; TOTAL=9.1; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.2,w=1.05,arch=False,storefront=False,win_h=1.5)
pediment_front(b,FRONT,6.8,8.9,0.7,0.4)
chimneys(b,1,TOTAL+1.4)
# Independent review (separate agent, did not sculpt): pediment narrowed to gable-end facade, tall chimney per E photo
finish(b,EAVE,TOTAL,['Alvin Smith c1850s Classical Revival 2.5st rectangular side-hall gable-end facade E,clapboard corner pilasters,broad frieze deep cornice eave returns,1st hip extension S/W,brick foundation,6/6 sash,photo E gable facade + 1st wing','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 93'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
