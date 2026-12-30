#!/usr/bin/env python3
"""MANUAL bespoke model 87000307 - Text+photos: 3-story wood frame, raised brick basement, hip roof projecting gables, north wrap porch + balcony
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
 {'gersId':'9116f9cb-4a33-44e5-9982-e3d8697b7d88','version':2,
  'outline':[[-122.695161,45.5208681],[-122.6952216,45.5208865],[-122.6952648,45.5208162],[-122.6952761,45.5208199],[-122.6953089,45.5207674],[-122.6952793,45.5207581],[-122.6952964,45.5207314],[-122.6951751,45.5206936],[-122.6951621,45.5207154],[-122.6951212,45.5207024],[-122.6951093,45.5207203],[-122.6950994,45.5207166],[-122.6950929,45.5207265],[-122.6950745,45.5207209],[-122.6950562,45.5207507],[-122.6950745,45.5207562],[-122.6950246,45.5208345],[-122.6951134,45.5208622],[-122.6951121,45.5208641],[-122.6951558,45.520878],[-122.695161,45.5208681]]},
]
footprints.use(FOOTPRINTS, name='Durham--Jacobs House')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('87000307',wall=(0.8, 0.76, 0.68),roof=(0.25, 0.22, 0.2),trim=(0.88, 0.86, 0.8),accent=(0.55, 0.32, 0.24))

b.walls(7.8)
band(b,0,1.1,'brick')
band(b,3.35,3.6,'trim')
panels(b,15,4,1.0,2.8,1.1,arch=False,doors=())
panels(b,15,4,4.2,6.0,1.1,arch=False,doors=())
panels(b,6,4,1.0,2.8,1.1,arch=False,doors=())
panels(b,6,4,4.2,6.0,1.1,arch=False,doors=())
b.porch(16,width_frac=0.85,h=3.4,depth=2.2)  # north wrap porch
b.porch(1,width_frac=0.55,h=3.4,depth=2.0)  # west entry porch, Ionic pairs
# balcony slab removed iter3
panels(b,1,2,4.0,6.8,1.6,arch=True)  # round stained-glass over west entry
bay(b,9.5,-2,0)  # 2-story projecting bay east
dormer(b,0,-8,7.8,-90)  # gabled wall dormer south
b.chimney(-7,0,11.4)  # brick exterior chimney west, corbelled
b.gable_roof(7.8,11.0,hip=True)
finish(b,7.8,11.0,evidence='Text+photos: 3-story wood frame, raised brick basement, hip roof projecting gables, north wrap porch + balcony Tuscan pairs, west entry arched stained glass, east 2-story bay, dentil eaves, brick chimney.',gaps='Garage (Mission gable) not in house footprint, omitted; complex footprint simplified by extrusion.',az=125)
