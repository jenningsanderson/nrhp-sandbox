#!/usr/bin/env python3
"""MANUAL bespoke model 97000899 - Text+photos: 50x80ft 2-story cast concrete, hip roof, corner bell tower pyramidal, bracketed cornice + square 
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
 {'gersId':'98bbfbc3-6532-45c2-879f-25450976bb39','version':2,
  'outline':[[-119.1952478,45.7419224],[-119.1954444,45.741923],[-119.195446,45.7416759],[-119.1952493,45.7416753],[-119.1952478,45.7419224]]},
]
footprints.use(FOOTPRINTS, name='Echo City Hall')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('97000899',wall=(0.8, 0.77, 0.7),roof=(0.25, 0.22, 0.2),trim=(0.85, 0.8, 0.68),accent=(0.55, 0.54, 0.5))

b.walls(7.6)
band(b,7.2,7.6,'trim')
panels(b,3,5,4.4,6.4,1.1,arch=False,doors=())
panels(b,0,3,4.4,6.4,1.1,arch=False,doors=())
panels(b,2,3,4.4,6.4,1.1,arch=False,doors=())
panels(b,1,2,4.4,6.2,1.0,arch=False,doors=())
panels(b,3,3,0.3,3.2,1.6,arch=True,doors=(1,))  # rusticated arched east entrance + paired windows
panels(b,2,3,0.3,3.2,1.8,arch=True,doors=(1,))  # south arched entrance / garage bay
b.tower(6.2,12.2,3.4,10.2,roof_h=2.6)  # corner bell tower, pyramidal roof on brackets
b.box('accent',6.2,12.2,12.8,13.6,0.16,0.16)  # tower finial (bell never installed)
b.gable_roof(7.6,9.2,hip=True)
finish(b,7.6,9.2,evidence='Text+photos: 50x80ft 2-story cast concrete, hip roof, corner bell tower pyramidal, bracketed cornice + square parapets, rusticated arched entrances E/S, west blind auditorium wall.',gaps='Footprint 15.3x27.3m vs text 50x80ft - slightly long, noted; tower corner from photos.',az=45,mismatch={'type': 'dimension-variance', 'queueDimsM': '15.3x27.3', 'textDimsFt': '50x80'})
