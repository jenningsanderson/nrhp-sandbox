#!/usr/bin/env python3
"""MANUAL bespoke model 100007455 - Substitute nomination (Portland efiles; NPS not digitized) read + photos viewed: 1-story 1956 rectangular, Rom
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
 {'gersId':'a5631b3b-056f-4895-a5e5-70e11aa9446f','version':1,
  'outline':[[-122.6633986,45.5366928],[-122.6633993,45.5365768],[-122.6632652,45.5365764],[-122.6632646,45.5366924],[-122.6633986,45.5366928]]},
]
footprints.use(FOOTPRINTS, name='Dean’s Beauty Salon and Barber Shop')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('100007455',wall=(0.62, 0.36, 0.28),roof=(0.55, 0.54, 0.5),trim=(0.85, 0.8, 0.68),accent=(0.3, 0.42, 0.48))

b.walls(3.7)
band(b,3.45,3.7,'trim')
panels(b,2,1,1.0,2.6,0.95,arch=False,doors=())
panels(b,0,2,1.2,2.6,0.9,arch=False,doors=())
panels(b,1,5,0.7,2.9,1.5,mat='glass',doors=(1,3))  # south ribbon plate glass + two glazed doors
b.box('accent',-1.5,-6.9,2.6,3.5,2.6,0.18)  # blade sign over south facade
b.box('brick',3.4,-6.75,0,0.65,4.6,0.7)  # integral Roman-brick planter, east windows
b.box('trim',1.2,-6.9,0,3.2,0.14,0.14)  # pipe column at angled recess
b.box('brick',0,5.6,3.7,4.6,0.8,0.8)  # decommissioned brick chimney near north roof edge
b.flat_roof(3.7)
finish(b,3.7,3.95,evidence='Substitute nomination (Portland efiles; NPS not digitized) read + photos viewed: 1-story 1956 rectangular, Roman brick south facade, flat roof low parapet, two doors, plate-glass ribbon, east inset sloped windows with planter, blade sign, tilt-up concrete sides.',gaps='East sloped glazing modelled vertical; transom AC units omitted.',az=-35,materials=[{'kind': 'substituteNomination', 'url': 'http://efiles.portlandoregon.gov/Record/14649710/File/Document', 'cache': 'conflation/oregon/cache/100007455-SubstituteNomination.pdf', 'note': 'NPS pdfhost not digitized; City of Portland efiles nomination'}])
