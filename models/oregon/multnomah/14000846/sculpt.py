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
 {'gersId':'b0ffdf9b-38d0-413c-aed7-a80a449dd531','version':2,
  'outline':[[-122.6859723,45.5175877],[-122.6859612,45.5176086],[-122.686067,45.5176363],[-122.6860756,45.5176202],[-122.6861266,45.5176336],[-122.6861178,45.5176501],[-122.6862278,45.5176789],[-122.686238,45.5176597],[-122.6862717,45.5176685],[-122.6863168,45.5175841],[-122.6862854,45.5175759],[-122.6862976,45.517553],[-122.6861842,45.5175233],[-122.6861748,45.5175408],[-122.6861274,45.5175284],[-122.6861369,45.5175106],[-122.6861022,45.5175015],[-122.6860291,45.5174824],[-122.6860173,45.5175045],[-122.6859851,45.5174961],[-122.6859406,45.5175794],[-122.6859723,45.5175877]]},
]
footprints.use(FOOTPRINTS, name='Hanthorn Apartments')
from _t10_helpers import *
from _oregon_finish import finish
REF='14000846'; AZ=111
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Hanthorn Apartments 6st tan brick E-facing 50x100ft,darker water table/belt,russet cast-stone trim,black metal balcony rails,embedded photos rear balconies French doors,front symmetrical bays
b=B(REF,wall=(0.78, 0.68, 0.54),roof=(0.42, 0.4, 0.37),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=18.5; TOTAL=19.3; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,6,EAVE,spacing=3.2,w=1.05,arch=False,storefront=False,win_h=1.5)
balconies_front(b,FRONT,6,EAVE,3)
band(b,0,1.6,'accent',0.12)
band(b,17.7,18.55,'trim',0.16)
# Independent review (separate agent, did not sculpt): dark water-table lowered, balcony rails kept; front belt band added
band(b,3.1,3.55,'trim',0.14)
finish(b,EAVE,TOTAL,['Hanthorn Apartments 6st tan brick E-facing 50x100ft,darker water table/belt,russet cast-stone trim,black metal balcony rails,embedded photos rear balconies French doors,front symmetrical bays','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 111'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
