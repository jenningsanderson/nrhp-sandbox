# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'28b23d12-75d3-4029-88db-c733eba9ac20','version':1,
  'outline':[[-122.6590059,45.4491497],[-122.6590061,45.4491555],[-122.6591751,45.4491387],[-122.6591748,45.4491308],[-122.6591887,45.4491296],[-122.6591802,45.4490886],[-122.6591663,45.4490899],[-122.6591628,45.4490713],[-122.6592571,45.4490617],[-122.6592434,45.4489954],[-122.659145,45.4490051],[-122.6591449,45.4490012],[-122.6590022,45.4490156],[-122.6589969,45.4489863],[-122.6589484,45.4489912],[-122.6589809,45.4491521],[-122.6590059,45.4491497]]},
]
footprints.use(FOOTPRINTS, name='Carey, Judge Charles Henry and Mary Bidwell, House')
from _oregon_helpers import T
from _oregon_finish import finish
REF="100008329";AZ=35
# SUBSTITUTE ONLY: nomination not digitized; sources confirm Carey/Avalon
# house, 1950 S Carey Ln, 1 building+3 structures, queue 2 floors/7.8m.
# No reliable architectural description found, so conservative footprint-
# rooted 2st massing is HELD pending nomination/photo verification.
b=B(REF,wall=(0.82,0.76,0.66),roof=(0.38,0.35,0.31),trim=(0.94,0.90,0.82),accent=(0.48,0.39,0.30))
b.colors.update({"glass":(0.32,0.40,0.44),"stone":(0.64,0.60,0.53)})
b.walls(0.8,0,"stone");b.walls(6.4,0.8,"wall");b.gable_roof(6.4,9.4,axis=[1,0],hip=True)
t=T(b,0.1,-0.6,0)
t.slab(0,-10.3,13,2.8,3.75,mat="roof",thick=0.2)
for x in (-6,-3,0,3,6):t.box(x,-11.55,0.45,3.65,0.28,0.28,"trim")
t.slab(0,-10.3,13,2.8,0.5,mat="stone")
t.panel(0,-9.3,0,-1,0.5,3.45,w=1.4,mat="door")
for fl,h0 in [(0,1.35),(1,4.35)]:
 for x in (-8,-4.5,4.5,8):t.panel(x,-9.3,0,-1,h0,h0+2.0,w=1.15)
 for x in (-8,-4,0,4,8):t.panel(x,8.2,0,1,h0,h0+2.0,w=1.15)
 for y in (-5,0,5):t.panel(11.8,y,1,0,h0,h0+2.0,w=1.1);t.panel(-11.8,y,-1,0,h0,h0+2.0,w=1.1)
t.box(5,0,8.0,10.6,0.85,0.85,"brick")
finish(b,6.4,10.6,["SUBSTITUTE: Carey/Avalon identity/address and 2-floor queue data only; footprint-rooted conservative massing"],["HELD: nomination text/photos not digitized and no reliable substitute architectural description located; roof/porch/openings unverified","Render1->2 iteration in README.md"],held=True,held_reason="Nomination not digitized; substitute sources insufficient to verify architectural form",az=AZ,height_note="2 floors eave 6.4m; Overture 7.8m")
