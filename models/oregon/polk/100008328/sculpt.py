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
 {'gersId':'774fa818-1b24-44b7-8b18-fb72041661d6','version':1,
  'outline':[[-123.3154761,44.9219298],[-123.3160132,44.9219344],[-123.3160137,44.9219038],[-123.3160149,44.9218368],[-123.3159237,44.9218361],[-123.3159269,44.9216437],[-123.315481,44.9216399],[-123.3154761,44.9219298]]},
]
footprints.use(FOOTPRINTS, name='Dallas Cinema')
from _oregon_helpers import T
from _oregon_finish import finish
REF="100008328";AZ=18
# SUBSTITUTE Oregon Heritage/Restore Oregon: 1890s two-part Commercial Style
# furniture store converted 1948 Art Moderne cinema, neon marquee, box
# office, masonry/brick repainted, south courthouse square frontage.
b=B(REF,wall=(0.78,0.68,0.55),roof=(0.40,0.38,0.35),trim=(0.94,0.89,0.78),accent=(0.62,0.24,0.20))
b.colors.update({"glass":(0.38,0.50,0.52),"neon":(0.95,0.45,0.25),"conc":(0.72,0.68,0.60)})
b.walls(8.6,0,"wall")
t=T(b,3.5,-4.9,0)
t.slab(0,2,40,27,8.95,mat="roof",thick=0.3)
t.box(0,-11.8,7.7,9.3,41,0.5,"trim");t.box(0,-11.85,4.55,5.0,41,0.4,"trim")
for x in range(-18,19,6):t.panel(x,-11.65,0,-1,5.55,7.45,w=2.6,arch=True)
# marquee + box office south
t.slab(0,-14.6,19,5.8,4.85,mat="accent",thick=0.6)
t.box(0,-16.95,3.65,5.55,17,0.35,"neon")
for x in (-7.5,7.5):t.box(x,-16.4,0.35,4.45,0.35,0.35,"trim")
t.box(0,-13.2,0.25,3.55,4.6,2.6,"glass");t.slab(0,-13.2,5.2,3.2,3.85,mat="trim",thick=0.22)
for x in (-13,-8.5,8.5,13):t.panel(x,-11.65,0,-1,0.45,4.25,w=3.4)
t.panel(0,-11.65,0,-1,0.25,4.25,w=5.2,mat="door")
t.box(0,-12.15,5.0,8.9,1.15,0.55,"accent");t.box(0,-12.5,6.0,8.5,0.28,0.28,"neon")
for s in (1,-1):
 for y in (-6,0,6,12):t.panel(s*20.5,y,s,0,2.2,5.6,w=1.6)
finish(b,8.6,9.3,["SUBSTITUTE Oregon Heritage: two-part commercial block, 1948 Art Moderne conversion, neon marquee/box office"],["Nomination not digitized; marquee lettering omitted, auditorium volume from footprint","Render1->2 iteration in README.md"],az=AZ,height_note="2-part block parapet 9.3m; queue height null")
