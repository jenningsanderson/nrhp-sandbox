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
 {'gersId':'9a40e3bb-7dc9-4e1c-9f9a-3bd6cdf7ad91','version':1,
  'outline':[[-122.5932565,45.3605142],[-122.5931511,45.3606125],[-122.5932305,45.3606547],[-122.5933359,45.3605563],[-122.5932565,45.3605142]]},
]
footprints.use(FOOTPRINTS, name='Buena Vista Social Clubhouse')
from _oregon_helpers import T
from _oregon_finish import finish
REF="100005321";AZ=25
# SUBSTITUTE: NPS nomination not digitized. Oregon SHPO/Federal Register
# summary via search: National Folk, weatherboard, asphalt roof, concrete/
# wood foundation, 1601 Jackson St. Form rooted in 1-story footprint;
# openings/porch are labelled inference, not nomination evidence.
b=B(REF,wall=(0.88,0.85,0.76),roof=(0.36,0.34,0.32),trim=(0.96,0.94,0.88),accent=(0.45,0.38,0.30))
b.colors.update({"glass":(0.32,0.40,0.44),"conc":(0.68,0.66,0.60)})
b.walls(0.7,0,"conc");b.walls(4.4,0.7,"wall")
t=T(b,0.2,1.5,0);t.gable(0,0,14.4,15.5,4.4,7.0,axis="v",over=0.45)
t.slab(0,-8.6,10.5,2.4,3.55,mat="roof",thick=0.18)
for x in (-4.8,-1.6,1.6,4.8):t.box(x,-9.55,0.35,3.45,0.24,0.24,"trim")
t.slab(0,-8.6,10.5,2.4,0.38,mat="conc")
t.panel(0,-7.75,0,-1,0.35,3.2,w=1.5,mat="door")
for x in (-4.5,4.5):t.panel(x,-7.75,0,-1,1.25,3.25,w=1.5)
for s in (1,-1):
 for y in (-4,0,4):t.panel(s*7.2,y,s,0,1.25,3.25,w=1.25)
t.panel(0,7.8,0,1,0.35,3.0,w=1.3,mat="door")
t.box(3.8,2.5,5.8,8.0,0.75,0.75,"brick")
finish(b,4.4,8.0,["SUBSTITUTE SOURCE (nomination not digitized): National Folk clubhouse, weatherboard walls, asphalt roof, concrete/wood foundation; 1-story Overture footprint"],["Porch/opening layout inferred from folk clubhouse form, not verified in nomination photos; label retained","Render1->2 iteration in README.md"],az=AZ,height_note="1 story eave 4.4m ridge 7m; queue height null")
