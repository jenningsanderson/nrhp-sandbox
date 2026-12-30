#!/usr/bin/env python3
"""MANUAL bespoke model 100007086 - Substitute nomination (West Linn; NPS not digitized) read + photos viewed: 1936 2-story dark red rug brick Fle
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
 {'gersId':'7d783f88-5bb9-4d42-8259-eb85e91f03b1','version':1,
  'outline':[[-122.6107428,45.3600483],[-122.6108911,45.3601671],[-122.6110836,45.3600476],[-122.6109345,45.3599294],[-122.6107428,45.3600483]]},
]
footprints.use(FOOTPRINTS, name='Historic City Hall')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('100007086',wall=(0.52, 0.3, 0.26),roof=(0.55, 0.54, 0.5),trim=(0.85, 0.8, 0.68),accent=(0.42, 0.26, 0.2))

b.walls(8.6)
band(b,4.15,4.5,'brick')
band(b,8.05,8.6,'brick')
panels(b,0,5,4.8,7.2,1.15,arch=True,doors=())
panels(b,1,4,4.8,7.2,1.15,arch=True,doors=())
panels(b,3,5,4.8,7.2,1.15,arch=True,doors=())
panels(b,0,3,0.4,3.9,2.8,mat='glass',doors=(1,))  # north 3 storefront bays infilled (front approx edge0)
panels(b,0,6,4.8,7.4,1.05,arch=True)  # upper two groups of three arched casements fanlights
# plaque omitted iter3
t=T(b,-6,-8,41); t.walls(0,0,9,6,6.8,0,'accent'); t.slab(0,0,9.4,6.4,7.05,'roof')  # rear stucco elevator addition stepped down
b.chimney(-6,4,10.4)  # brick chimney west
b.flat_roof(8.6)
finish(b,8.6,9.5,evidence='Substitute nomination (West Linn; NPS not digitized) read + photos viewed: 1936 2-story dark red rug brick Flemish, flat parapet, north 3 storefront bays, upper arched casement groups fanlights, belt course, metope cornice, rear stucco addition.',gaps='Front edge assignment from rotated footprint approx; rear addition position approx.',az=45,materials=[{'kind': 'substituteNomination', 'url': 'https://westlinnoregon.gov/sites/default/files/fileattachments/communications/page/54306/final_nomination_application_city_hall_and_area_history.pdf', 'cache': 'conflation/oregon/cache/100007086-SubstituteNomination.pdf', 'note': 'NPS pdfhost not digitized; City of West Linn nomination PDF'}])
