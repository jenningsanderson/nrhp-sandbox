#!/usr/bin/env python3
"""MANUAL bespoke model 93000023 - Scanned text read + photos: 2-story English Cottage, stucco ground / combed cedar shingle upper, multi-gable r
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
 {'gersId':'c488fd24-8201-48bf-b252-57963ccf68e3','version':1,
  'outline':[[-122.6511687,45.536347],[-122.6511673,45.5361833],[-122.6510191,45.5361839],[-122.6510205,45.5363476],[-122.6511687,45.536347]]},
]
footprints.use(FOOTPRINTS, name='Hancock Street Fourplex')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('93000023',wall=(0.55, 0.45, 0.38),roof=(0.25, 0.22, 0.2),trim=(0.88, 0.86, 0.8),accent=(0.55, 0.32, 0.24))

b.walls(6.2)
band(b,0,3.2,'stone')
panels(b,0,5,1.1,2.9,1.05,arch=False,doors=())
panels(b,0,5,4.0,5.8,1.05,arch=False,doors=())
panels(b,2,5,4.0,5.8,1.05,arch=False,doors=())
b.walls(3.2,0,'stone',b._offset(0.08))  # stucco ground story (stone mat approx)
b.porch(3,width_frac=0.34,h=3.1,depth=1.7)  # centre recessed porch, swept hood
panels(b,3,3,1.0,3.0,1.25,doors=(1,))  # leaded door + sidelights north
dormer(b,-3.6,7.4,6.0,90); dormer(b,3.6,7.4,6.0,90)  # eyebrow dormers round-head casements (gable approx)
b.chimney(-4.8,0,10.0); b.chimney(4.8,0,10.0)  # brick end chimneys
b.gable_roof(6.2,9.4,axis=[1,0])
finish(b,6.2,9.4,evidence='Scanned text read + photos: 2-story English Cottage, stucco ground / combed cedar shingle upper, multi-gable rolled eaves, eyebrow dormers, centre porch swept hood, brick end chimneys, cross gable rear.',gaps='Rolled thatch eaves approximated; shutters crescent cutouts omitted.',az=140)
