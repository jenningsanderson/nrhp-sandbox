#!/usr/bin/env python3
"""MANUAL bespoke model 100005723 - Substitute nomination (NPS not digitized) read + photos viewed: 3-story off-white brick 1910 Foster Hotel, fla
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
 {'gersId':'38dba975-a9c1-4cb0-bc24-052212ff6d57','version':1,
  'outline':[[-122.6733242,45.5249132],[-122.6733157,45.5246377],[-122.6725766,45.5246489],[-122.6725851,45.5249244],[-122.6726573,45.5249233],[-122.6728309,45.5249207],[-122.6733242,45.5249132]]},
]
footprints.use(FOOTPRINTS, name='Darcelle XV')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('100005723',wall=(0.82, 0.78, 0.7),roof=(0.55, 0.54, 0.5),trim=(0.85, 0.8, 0.68),accent=(0.6, 0.25, 0.18))

b.walls(11.2)
band(b,3.9,4.25,'trim')
band(b,10.9,11.25,'trim')
panels(b,0,12,4.6,6.2,1.0,arch=False,doors=())
panels(b,0,12,8.0,9.6,1.0,arch=False,doors=())
panels(b,1,16,4.6,6.2,1.0,arch=False,doors=())
panels(b,1,16,8.0,9.6,1.0,arch=False,doors=())
panels(b,2,10,4.6,6.2,1.0,arch=False,doors=())
panels(b,2,10,8.0,9.6,1.0,arch=False,doors=())
panels(b,0,10,0.4,3.4,2.0,mat='glass',doors=(4,5))
panels(b,1,14,0.4,3.4,2.2,mat='glass',doors=(7,))
b.box('accent',-29.2,-4,0,4.6,0.35,3.2)  # Darcelle blade sign, west storefront
b.box('accent',-28.6,-4,3.5,3.75,1.6,4.2)  # entry canopy south bay of venue
for i in range(5): b.box('accent',-28.9,6,2.2+i*1.9,2.35+i*1.9,0.8,4.5)  # west fire-escape landings
b.flat_roof(11.2)
finish(b,11.2,12.1,evidence='Substitute nomination (NPS not digitized) read + photos viewed: 3-story off-white brick 1910 Foster Hotel, flat parapet roof, west storefronts, Darcelle two bays with x-transom, blade sign, entry canopy; footprint is whole building.',gaps='Nomination focuses on ground-floor venue; upper-floor bay rhythm from elevation drawing/photos; lightwells not modelled.',az=-55,materials=[{'kind': 'substituteNomination', 'url': 'http://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/SG100005723.pdf', 'cache': 'conflation/oregon/cache/100005723-SubstituteNomination.pdf', 'note': 'NPS pdfhost not digitized; Oregon SHPO nomination PDF'}])
