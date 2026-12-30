#!/usr/bin/env python3
"""MANUAL bespoke model 06001034 - Scanned text read + photos: 200x185ft full-block 1-story+mezzanine Spanish Colonial stucco, four corner 2-stor
Evidence: nomination text read + photos viewed (substitute/text-only labelled
in metadata where applicable); render-vs-photo iteration; Overture footprint
roots/orients it. No generic generator, no photo textures."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'7899eea2-f8df-43ad-bd74-39015075f637','version':2,
  'outline':[[-122.6574102,45.5171071],[-122.6576069,45.5171061],[-122.6576018,45.5165883],[-122.6568184,45.5165921],[-122.6568208,45.5168397],[-122.6568235,45.5171099],[-122.6574102,45.5171071]]},
]
footprints.use(FOOTPRINTS, name='Grand Central Public Market')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('06001034',wall=(0.8, 0.74, 0.64),roof=(0.55, 0.5, 0.45),trim=(0.85, 0.8, 0.68),accent=(0.6, 0.25, 0.18))

b.walls(6.4)
band(b,2.95,3.3,'trim')
panels(b,1,14,3.4,5.8,2.4,arch=False,doors=())
panels(b,2,15,3.4,5.8,2.4,arch=False,doors=())
panels(b,5,12,3.4,5.8,2.4,arch=False,doors=())
panels(b,3,7,3.4,5.8,2.4,arch=False,doors=())
panels(b,4,7,3.4,5.8,2.4,arch=False,doors=())
b.walls(3.1,2.85,'accent',b._offset(1.1))  # flat metal marquee wrapping all sides (band)
panels(b,2,14,0.4,2.8,2.8,mat='glass',doors=(7,))  # south retail entrances
panels(b,5,12,0.4,2.8,2.8,mat='glass',doors=(6,))  # north main entrance / storefronts
[b.tower(x,y,10.0,8.6,roof_h=2.4) for x,y in [(-25,-23),(25,-23),(-25,23),(25,23)]]  # four corner 2-story towers, pyramidal terra-cotta hip
[panels(b,2,3,6.6,8.0,1.0,arch=True,ts=[0.06,0.1,0.14])]  # tower arched triple windows (approx)
b.flat_roof(6.4)
finish(b,6.4,9.6,evidence='Scanned text read + photos: 200x185ft full-block 1-story+mezzanine Spanish Colonial stucco, four corner 2-story towers pyramidal terra-cotta roofs arched triples, ribbon mezzanine windows, marquee all sides, storefronts.',gaps='Tower positions at footprint corners approx; corrugated sheathing era not modelled.',az=45)
