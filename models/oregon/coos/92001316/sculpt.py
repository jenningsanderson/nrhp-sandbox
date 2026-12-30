# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys,math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'2b3b49f5-3a03-49ab-aec0-1f4cf9b6494e','version':4,
  'outline':[[-124.1867316,43.1771537],[-124.1867303,43.1770832],[-124.1864652,43.1770859],[-124.1864663,43.1771494],[-124.1864805,43.1771492],[-124.186481,43.1771765],[-124.1864245,43.1771771],[-124.186427,43.1773126],[-124.1864833,43.177312],[-124.1864834,43.1773205],[-124.1867331,43.177318],[-124.1867316,43.1772353],[-124.1866432,43.1772362],[-124.1866417,43.1771546],[-124.1867316,43.1771537]]},
]
footprints.use(FOOTPRINTS, name='St. James Episcopal Church')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="92001316"; AZ=20
# Text+photos viewed: 1897 Gothic Revival, white shiplap, steep shake gable,
# south entry wing, stained glass, hexagonal copper-spired cupola (1938) at
# west ridge, north shingle parish hall (1920s/1938), flat east classroom wing.
b=B(REF,wall=(0.92,0.90,0.84),roof=(0.23,0.20,0.18),trim=(0.96,0.94,0.88),accent=(0.35,0.42,0.40))
b.colors["shingle"]=(0.42,0.36,0.30); b.colors["copper"]=(0.30,0.48,0.42); b.colors["stained"]=(0.45,0.55,0.62)
b.walls(3.1)  # footprint-rooted U-plan base
b.box("roof",1.2,-0.65,3.05,3.3,13.2,9.1)  # connector roof filling U notch (render1 hole)
# sanctuary nave+chancel, south strip of footprint
b.box("wall",-1.7,-9.1,0,4.3,21.8,7.9); gable_prism(b,-1.7,-9.1,21.8,7.9,4.3,8.7,axis="x")
# south entry vestibule wing (photo cross-gable, board-and-batt gable)
b.box("wall",-4.2,-11.6,0,4.6,3.6,5.2); gable_prism(b,-4.2,-11.6,3.6,5.2,4.6,7.3,axis="y")  # indep: taller entry wing per photo
b.box("trim",-4.2,-14.28,0.25,3.6,2.1,0.14); b.box("door",-4.2,-14.36,0.35,3.4,1.7,0.14); b.box("stone",-4.2,-15.1,0,0.35,3.2,1.7); b.box("stone",-4.2,-15.7,0,0.18,3.6,0.9)  # recessed doors+steps
# north parish hall, shingle siding, lower gable
b.box("shingle",-2.5,8.45,0,3.5,20.2,9.1); gable_prism(b,-2.5,8.45,20.2,9.1,3.5,5.4,axis="x")  # indep: parish roof lower/shallower per west photo
# west connector + east flat-roof classroom wing (1953, cement shingles)
b.box("wall",-8.95,-0.65,0,3.3,7.3,9.1); gable_prism(b,-8.95,-0.65,7.3,9.1,3.3,5.2,axis="y")
b.box("shingle",10.1,3.3,0,3.5,4.6,18.0); b.box("roof",10.1,3.3,3.5,3.75,5.0,18.4)
# stained-glass nave windows south + tripartite west gable window
for x in (-10.5,-7.5,0.5,3.5,6.5): b.box("stained",x,-13.12,2.0,3.6,0.95,0.14)  # indep: small south windows per photo, not tall slits
for dy in (-1.1,0,1.1): b.box("stained",-12.72,-9.1+dy,1.2,4.1,0.14,0.85)
b.box("stained",-12.72,-9.1,5.2,6.6,0.14,1.4)
for x in range(-10,7,4): b.box("glass",x,13.12,1.2,2.7,1.1,0.14)  # parish 6/1 sash, north
for y in range(-3,11,4): b.box("glass",12.52,y,1.2,2.6,0.14,1.4)
# hexagonal cupola + copper spire + cross at west end of nave ridge
prism(b,-9.6,-9.1,0.78,8.5,10.2,mat="trim",n=6); cone(b,-9.6,-9.1,0.88,10.2,15.3,mat="copper",n=6)  # indep: tall slender spire per photos (was stubby)
b.box("trim",-9.6,-9.1,14.9,16.5,0.3,0.3); b.box("trim",-9.6,-9.1,15.9,16.15,1.0,0.3)  # cross attached at spire tip
finish(b,4.3,16.5,
 ["Text: 1897 Gothic Revival, shiplap/clapboard, steep shake gable, nave 40x26ft + chancel, south entry wing, stained glass, hexagonal cupola with copper spire+cross (1938), north shingle parish hall, flat east classroom wing",
  "Photos viewed: white church, dark steep roof, cross-gable south vestibule with steps, hex spire near west gable, tripartite west window; shingle parish hall north"],
 ["U-plan sub-volume boundaries inferred from footprint notches; cupola height estimated from photo proportions"],
 az=AZ,height_note="Overture heightM 4.45 is eave-scale only; total from photo proportions of steep roof+spire")
