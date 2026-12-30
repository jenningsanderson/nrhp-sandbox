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
 {'gersId':'e7350376-5c70-4662-932e-2e9fb8393552','version':3,
  'outline':[[-122.713709,42.1941056],[-122.7137962,42.193997],[-122.7136624,42.193938],[-122.7136718,42.1939262],[-122.7135747,42.1938834],[-122.7134781,42.1940038],[-122.713709,42.1941056]]},
]
footprints.use(FOOTPRINTS, name='Pracht, Humboldt, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='81000489'; AZ=119  # independent-review render3 azimuth: principal front elevation (front edge outward ~31deg)
# Pracht, Humboldt, House, Ashland — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1910 Bungalow 2st+basement ~45x45ft, transverse gable, pair front dormers, veranda full facade 4 piers, deep reddish-brown lap siding white trim, east brick chimney; photo dark veranda/dormers
b=B(REF,wall=(0.36, 0.26, 0.19),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.55, 0.3, 0.22))
EAVE=5.8; TOTAL=8.6; FLOORS=2; FRONT=5  # front edge outward azimuth ~31deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.98,depth=2.0,h=min(3.0,EAVE-0.4),cols=4)  # porch per Sec7/photo
dormers_front(b,FRONT,2,EAVE,TOTAL)  # dormers per Sec7/photo
chimneys(b,1,TOTAL+0.55)  # chim per Sec7/photo
# Independent review fix: held confirmed: oversize footprint vs ~45x45ft house; render2 rear, pair of front dormers/veranda invisible, azimuth corrected to east front
finish(b,EAVE,TOTAL,['Sec7: 1910 Bungalow 2st+basement ~45x45ft, transverse gable, pair front dormers, veranda full facade 4 piers, deep reddish-brown lap siding white trim, east brick chimney; photo dark veranda/dormers', 'Queue footprint 326m2 height 6.257350444793701 score 70.4 front edge 5 (az 31)'],['Footprint 326m2/14-22m vs nomination ~45x45ft (13.7x13.7m,188m2); oversize/merges veranda-adjacent mass, needs rematch; modelled on footprint as held packet, excluded from publishable','Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 326m2/14-22m vs nomination ~45x45ft (13.7x13.7m,188m2); oversize/merges veranda-adjacent mass, needs rematch',mismatch='footprint-oversize',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
