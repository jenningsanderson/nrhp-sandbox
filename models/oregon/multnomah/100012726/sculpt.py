#!/usr/bin/env python3
"""MANUAL bespoke model 100012726 - Substitute Oregon SHPO record only (NPS not digitized, no photos): 2.5-story wood drop siding, staggered front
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
 {'gersId':'6d067847-139c-4282-8224-ce6082c4fad5','version':2,
  'outline':[[-122.6947786,45.5310382],[-122.6949838,45.5310388],[-122.6949842,45.5309655],[-122.6947791,45.5309649],[-122.6947786,45.5310382]]},
]
footprints.use(FOOTPRINTS, name='Devers, Arthur H., House')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('100012726',wall=(0.75, 0.7, 0.6),roof=(0.25, 0.22, 0.2),trim=(0.88, 0.86, 0.8),accent=(0.35, 0.45, 0.35))

b.walls(6.2)
band(b,0,0.7,'stone')
panels(b,0,4,1.0,2.6,1.0,arch=False,doors=())
panels(b,0,4,3.8,5.6,1.0,arch=False,doors=())
panels(b,2,4,1.0,2.6,1.0,arch=False,doors=())
panels(b,2,4,3.8,5.6,1.0,arch=False,doors=())
panels(b,3,2,0.3,2.8,1.1,mat='glass',doors=(0,))
panels(b,3,2,3.8,5.6,1.1)
t=T(b,6.8,0,0)
t.walls(0,-2.0,3.4,3.6,6.4,0,'wall'); t.gable(0,-2.0,3.4,3.6,6.4,8.9,axis='u')  # staggered front gable, fishscale+bullseye
t.walls(0,2.1,3.0,3.4,6.0,0,'wall'); t.gable(0,2.1,3.0,3.4,6.0,8.3,axis='u')  # second staggered gable
bay(b,8.2,0,0); bay(b,0,4.3,90); bay(b,0,-4.3,-90)  # faceted bays E ground, N/S full-height
b.gable_roof(6.2,9.2,axis=[1,0])
finish(b,6.2,9.2,evidence='Substitute Oregon SHPO record only (NPS not digitized, no photos): 2.5-story wood drop siding, staggered front gables (fishscale/bullseye + rectangular shingles, flared), three faceted bays, stained glass. TEXT-ONLY, not photo-reviewed.',gaps='No nomination photos available; colours/gable proportions inferred from record text, labelled text-only.',az=55,materials=[{'kind': 'substituteRecord', 'url': 'https://heritagedata.prd.state.or.us/historic/index.cfm?do=v.dsp_printRecord&resultDisplay=50643', 'cache': 'conflation/oregon/cache/100012726-SubstituteRecord.html', 'note': 'NPS pdfhost not digitized; Oregon Historic Site Record, text only'}])
