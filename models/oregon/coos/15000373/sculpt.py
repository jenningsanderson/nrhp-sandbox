#!/usr/bin/env python3
"""MANUAL bespoke model 15000373 - Text + embedded photos: 72x42.5ft 2-story poured concrete Neoclassical, north temple front 3 bays 4 Ionic colu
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
 {'gersId':'54a67c78-7bd5-4ee6-a7f2-706035d42d13','version':2,
  'outline':[[-124.4144176,43.1188427],[-124.4144023,43.1189713],[-124.4145716,43.118982],[-124.4145943,43.1187903],[-124.4144251,43.1187796],[-124.4144176,43.1188427]]},
]
footprints.use(FOOTPRINTS, name='First National Bank of Bandon')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('15000373',wall=(0.85, 0.8, 0.68),roof=(0.55, 0.54, 0.5),trim=(0.88, 0.86, 0.8),accent=(0.72, 0.6, 0.45))

b.walls(8.6)
band(b,7.6,8.6,'trim')
panels(b,0,4,4.6,6.8,1.2,arch=False,doors=())
panels(b,2,4,4.6,6.8,1.2,arch=False,doors=())
panels(b,3,2,1.2,3.2,1.2,arch=False,doors=())
[b.box('trim',-5.4+i*3.6,11.6,0,7.6,0.62,0.62) for i in range(4)]  # 4 full-height squared Ionic engaged columns, north temple front
b.box('trim',0,11.7,7.6,8.7,15.2,0.8)  # tall entablature
[b.box('trim',-6+i*1.2,11.7,8.7,9.35,0.28,0.28) for i in range(11)]  # ornamental balustrade
panels(b,1,3,4.6,6.9,1.7)  # paired 1/1 upper each bay
panels(b,1,3,0.4,3.6,2.5,mat='glass',doors=(1,))  # display windows + recessed centre entry
b.box('accent',-7.9,2,0,5.5,0.35,9.0)  # west external stair (diagonal simplified as slab wall)
b.gable_roof(8.6,9.6,axis=[0,1])
finish(b,8.6,9.6,evidence='Text + embedded photos: 72x42.5ft 2-story poured concrete Neoclassical, north temple front 3 bays 4 Ionic columns, paired upper, display lower, entablature + balustrade, shallow front gable behind.',gaps='Photos PDF placeholder; photos embedded in Text PDF viewed. Party walls plain.',az=140)
