#!/usr/bin/env python3
"""MANUAL bespoke model 05001555 - Text+photos: 50x100ft 2-story red brick, shallow gable behind 8ft parapet, terra-cotta bracket cornice S/E, tr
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
 {'gersId':'ff8fe26d-3b00-4e97-a512-1e5be29280ef','version':1,
  'outline':[[-121.5134578,45.7092299],[-121.5136509,45.709231],[-121.513653,45.7089905],[-121.5136542,45.7089603],[-121.5135957,45.70896],[-121.5134611,45.7089592],[-121.5134578,45.7092299]]},
]
footprints.use(FOOTPRINTS, name='First National Bank of Hood River')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('05001555',wall=(0.55, 0.32, 0.24),roof=(0.55, 0.54, 0.5),trim=(0.85, 0.8, 0.68),accent=(0.42, 0.26, 0.2))

b.walls(8.8)
band(b,4.1,4.45,'trim')
band(b,7.9,8.8,'trim')
panels(b,0,4,4.8,7.0,1.6,arch=False,doors=())
panels(b,1,3,4.8,7.0,1.4,arch=False,doors=())
panels(b,5,7,4.8,7.0,1.6,arch=False,doors=())
panels(b,5,7,1.2,3.6,1.6,arch=False,doors=())
panels(b,4,3,4.8,7.0,2.0); panels(b,3,1,4.8,7.0,1.6)  # tripartite upper south
panels(b,4,3,0.3,3.8,2.2,mat='glass',doors=(0,))  # main double doors westernmost south bay, recessed marble
# cornice brackets simplified to band
# corner clock omitted iter2 (floating in render)
b.chimney(0,12,11.2)  # stucco chimney centre west parapet (approx)
b.flat_roof(8.8)
finish(b,8.8,10.6,evidence='Text+photos: 50x100ft 2-story red brick, shallow gable behind 8ft parapet, terra-cotta bracket cornice S/E, tripartite upper windows, soldier lintels, basement storefronts east, corner clock.',gaps='North party wall plain; west stucco party wall simplified.',az=-45)
