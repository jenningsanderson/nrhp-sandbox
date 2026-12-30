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
 {'gersId':'cf56923f-7e3a-477a-8f0b-298c8d832ad6','version':2,
  'outline':[[-120.3454748,42.1896975],[-120.3454836,42.1899397],[-120.3458633,42.1899337],[-120.3458864,42.1899331],[-120.3458788,42.189572],[-120.3454721,42.1895777],[-120.3454748,42.1896975]]},
]
footprints.use(FOOTPRINTS, name='Heryford Brothers Building')
from _t10_helpers import *
from _oregon_finish import finish
REF='80003330'; AZ=269
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# 3st+basement Commercial 1913 107x128ft,rusticated stone piers marble base,brick,large 1st glass copper sash,2nd casement,3rd segmental-arch sash,metal cornice flat roof,tripartite base/shaft/capital,awning,photo SW/W elevations
b=B(REF,wall=(0.6, 0.42, 0.34),roof=(0.4, 0.38, 0.36),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=12.6; TOTAL=13.4; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,3,EAVE,spacing=3.8,w=1.05,arch=True,storefront=True,win_h=2.0)
awning_front(b,FRONT,4.1,0.98,2.6)
band(b,11.9,12.7,'trim',0.18)
band(b,0,1.0,'stone',0.12)
# Independent review (separate agent, did not sculpt): prominent white metal cornice and wider awning per SW photo
band(b,12.55,13.15,'trim',0.24)
finish(b,EAVE,TOTAL,['3st+basement Commercial 1913 107x128ft,rusticated stone piers marble base,brick,large 1st glass copper sash,2nd casement,3rd segmental-arch sash,metal cornice flat roof,tripartite base/shaft/capital,awning,photo SW/W elevations','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 269'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
