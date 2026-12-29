#!/usr/bin/env python3
"""MANUAL bespoke model 91001566 - Text+photos: Tudor Revival 2.5-story T-plan, brick first / stucco half-timber upper, octagonal tower Tudor arc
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
from _oregon_builder import B
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('91001566',wall=(0.55, 0.32, 0.24),roof=(0.25, 0.22, 0.2),trim=(0.88, 0.86, 0.8),accent=(0.42, 0.26, 0.2))

b.walls(7.4)
band(b,3.5,3.85,'trim')
panels(b,0,7,1.2,3.0,1.1,arch=False,doors=())
panels(b,8,7,1.2,3.0,1.1,arch=False,doors=())
panels(b,12,5,1.2,3.0,1.1,arch=False,doors=())
panels(b,14,4,4.2,6.0,1.1,arch=False,doors=())
b.walls(3.5,0,'brick',b._offset(0.14))  # rug brick first story
b.walls(7.4,3.5,'trim',b._offset(0.05))  # stucco half-timber upper (pattern simplified)
b.tower(10,-4,4.6,9.6,roof_h=3.2,mat='brick')  # octagonal entrance tower (square approx), conical roof
panels(b,9,2,0.3,3.2,1.6,arch=True,doors=(0,))  # Tudor arch cast-stone entry (approx edge)
b.box('stone',10,-6,0,0.8,10.0,4.0)  # south covered terrace base
b.chimney(-8,4,12.6); b.chimney(4,-6,11.8)
b.gable_roof(7.4,12.2,axis=[1,0])
finish(b,7.4,12.2,evidence='Text+photos: Tudor Revival 2.5-story T-plan, brick first / stucco half-timber upper, octagonal tower Tudor arch conical roof, south terrace, complex gable/hip, 1959 wing in footprint.',gaps='Tower octagon approximated square; queue height 6.3m too low for 2.5 stories+tower, modelled from photos.',az=45)
