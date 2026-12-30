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
 {'gersId':'7a816ec3-e057-4e4b-b542-2fb4797a92ac','version':2,
  'outline':[[-123.0368912,44.9406099],[-123.0375169,44.9407638],[-123.0376185,44.9405566],[-123.0374527,44.9405158],[-123.0369929,44.9404027],[-123.0368912,44.9406099]]},
]
footprints.use(FOOTPRINTS, name='Chemeketa Lodge No. 1 Odd Fellows Buildings')
from _t10_helpers import *
from _oregon_finish import finish
REF='88000275'; AZ=19
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Chemeketa Odd Fellows:4 interconnected structures,1900 3st Richardsonian Romanesque temple/opera 80x110ft stone/brick cement facing,1921 3st stage terminal/hotel S,1st annexes,corner tower removed 1937 (photo historic tower;1936 photo no tower,arched top windows),E/N facades
b=B(REF,wall=(0.76, 0.68, 0.56),roof=(0.42, 0.4, 0.37),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=11.5; TOTAL=12.4; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,3,EAVE,spacing=3.8,w=1.05,arch=True,storefront=True,win_h=1.5)
band(b,10.7,11.55,'trim',0.18)
band(b,4.2,4.7,'trim',0.14)
# Independent review (separate agent, did not sculpt): held confirmed: 4 interconnected structures one footprint; cornice kept
band(b,11.5,12.1,'trim',0.2)
finish(b,EAVE,TOTAL,['Chemeketa Odd Fellows:4 interconnected structures,1900 3st Richardsonian Romanesque temple/opera 80x110ft stone/brick cement facing,1921 3st stage terminal/hotel S,1st annexes,corner tower removed 1937 (photo historic tower;1936 photo no tower,arched top windows),E/N facades','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 19'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour', 'Footprint mismatch: four structures merged'],materials=None,held=True,held_reason='HELD four interconnected structures of differing heights/dates in one 1273m2 footprint;uniform 3st model misstates 1st annexes',mismatch='four structures merged',az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
