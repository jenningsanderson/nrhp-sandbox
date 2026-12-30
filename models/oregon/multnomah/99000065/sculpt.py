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
 {'gersId':'b26cf544-e606-4fa8-9367-0e357803b832','version':1,
  'outline':[[-122.7089668,45.5247067],[-122.7089728,45.5247183],[-122.7090295,45.5247084],[-122.7090367,45.5247141],[-122.7090452,45.5247169],[-122.7090604,45.5247156],[-122.7090673,45.5247116],[-122.7090712,45.5247066],[-122.7090724,45.5247017],[-122.7090708,45.5246959],[-122.7091552,45.5246805],[-122.7091334,45.5246212],[-122.709013,45.5246421],[-122.7090099,45.5246334],[-122.7089421,45.5246464],[-122.7089514,45.5246698],[-122.708921,45.5246762],[-122.7089308,45.5247132],[-122.7089668,45.5247067]]},
]
footprints.use(FOOTPRINTS, name='Wilson--South House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='99000065'; AZ=-136
# Wilson--South House, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 1.5st Norman Farmhouse stucco+cedar shakes, steep hipped roofs slate-simulating shingles, conical-roof tower front center, brick porches, 2st bay, central brick chimney pots, garage west eyebrow hip; photos front north tower/garage
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.42, 0.36, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.25, 0.3, 0.28))
EAVE=4.9; TOTAL=8.8; FRONT=9
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,1,1,1,2.9,w=1.05,arch=False,door_at=None)  # edge 1 L=4.6m floor0
panels(b,9,3,1,2.9,w=1.05,arch=False,door_at=1)  # edge 9 L=6.8m floor0
panels(b,10,2,1,2.9,w=1.05,arch=False,door_at=None)  # edge 10 L=6.8m floor0
panels(b,11,3,1,2.9,w=1.05,arch=False,door_at=None)  # edge 11 L=9.7m floor0
panels(b,13,2,1,2.9,w=1.05,arch=False,door_at=None)  # edge 13 L=5.5m floor0
panels(b,14,1,1,2.9,w=1.05,arch=False,door_at=None)  # edge 14 L=2.7m floor0
panels(b,15,1,1,2.9,w=1.05,arch=False,door_at=None)  # edge 15 L=2.5m floor0
panels(b,16,1,1,2.9,w=1.05,arch=False,door_at=None)  # edge 16 L=4.2m floor0
panels(b,17,1,1,2.9,w=1.05,arch=False,door_at=None)  # edge 17 L=2.9m floor0
prism(b,-2.2,2.4,2.05,0,6.6,mat='wall',n=18); cone(b,-2.2,2.4,2.45,6.6,9.6,mat='roof',n=18)
b.box('brick',bcx+1,bcy,0,9.4,1.1,1.1)
b.porch(9,width_frac=0.4,h=3.2,depth=1.6)
dormer(b,bcx+4,bcy+3.4,5.4,w=1.3,d=1.2,h=1.3,yaw=0)
# Independent review fix: steep hipped roof slab overshot the stucco/shake house; rebuilt footprint-following hip, conical tower retained.
finish(b,EAVE,TOTAL,['Nomination: 1.5st Norman Farmhouse stucco+cedar shakes, steep hipped roofs slate-simulating shingles, conical-roof tower front center, brick porches, 2st bay, central brick chimney pots, garage west eyebrow hip; photos front north tower/garage', 'Queue footprint 128m2 height 8.0 floors 2 score 100.0 front edge 9'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
