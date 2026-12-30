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
 {'gersId':'c79d1a05-319d-43e5-8984-d8af3637b4a6','version':1,
  'outline':[[-123.8319284,46.1877512],[-123.831917,46.1880425],[-123.8320693,46.1880454],[-123.8323096,46.1880492],[-123.8323121,46.1879815],[-123.8323211,46.1877586],[-123.8319284,46.1877512]]},
]
footprints.use(FOOTPRINTS, name='Astoria Elks Building')
from _t10_helpers import *
from _oregon_finish import finish
REF='90000843'; AZ=92
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Astoria Elks 1923 Renaissance Revival square 3st concrete variegated brick veneer pilasters terra-cotta/crimped iron,E elevation 6 bays plate glass storefronts,entry terra-cotta BPOE emblem arch,upper paired windows diamond spandrels cornice parapet crest,photo E+corner elevations
b=B(REF,wall=(0.58, 0.42, 0.36),roof=(0.4, 0.38, 0.35),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=13.5; TOTAL=14.4; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,3,EAVE,spacing=4.4,w=1.05,arch=False,storefront=True,win_h=2.0)
band(b,4.6,5.15,'trim',0.16)
band(b,12.7,13.55,'trim',0.2)
crests(b,FRONT,14.25,3)
# Independent review (separate agent, did not sculpt): terra-cotta band/cornice and entry crest strengthened per E elevation Sec7
band(b,13.5,14.1,'trim',0.24)
finish(b,EAVE,TOTAL,['Astoria Elks 1923 Renaissance Revival square 3st concrete variegated brick veneer pilasters terra-cotta/crimped iron,E elevation 6 bays plate glass storefronts,entry terra-cotta BPOE emblem arch,upper paired windows diamond spandrels cornice parapet crest,photo E+corner elevations','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 92'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
