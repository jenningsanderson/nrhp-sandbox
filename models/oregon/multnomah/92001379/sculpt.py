#!/usr/bin/env python3
"""MANUAL bespoke model 92001379 - Scanned text read + photos: 28x39ft main + back addition, 2-story roughcast stucco, low hip central chimney, c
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
 {'gersId':'1339cfef-e68c-4fc9-a1ec-a000f1b6ab7c','version':1,
  'outline':[[-122.7029902,45.5081795],[-122.7029914,45.5083538],[-122.7031083,45.5083525],[-122.7031083,45.5082458],[-122.7030596,45.5082458],[-122.7030584,45.5081792],[-122.7029902,45.5081795]]},
]
footprints.use(FOOTPRINTS, name='Green, Bertha M. and Marie A., House')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('92001379',wall=(0.88, 0.86, 0.8),roof=(0.25, 0.22, 0.2),trim=(0.85, 0.8, 0.68),accent=(0.35, 0.45, 0.35))

b.walls(6.0)
panels(b,0,6,1.1,2.9,1.05,arch=False,doors=())
panels(b,0,6,3.9,5.7,1.05,arch=False,doors=())
panels(b,2,4,3.9,5.7,1.05,arch=False,doors=())
panels(b,4,3,1.1,2.9,1.05,arch=False,doors=())
panels(b,1,3,3.9,5.7,1.2)  # north symmetrical upper casements / french doors balcony
panels(b,1,3,1.1,2.9,1.2,doors=(1,))
panels(b,0,2,3.9,5.7,0.8,arch=True,ts=[0.35,0.65])  # elongated oval windows east entry facade
# entry hood removed iter3 (floating slab)
b.chimney(0,0,8.6)  # single brick chimney centre
b.gable_roof(6.0,7.8,hip=True)
finish(b,6.0,7.8,evidence='Scanned text read + photos: 28x39ft main + back addition, 2-story roughcast stucco, low hip central chimney, copper bellcast hood, oval windows E/W, north symmetrical french doors, metal casement groups, south ells.',gaps='Hillside daylight ground floor simplified to grade.',az=55)
