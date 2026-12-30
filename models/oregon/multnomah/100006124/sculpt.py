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
 {'gersId':'8d9a16bd-077b-4d83-bb1b-a6fb00a33d1b','version':1,
  'outline':[[-122.6590754,45.5154248],[-122.6592155,45.5154249],[-122.6592156,45.515239],[-122.6592341,45.5152407],[-122.6592341,45.5151599],[-122.6588516,45.5151631],[-122.6588514,45.5154273],[-122.6589973,45.5154274],[-122.6589974,45.5152551],[-122.6590755,45.5152551],[-122.6590754,45.5154248]]},
]
footprints.use(FOOTPRINTS, name='Pallay Apartments')
from _t10_helpers import *
from _oregon_finish import finish
REF='100006124'; AZ=179
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# SUBSTITUTE SHPO nomination copy (NPS PDFs not digitized):Pallay Apartments 1910 Classical Revival 3st 100x100ft beige brick,stucco ground story scored stone,central entry,punched windows masonry arches,bellybands brick dentils,cornice decorative parapet,U light court
b=B(REF,wall=(0.8, 0.7, 0.54),roof=(0.42, 0.4, 0.37),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=11.6; TOTAL=12.4; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,3,EAVE,spacing=3.4,w=1.05,arch=True,storefront=False,win_h=1.5)
band(b,0,3.6,'stone',0.12)
band(b,10.8,11.65,'trim',0.17)
crests(b,FRONT,12.25,3)
# Independent review (separate agent, did not sculpt): substitute: stucco ground story band softened to stone, cornice/crests strengthened, central entry porch
porch_front(b,FRONT,0.22,1.6,3.4,2)
finish(b,EAVE,TOTAL,['SUBSTITUTE SHPO nomination copy (NPS PDFs not digitized):Pallay Apartments 1910 Classical Revival 3st 100x100ft beige brick,stucco ground story scored stone,central entry,punched windows masonry arches,bellybands brick dentils,cornice decorative parapet,U light court','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 179'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour', 'SUBSTITUTE: NPS Text/Photos PDFs not digitized (stub); Oregon SHPO nomination copy used and labelled'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
