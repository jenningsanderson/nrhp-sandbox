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
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'eff91202-6c68-4af5-8369-5a29cfb4f8ff','version':1,
  'outline':[[-122.4070204,45.5373729],[-122.4072129,45.5373758],[-122.4072177,45.5372226],[-122.4072591,45.5372232],[-122.4072642,45.5370607],[-122.4072228,45.5370601],[-122.4072244,45.537008],[-122.4071784,45.5370073],[-122.4071804,45.536943],[-122.407084,45.5369415],[-122.407082,45.537005],[-122.407038,45.5370043],[-122.4070361,45.5370636],[-122.4069205,45.5370619],[-122.406922,45.5370145],[-122.4069869,45.5370155],[-122.4069905,45.5369012],[-122.4069571,45.5369007],[-122.4069603,45.5367974],[-122.406857,45.5367959],[-122.4068581,45.5367592],[-122.4066609,45.5367562],[-122.4066597,45.5367948],[-122.4064377,45.5367914],[-122.4064367,45.5368267],[-122.4063418,45.5368252],[-122.406343,45.5367885],[-122.4057819,45.5367799],[-122.4057778,45.5369099],[-122.406343,45.5369186],[-122.4063441,45.5368827],[-122.4064349,45.5368841],[-122.4064338,45.5369199],[-122.4066679,45.5369235],[-122.4066674,45.5369393],[-122.4067066,45.5369399],[-122.4067044,45.5370103],[-122.4067575,45.5370111],[-122.4067561,45.5370561],[-122.40665,45.5370545],[-122.4066516,45.5370008],[-122.4066057,45.5370001],[-122.4066078,45.5369321],[-122.4065109,45.5369306],[-122.4065088,45.5369992],[-122.4064637,45.5369985],[-122.4064606,45.5370962],[-122.4064217,45.5370956],[-122.4064182,45.5372093],[-122.4064571,45.5372099],[-122.4064523,45.5373647],[-122.4066405,45.5373676],[-122.4066445,45.537238],[-122.4070244,45.5372438],[-122.4070204,45.5373729]]},
]
footprints.use(FOOTPRINTS, name='Multnomah County Poor Farm')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='90000844'; AZ=35
# Multnomah County Poor Farm, Troutdale — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: Georgian main building H plan red brick, hip roof dormers+central belvedere, large stepped/curvilinear central dormer flanked barrel dormers, wide porch, arched window heads; photo main facade (complex: main bldg modelled)
b=B(REF,wall=(0.62, 0.3, 0.24),roof=(0.35, 0.34, 0.33),trim=(0.88, 0.84, 0.76),accent=(0.45, 0.25, 0.2))
EAVE=9.0; TOTAL=12.5; FRONT=28  # front edge compass 181deg L=44.1m vs nomination/photo front 0deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=15.0m floor0
panels(b,0,4,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 0 L=15.0m floor1
panels(b,0,4,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 0 L=15.0m floor2
panels(b,1,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=16.9m floor0
panels(b,1,5,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 1 L=16.9m floor1
panels(b,1,5,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 1 L=16.9m floor2
panels(b,2,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=3.2m floor0
panels(b,2,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 2 L=3.2m floor1
panels(b,2,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 2 L=3.2m floor2
panels(b,3,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=18.0m floor0
panels(b,3,5,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 3 L=18.0m floor1
panels(b,3,5,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 3 L=18.0m floor2
panels(b,4,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=3.2m floor0
panels(b,4,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 4 L=3.2m floor1
panels(b,4,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 4 L=3.2m floor2
panels(b,5,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 5 L=5.8m floor0
panels(b,5,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 5 L=5.8m floor1
panels(b,5,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 5 L=5.8m floor2
panels(b,6,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 6 L=3.6m floor0
panels(b,6,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 6 L=3.6m floor1
panels(b,6,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 6 L=3.6m floor2
panels(b,7,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 7 L=7.1m floor0
panels(b,7,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 7 L=7.1m floor1
panels(b,7,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 7 L=7.1m floor2
panels(b,8,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 8 L=7.5m floor0
panels(b,8,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 8 L=7.5m floor1
panels(b,8,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 8 L=7.5m floor2
panels(b,9,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 9 L=7.0m floor0
panels(b,9,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 9 L=7.0m floor1
panels(b,9,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 9 L=7.0m floor2
panels(b,10,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 10 L=3.4m floor0
panels(b,10,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 10 L=3.4m floor1
panels(b,10,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 10 L=3.4m floor2
panels(b,11,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 11 L=6.6m floor0
panels(b,11,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 11 L=6.6m floor1
panels(b,11,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 11 L=6.6m floor2
panels(b,12,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 12 L=9.0m floor0
panels(b,12,3,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 12 L=9.0m floor1
panels(b,12,3,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 12 L=9.0m floor2
panels(b,13,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 13 L=5.2m floor0
panels(b,13,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 13 L=5.2m floor1
panels(b,13,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 13 L=5.2m floor2
panels(b,14,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 14 L=5.1m floor0
panels(b,14,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 14 L=5.1m floor1
panels(b,14,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 14 L=5.1m floor2
panels(b,15,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 15 L=12.6m floor0
panels(b,15,4,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 15 L=12.6m floor1
panels(b,15,4,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 15 L=12.6m floor2
panels(b,16,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 16 L=2.6m floor0
panels(b,16,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 16 L=2.6m floor1
panels(b,16,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 16 L=2.6m floor2
panels(b,17,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 17 L=11.4m floor0
panels(b,17,3,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 17 L=11.4m floor1
panels(b,17,3,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 17 L=11.4m floor2
panels(b,18,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 18 L=8.1m floor0
panels(b,18,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 18 L=8.1m floor1
panels(b,18,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 18 L=8.1m floor2
panels(b,19,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 19 L=4.1m floor0
panels(b,19,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 19 L=4.1m floor1
panels(b,19,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 19 L=4.1m floor2
panels(b,20,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 20 L=15.4m floor0
panels(b,20,4,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 20 L=15.4m floor1
panels(b,20,4,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 20 L=15.4m floor2
panels(b,21,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 21 L=4.3m floor0
panels(b,21,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 21 L=4.3m floor1
panels(b,21,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 21 L=4.3m floor2
panels(b,22,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 22 L=17.3m floor0
panels(b,22,5,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 22 L=17.3m floor1
panels(b,22,5,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 22 L=17.3m floor2
panels(b,23,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 23 L=3.9m floor0
panels(b,23,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 23 L=3.9m floor1
panels(b,23,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 23 L=3.9m floor2
panels(b,24,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 24 L=7.4m floor0
panels(b,24,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 24 L=7.4m floor1
panels(b,24,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 24 L=7.4m floor2
panels(b,25,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 25 L=4.1m floor0
panels(b,25,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 25 L=4.1m floor1
panels(b,25,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 25 L=4.1m floor2
panels(b,26,12,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 26 L=43.8m floor0
panels(b,26,12,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 26 L=43.8m floor1
panels(b,26,12,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 26 L=43.8m floor2
panels(b,27,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 27 L=14.4m floor0
panels(b,27,4,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 27 L=14.4m floor1
panels(b,27,4,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 27 L=14.4m floor2
panels(b,28,12,0.90,2.55,w=1.05,arch=False,door_at=6)  # edge 28 L=44.1m floor0
panels(b,28,12,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 28 L=44.1m floor1
panels(b,28,12,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 28 L=44.1m floor2
panels(b,29,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 29 L=4.0m floor0
panels(b,29,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 29 L=4.0m floor1
panels(b,29,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 29 L=4.0m floor2
panels(b,30,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 30 L=7.1m floor0
panels(b,30,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 30 L=7.1m floor1
panels(b,30,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 30 L=7.1m floor2
panels(b,31,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 31 L=4.0m floor0
panels(b,31,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 31 L=4.0m floor1
panels(b,31,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 31 L=4.0m floor2
panels(b,32,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 32 L=18.3m floor0
panels(b,32,5,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 32 L=18.3m floor1
panels(b,32,5,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 32 L=18.3m floor2
panels(b,34,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 34 L=3.1m floor0
panels(b,34,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 34 L=3.1m floor1
panels(b,34,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 34 L=3.1m floor2
panels(b,35,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 35 L=7.8m floor0
panels(b,35,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 35 L=7.8m floor1
panels(b,35,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 35 L=7.8m floor2
panels(b,36,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 36 L=4.1m floor0
panels(b,36,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 36 L=4.1m floor1
panels(b,36,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 36 L=4.1m floor2
panels(b,37,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 37 L=5.0m floor0
panels(b,37,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 37 L=5.0m floor1
panels(b,37,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 37 L=5.0m floor2
panels(b,38,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 38 L=8.3m floor0
panels(b,38,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 38 L=8.3m floor1
panels(b,38,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 38 L=8.3m floor2
panels(b,39,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 39 L=5.9m floor0
panels(b,39,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 39 L=5.9m floor1
panels(b,39,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 39 L=5.9m floor2
panels(b,40,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 40 L=3.6m floor0
panels(b,40,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 40 L=3.6m floor1
panels(b,40,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 40 L=3.6m floor2
panels(b,41,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 41 L=7.5m floor0
panels(b,41,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 41 L=7.5m floor1
panels(b,41,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 41 L=7.5m floor2
panels(b,42,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 42 L=7.6m floor0
panels(b,42,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 42 L=7.6m floor1
panels(b,42,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 42 L=7.6m floor2
panels(b,43,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 43 L=7.6m floor0
panels(b,43,2,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 43 L=7.6m floor1
panels(b,43,2,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 43 L=7.6m floor2
panels(b,44,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 44 L=3.5m floor0
panels(b,44,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 44 L=3.5m floor1
panels(b,44,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 44 L=3.5m floor2
panels(b,45,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 45 L=10.8m floor0
panels(b,45,3,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 45 L=10.8m floor1
panels(b,45,3,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 45 L=10.8m floor2
panels(b,46,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 46 L=3.0m floor0
panels(b,46,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 46 L=3.0m floor1
panels(b,46,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 46 L=3.0m floor2
panels(b,47,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 47 L=12.6m floor0
panels(b,47,3,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 47 L=12.6m floor1
panels(b,47,3,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 47 L=12.6m floor2
panels(b,48,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 48 L=3.0m floor0
panels(b,48,1,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 48 L=3.0m floor1
panels(b,48,1,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 48 L=3.0m floor2
panels(b,49,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 49 L=17.1m floor0
panels(b,49,5,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 49 L=17.1m floor1
panels(b,49,5,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 49 L=17.1m floor2
panels(b,50,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 50 L=14.7m floor0
panels(b,50,4,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 50 L=14.7m floor1
panels(b,50,4,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 50 L=14.7m floor2
panels(b,51,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 51 L=14.3m floor0
panels(b,51,4,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 51 L=14.3m floor1
panels(b,51,4,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 51 L=14.3m floor2
panels(b,52,8,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 52 L=29.6m floor0
panels(b,52,8,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 52 L=29.6m floor1
panels(b,52,8,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 52 L=29.6m floor2
panels(b,53,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 53 L=14.3m floor0
panels(b,53,4,3.90,5.55,w=1.05,arch=False,door_at=None)  # edge 53 L=14.3m floor1
panels(b,53,4,6.90,8.55,w=1.05,arch=False,door_at=None)  # edge 53 L=14.3m floor2
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.box('trim',b.cx,b.cy,TOTAL-0.6,TOTAL+1.6,5.0,5.0)
cone(b,b.cx,b.cy,3.8,TOTAL+1.6,TOTAL+3.4,mat='roof',n=10)
for s in (-0.25,0.25):
 x=mid[0]+(c[0]-a[0])*s-n[0]*0.4; y=mid[1]+(c[1]-a[1])*s-n[1]*0.4; dormer(b,x,y,EAVE-0.45,w=1.15,d=1.4,h=1.15,yaw=yaw)
b.porch(FRONT,width_frac=0.55,h=3.1,depth=2.0)
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
# Independent review (separate agent, tranche7): central belvedere + stepped central dormer + wide porch (S7 H-plan main bldg)
belvedere(b,b.cx,b.cy,5.0,5.0,TOTAL-1.2,TOTAL+0.9)
gablet(b,FRONT,0.5,5.0,EAVE-0.8,TOTAL+0.4)
porch_cols(b,FRONT,0.5,3.6,2.6,6)
finish(b,EAVE,TOTAL,['Georgian main building H plan red brick, hip roof dormers+central belvedere, large stepped/curvilinear central dormer flanked barrel dormers, wide porch, arched window heads; photo main facade (complex: main bldg modelled)','Queue footprint 3642m2 height 5.9 floors None score 119.8 front edge 28'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
