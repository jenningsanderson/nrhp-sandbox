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
 {'gersId':'05758053-7d31-40c6-bb65-292d6d90f18b','version':2,
  'outline':[[-121.0843437,45.1685039],[-121.0845003,45.1684185],[-121.0843921,45.1683199],[-121.0842355,45.1684053],[-121.0843437,45.1685039]]},
]
footprints.use(FOOTPRINTS, name="Maupin Section Foreman's House")
from _t10_helpers import *
from _oregon_finish import finish
REF='06001082'; AZ=322
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# 1910 UP standard-plan 1st weatherboard,low bell-cast hip wide circumventing eaves,circumventing veranda posts,small vent cupola,photo porch elevations dark trim
b=B(REF,wall=(0.86, 0.82, 0.72),roof=(0.4, 0.36, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=3.1; TOTAL=4.9; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,1,EAVE,spacing=3.2,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.98,2.4,2.9,7)
b.box('trim',b.cx,b.cy,4.7,5.5,0.9,0.9)
# Independent review (separate agent, did not sculpt): circumventing veranda: deeper porch + side porch on adjacent edge, cupola cap
porch_front(b,(FRONT+1)%len(b.edges()),0.9,2.2,2.9,5)
finish(b,EAVE,TOTAL,['1910 UP standard-plan 1st weatherboard,low bell-cast hip wide circumventing eaves,circumventing veranda posts,small vent cupola,photo porch elevations dark trim','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 322'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
