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
 {'gersId':'94a5249f-451d-4a17-9186-8ccd9e4196c3','version':1,
  'outline':[[-123.1069976,44.6370968],[-123.1070407,44.637092],[-123.1069778,44.6368071],[-123.1067358,44.6368341],[-123.1067499,44.6368981],[-123.1067262,44.6369007],[-123.1067749,44.6371217],[-123.1068709,44.637111],[-123.1069108,44.6371065],[-123.1069976,44.6370968]]},
]
footprints.use(FOOTPRINTS, name='Flinn Block')
from _t10_helpers import *
from _oregon_finish import finish
REF='79002109'; AZ=81
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# 2st 68x100ft brick stucco cast-iron facade flat roof (mansard removed c1911),storefront bays cast-iron pilasters round-arch entry,2nd wide central+2 narrow end bays paired 1/1,ornate cornice dentils paneled parapet name,photo front E street elevation
b=B(REF,wall=(0.78, 0.7, 0.6),roof=(0.35, 0.33, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=8.6; TOTAL=9.4; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=3.6,w=1.05,arch=False,storefront=True,win_h=1.5)
band(b,4.1,4.55,'trim',0.16)
band(b,8.2,8.9,'trim',0.2)
crests(b,FRONT,9.0,5)
# Independent review (separate agent, did not sculpt): stronger parapet/name panel and belt cornice per front-elevation photos
band(b,8.85,9.35,'trim',0.22)
finish(b,EAVE,TOTAL,['2st 68x100ft brick stucco cast-iron facade flat roof (mansard removed c1911),storefront bays cast-iron pilasters round-arch entry,2nd wide central+2 narrow end bays paired 1/1,ornate cornice dentils paneled parapet name,photo front E street elevation','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 81'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
