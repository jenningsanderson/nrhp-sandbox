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
 {'gersId':'068bfe4b-9600-4c9c-aa54-fb6bcd2783c3','version':1,
  'outline':[[-122.8908885,42.0436138],[-122.8908881,42.0435667],[-122.8908245,42.043567],[-122.8908249,42.0436142],[-122.8908885,42.0436138]]},
]
footprints.use(FOOTPRINTS, name='Dutchman Peak Lookout')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='00000509'; AZ=60  # independent-review render3 azimuth: principal front elevation (front edge outward ~90deg)
# Dutchman Peak Lookout, Ashland — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1927 D-6 cupola lookout ground cabin 12x12ft hip wood-shingle roof, cupola 6x6ft, window banks each wall, catwalk 3ft rail, clapboard stone foundation; photo cupola catwalk
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.42, 0.36, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=3.2; TOTAL=6.4; FLOORS=1; FRONT=2  # front edge outward azimuth ~90deg per nomination/photo
b.pts=[(b.cx+(x-b.cx)*0.69,b.cy+(y-b.cy)*0.69) for x,y in b.pts]  # reviewer: 12x12ft cabin inside catwalk outline
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,4.9,hip=True)  # main hip below cupola (render1 buried cupola)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
cupola_lookout(b,EAVE,TOTAL)  # cupola per Sec7/photo
# Independent review fix: walls filled catwalk outline (5.3m square) instead of 12x12ft cabin, cupola cap read as flat diamond; cabin footprint scaled to 3.7m about centroid so catwalk surrounds it, azimuth to front
finish(b,EAVE,TOTAL,['Sec7: 1927 D-6 cupola lookout ground cabin 12x12ft hip wood-shingle roof, cupola 6x6ft, window banks each wall, catwalk 3ft rail, clapboard stone foundation; photo cupola catwalk', 'Queue footprint 28m2 height None score 67.0 front edge 2 (az 90)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
