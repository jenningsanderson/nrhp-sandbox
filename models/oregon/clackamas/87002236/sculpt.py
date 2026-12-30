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
 {'gersId':'09fa0e6f-cd57-470b-8499-d2dfced32ce1','version':1,
  'outline':[[-122.7065749,45.4128919],[-122.7059503,45.4129149],[-122.7059164,45.4129161],[-122.7059191,45.4129452],[-122.7050488,45.4129733],[-122.7050677,45.4132623],[-122.7060046,45.413232],[-122.7060013,45.4131813],[-122.7065948,45.4131594],[-122.7065826,45.4129953],[-122.7067675,45.4129885],[-122.7067604,45.412894],[-122.7065756,45.4129008],[-122.7065749,45.4128919]]},
]
footprints.use(FOOTPRINTS, name='Lake Oswego Hunt Club Ensemble')
from _t10_helpers import *
from _oregon_finish import finish
REF='87002236'; AZ=180
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Ensemble: arena 106x240ft bowstring arch trusses lean-to side aisles spectator seating,tongue-groove fir,adjoining barn 99x152+32x55 annexes,photo S/E arena arched end + N elevation long low aisle
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.3, 0.28, 0.26),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=6.0; TOTAL=11.5; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
barrel(b,EAVE,TOTAL)
openings(b,FRONT,1,EAVE,spacing=6,w=1.05,arch=False,storefront=False,win_h=0.9)
band(b,3.6,4.25,'accent',0.1)
# Independent review (separate agent, did not sculpt): held confirmed: arena+barn merged 134m; raised barrel peak toward photo arched end
finish(b,EAVE,TOTAL,['Ensemble: arena 106x240ft bowstring arch trusses lean-to side aisles spectator seating,tongue-groove fir,adjoining barn 99x152+32x55 annexes,photo S/E arena arched end + N elevation long low aisle','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour', 'Footprint mismatch: merged ensemble'],materials=None,held=True,held_reason='HELD ensemble footprint 3909m2 merges arena+barn+annexes (134m long); one roof volume cannot represent both',mismatch='merged ensemble',az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
