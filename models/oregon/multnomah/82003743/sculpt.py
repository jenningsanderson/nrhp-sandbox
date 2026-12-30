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
 {'gersId':'927fd2ea-7950-4075-bf9d-2fa6864e0c30','version':1,
  'outline':[[-122.6758225,45.5210019],[-122.6754494,45.5209029],[-122.6753835,45.5210249],[-122.6753082,45.5211643],[-122.6754931,45.5212133],[-122.6756814,45.5212632],[-122.6758225,45.5210019]]},
]
footprints.use(FOOTPRINTS, name='Henry, C. K., Building')
from _t10_helpers import *
from _oregon_finish import finish
REF='82003743'; AZ=111
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Henry Building 1909 Chicago School 6st 100x100ft brick,central light court from 2nd,E 4th Ave+N Oak facades,storefront base,terra-cotta ornament bands,photo corner E/N elevations
b=B(REF,wall=(0.78, 0.7, 0.58),roof=(0.42, 0.4, 0.37),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=21.5; TOTAL=22.4; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,6,EAVE,spacing=3.6,w=1.05,arch=False,storefront=True,win_h=1.5)
band(b,4.4,5.0,'trim',0.15)
band(b,20.6,21.6,'trim',0.2)
# Independent review (separate agent, did not sculpt): storefront base and cornice bands strengthened (Chicago School piers)
band(b,0,4.4,'accent',0.1)
band(b,21.5,22.15,'trim',0.24)
finish(b,EAVE,TOTAL,['Henry Building 1909 Chicago School 6st 100x100ft brick,central light court from 2nd,E 4th Ave+N Oak facades,storefront base,terra-cotta ornament bands,photo corner E/N elevations','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 111'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
