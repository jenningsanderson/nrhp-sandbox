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
from _oregon_builder import B,record
from _t10_helpers import *
from _oregon_finish import finish
REF='14001160'; AZ=179
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# 1911-12 Craftsman 1.5st+full basement huge,wood shingle+brick Flemish accents,steep hip roof deep eaves curved brackets/purlins,broad entry porch,multiple brick chimneys,porte-cochere brick piers,embedded photos red shingle walls
b=B(REF,wall=(0.55, 0.3, 0.26),roof=(0.48, 0.42, 0.36),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=5.8; TOTAL=9.0; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.6,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.72,3.0,3.4,4)
chimneys(b,3,TOTAL+1.2)
dormers_front(b,FRONT,2,EAVE,TOTAL)
# Independent review (separate agent, did not sculpt): porte-cochere-scale porch, taller brick chimneys per embedded photos
finish(b,EAVE,TOTAL,['1911-12 Craftsman 1.5st+full basement huge,wood shingle+brick Flemish accents,steep hip roof deep eaves curved brackets/purlins,broad entry porch,multiple brick chimneys,porte-cochere brick piers,embedded photos red shingle walls','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 179'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
