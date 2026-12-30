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
 {'gersId':'ff748c48-d64f-4a5f-bfeb-3de51680ccbe','version':1,
  'outline':[[-117.823896,44.7774089],[-117.8239129,44.7774093],[-117.8239108,44.777461],[-117.8239886,44.7774626],[-117.8239907,44.7774108],[-117.8240108,44.7774112],[-117.8240152,44.7773017],[-117.8240086,44.7773016],[-117.8239898,44.7772897],[-117.823962,44.7772897],[-117.8239459,44.7773021],[-117.8239003,44.7773011],[-117.823896,44.7774089]]},
]
footprints.use(FOOTPRINTS, name='Clark, Robert F. and Elizabeth, House')
from _oregon_helpers import T
from _oregon_finish import finish
REF="89001857";AZ=28
# Text+photos: 1880 Italianate Clark house 30x65 south, shiplap, sandstone,
# low hip bracket cornice, staggered quoins, 2st polygonal bay west front,
# hip portico east entry slender columns, elongated upper windows.
b=B(REF,wall=(0.88,0.83,0.71),roof=(0.40,0.37,0.33),trim=(0.96,0.93,0.86),accent=(0.50,0.40,0.29))
b.colors.update({"glass":(0.32,0.40,0.44),"stone":(0.66,0.60,0.50)})
t=T(b,0,1.1,0)
t.walls(0,0,9.4,17.5,1.0,mat="stone");t.walls(0,0,9.4,17.5,8.0,1.0,mat="wall")
t.hip(0,0,9.4,17.5,8.0,10.3,over=0.7)
for x in range(-44,45,8):t.box(x/10,-8.98,7.35,7.92,0.3,0.38,"trim")
for cx,cy in [(-4.7,-8.75),(4.7,-8.75),(-4.7,8.75),(4.7,8.75)]:
 for k in range(6):t.box(cx,cy,1.3+k*1.15,1.85+k*1.15,0.62,0.62,"trim")
# polygonal bay west of south facade
t.box(-2.5,-9.45,1.0,7.8,4.2,1.5,"wall");t.hip(-2.5,-9.45,4.6,1.9,7.8,8.9,over=0.25)
for h0 in (1.8,5.0):t.panel(-2.5,-10.22,0,-1,h0,h0+2.25,w=2.5)
# portico east entry
t.slab(2.8,-9.8,4.4,2.6,0.95,mat="stone");t.hip(2.8,-9.8,4.7,2.9,4.35,5.45,over=0.3)
for dx in (-1.9,1.9):t.box(2.8+dx,-10.95,0.95,4.25,0.24,0.24,"trim")
t.panel(2.8,-8.75,0,-1,0.95,3.95,w=1.35,mat="door")
t.panel(2.8,-8.75,0,-1,5.0,7.35,w=1.15)
for s in (1,-1):
 for y in (-5.5,0,5.5):
  t.panel(s*4.7,y,s,0,1.8,4.0,w=1.15);t.panel(s*4.7,y,s,0,5.0,7.35,w=1.1)
t.walls(0,10.3,7.5,3.2,3.6,mat="wall");t.hip(0,10.3,7.5,3.2,3.6,4.8,over=0.35)
t.box(-4.95,1.5,0,10.8,0.8,1.25,"brick");t.box(1.5,5.5,8.8,11.4,0.75,0.75,"brick")
finish(b,8.0,11.4,["Text Sec.7 + photos: Italianate low hip/brackets/quoins, polygonal bay, hip portico"],["Garage/pumphouse excluded","Render1->2 iteration in README.md"],az=AZ,height_note="Eave 8m hip 10.3m; queue height null")
