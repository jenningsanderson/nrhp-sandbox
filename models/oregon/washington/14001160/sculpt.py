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
 {'gersId':'b3cbebc8-3fa7-4834-a8cf-75bfc0e24dff','version':1,
  'outline':[[-122.9045288,45.5273431],[-122.9045295,45.5273753],[-122.9045377,45.5273753],[-122.9045379,45.5273842],[-122.90452,45.5273844],[-122.90452,45.5273824],[-122.9044806,45.5273828],[-122.904445,45.5273831],[-122.9044461,45.5274361],[-122.9044819,45.5274358],[-122.904521,45.5274354],[-122.9045208,45.5274276],[-122.9045297,45.5274275],[-122.9045298,45.5274328],[-122.9045437,45.5274327],[-122.9045446,45.5274793],[-122.9045908,45.5274789],[-122.9045911,45.5274929],[-122.9045992,45.5274928],[-122.9045998,45.5275211],[-122.9046109,45.527521],[-122.904611,45.527529],[-122.9046817,45.5275283],[-122.9046816,45.5275203],[-122.9046946,45.5275202],[-122.9046941,45.5274919],[-122.9047005,45.5274918],[-122.9047003,45.5274778],[-122.9047463,45.5274774],[-122.9047454,45.5274308],[-122.9047625,45.5274306],[-122.9047617,45.5273908],[-122.904745,45.527391],[-122.9047445,45.5273677],[-122.9047568,45.5273676],[-122.9047568,45.5273665],[-122.9047632,45.5273665],[-122.9047628,45.5273435],[-122.9047563,45.5273436],[-122.9047555,45.5273003],[-122.9045389,45.5273024],[-122.9045389,45.5273043],[-122.9045397,45.527343],[-122.9045288,45.5273431]]},
]
footprints.use(FOOTPRINTS, name='McDonald, Malcolm, House')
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
