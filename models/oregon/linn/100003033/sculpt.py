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
 {'gersId':'6962615c-a23a-4e9a-bd52-d3f7519155a0','version':2,
  'outline':[[-121.8651466,44.4220625],[-121.8651832,44.4221365],[-121.8652842,44.4221111],[-121.8653104,44.4221642],[-121.8652118,44.4221891],[-121.8652388,44.4222437],[-121.8653881,44.4222061],[-121.8653598,44.4221487],[-121.8653442,44.4221526],[-121.8653268,44.4221174],[-121.8654495,44.4220865],[-121.8653977,44.4219817],[-121.865268,44.4220144],[-121.8652574,44.421993],[-121.8651781,44.422013],[-121.8651964,44.42205],[-121.8651466,44.4220625]]},
]
footprints.use(FOOTPRINTS, name='Santiam Pass Ski Lodge')
from _t10_helpers import *
from _oregon_finish import finish
REF='100003033'; AZ=161
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Santiam Pass Ski Lodge 1939-40 CCC Rustic 2.5st,stone ground floor+chimneys Hogg Rock,timber upper shingle/board-batten,shake roof,embedded photos steep gable stone chimney gable end,board siding
b=B(REF,wall=(0.42, 0.34, 0.26),roof=(0.36, 0.3, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=6.2; TOTAL=9.6; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.6,w=1.05,arch=False,storefront=False,win_h=1.5)
chimneys(b,2,TOTAL+0.8,mat='stone')
band(b,0,3.2,'stone',0.16)
porch_front(b,FRONT,0.5,1.8,3.0,3)
# Independent review (separate agent, did not sculpt): stone ground floor raised, steeper shake roof, larger stone chimneys
finish(b,EAVE,TOTAL,['Santiam Pass Ski Lodge 1939-40 CCC Rustic 2.5st,stone ground floor+chimneys Hogg Rock,timber upper shingle/board-batten,shake roof,embedded photos steep gable stone chimney gable end,board siding','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 161'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
