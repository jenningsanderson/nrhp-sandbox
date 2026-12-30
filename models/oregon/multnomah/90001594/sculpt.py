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
 {'gersId':'4c0575e4-f4c0-4039-972d-9e8270976007','version':1,
  'outline':[[-122.6945166,45.5258181],[-122.6945185,45.5258648],[-122.6945192,45.5258829],[-122.6945215,45.5259386],[-122.6945682,45.5259376],[-122.6945684,45.5259424],[-122.6946454,45.5259408],[-122.6946932,45.5259399],[-122.6946936,45.5259513],[-122.6947899,45.5259493],[-122.6947861,45.5258559],[-122.6947711,45.5258562],[-122.6947694,45.5258131],[-122.6946406,45.5258156],[-122.6945166,45.5258181]]},
]
footprints.use(FOOTPRINTS, name='Buck Apartment Building')
from _oregon_helpers import T
from _oregon_finish import finish
REF="90001594";AZ=252
# Text+photos: 1910 Ewart 5st Buck, 50x65 lot, plaster base, orange-brown
# 2nd, cream brick upper 3, segmental arches, octagonal bays, corner
# balconies, heavy console cornice. Front west on NW 21st.
b=B(REF,wall=(0.86,0.80,0.68),roof=(0.35,0.33,0.30),trim=(0.92,0.88,0.78),accent=(0.45,0.32,0.22))
b.colors.update({"base":(0.78,0.74,0.66),"brown":(0.62,0.42,0.28),"glass":(0.30,0.38,0.42)})
b.walls(3.3,0,"base");b.walls(6.5,3.3,"brown");b.walls(15.6,6.5,"wall");t0=T(b,-1.4,-0.6,0);t0.slab(0,0,20.5,14.5,15.85,mat="roof",thick=0.25)
t=T(b,-1.4,-0.6,0)
# west street facade x~-10.7 relative t
t.panel(-10.7,0,-1,0,0.05,5.6,w=2.0,arch=True,mat="door")
for y in (-4.6,4.6):
 t.panel(-10.7,y,-1,0,0.5,2.9,w=3.6)
 t.panel(-10.7,y,-1,0,3.8,6.1,w=3.2,arch=True)
t.panel(-10.7,0,-1,0,3.9,6.0,w=1.8,arch=True)
for fl in range(3):
 h0=7.1+fl*3.0
 for y in (-1.1,1.1):t.panel(-10.7,y,-1,0,h0,h0+2.1,w=1.0)
 for y in (-5.2,5.2): # octagonal bay approximated faceted box
  t.box(-11.15,y,h0-0.25,h0+2.45,1.1,3.0,"wall");t.panel(-11.72,y,-1,0,h0,h0+2.1,w=1.7)
  t.box(-11.0,y*1.28,h0-0.35,h0-0.05,2.0,1.6,"trim") # corner balcony
  t.box(-11.9,y*1.28,h0-0.05,h0+0.75,0.12,1.6,"accent")
for y in range(-6,7,2):t.box(-11.25,y,14.75,15.55,1.15,0.45,"trim")
t.box(-11.35,0,15.45,16.05,1.45,15.2,"accent")
for fl in range(5):
 h0=0.8+fl*3.0
 for x in (-7,-2,3,8):
  t.panel(x,7.6,0,1,h0,h0+1.9,w=1.0);t.panel(x,-7.7,0,-1,h0,h0+1.9,w=1.0)
finish(b,15.6,16.05,["Text Sec.7 + photos viewed: 1910 five-story Buck, plaster base/orange-brown second/cream upper brick, segmental arches, octagonal bays, corner balconies, console cornice"],["Octagonal bays faceted as boxes; rear sleeping porches not detailed","Render1->2 iteration in README.md"],az=AZ,height_note="5 stories to 15.6m, cornice 16.05m; Overture 15.9m")
