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
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'800749fe-49f0-4617-94d8-3b4c18c9a45e','version':1,
  'outline':[[-122.6551695,45.5192704],[-122.6551694,45.5192601],[-122.6551684,45.5189965],[-122.6547764,45.5189973],[-122.6547775,45.5192712],[-122.6551695,45.5192704]]},
]
footprints.use(FOOTPRINTS, name='Portland Fire Station No. 7')
from _oregon_tranche1_helpers import band, prism, cone, gable_prism, hip_prism, rect
from _oregon_helpers import panels
from _oregon_finish import finish
REF="89000109"; AZ=150
# Text+photos: original 2-story red combed-brick firehouse ~50x100ft, low
# gable roof, north front 3 bays (2 sectional garage doors west, 3 windows
# east bay; 9 multi-pane casements above in 3 groups w/ red tile hoods on
# corbelled supports), concrete pilasters/belt course/sills, central stucco
# gable dormer w/ oval 6/6 window + flagpole, hip extensions, 12ft brick
# chimney, south stepped parapet, wooden cornice + header frieze. East
# non-contributing 1964 1.5-story mechanics garage (flat roof, garage door
# north) + 1930 gabled shiplap handball court on part of it adjacent to old
# building. Footprint 30.6x30.3m = whole 100x110ft complex in text, so
# subdivided west original / east addition, heights differentiated.
b=B(REF, wall=(0.58,0.30,0.22), roof=(0.32,0.30,0.28), trim=(0.82,0.78,0.70), accent=(0.62,0.24,0.16))
b.colors["stucco"]=(0.84,0.80,0.70); b.colors["siding"]=(0.66,0.60,0.50); b.colors["door"]=(0.38,0.34,0.30)
# original west half: x -10.2..5.1, y -20..10.3
b.box("wall",-2.55,-4.85,0,7.6,15.3,30.3)
b.walls(4.12,3.82,"trim",rect(-2.55,-4.85,15.55,30.55))  # belt course (walls only, no slab deck)
b.walls(7.62,7.18,"trim",rect(-2.55,-4.85,15.6,30.6))    # cornice/frieze
gable_prism(b,-2.55,-4.85,15.3,30.3,7.6,9.15,axis="y",over=0.35,gable_mat="roof")  # gable ends roof-clad/hip extensions, not brick  # low gable, ridge N-S (text); hip extensions flanking dormer are small (photo)
# central stucco dormer on north front + oval window + flagpole
b.box("stucco",-2.55,9.9,7.4,9.7,6.2,2.8)             # stucco dormer proud of north front (photo)
gable_prism(b,-2.55,9.9,6.2,2.8,9.7,10.6,axis="y",over=0.25,gable_mat="stucco")
b.box("glass",-2.55,11.36,8.35,9.25,0.85,0.14)        # oval window (rect. approx.)
b.box("trim",-2.55,9.9,10.4,12.6,0.14,0.14)           # flagpole
# hip extensions either side of dormer omitted in render2: read as roof clutter vs photo
b.box("wall",-2.55,-14.0,8.6,11.2,0.95,0.95)          # 12ft brick chimney (rooted in roof)
for k,w in enumerate((7.5,5.5,3.5)):                  # south stepped parapet
    b.box("wall",-2.55,-19.85,7.6,8.15+k*0.55,w,0.5)
# north front (footprint edge4 runs east->west; west half t=0.5..1)
panels(b,4,9,4.75,6.85,w=0.85,ts=[0.545+0.05*i for i in range(9)])
for i in range(9):  # red tile hoods
    x=20.4-(0.545+0.05*i)*30.6; b.box("accent",x,10.55,6.90,7.20,1.15,0.50)
panels(b,4,2,0.05,3.45,w=2.7,mat="door",ts=[0.80,0.93])       # garage doors west
panels(b,4,3,1.05,3.35,w=0.95,ts=[0.56,0.63,0.70])            # east-bay windows
for x in (-9.9,-5.1,0.2,4.8): b.box("trim",x,10.42,0,3.82,0.55,0.28)  # pilasters
# west elevation (edge1) paired casements; basement windows
panels(b,1,6,4.75,6.85,w=0.85,ts=[0.14+0.14*i for i in range(6)])  # west (undocumented, sparse)
panels(b,1,4,1.05,3.35,w=0.95,ts=[0.2+0.2*i for i in range(4)])
# EAST elevation of original, exposed in both photos (addition is set back to the south):
# paired casements + tile hoods above, paired windows/doors below, concrete belt (text)
b.box("trim",5.18,4.15,3.82,4.12,0.18,12.3)
for y in (8.6,5.6,2.6):
    for dy in (-0.55,0.55): b.box("glass",5.22,y+dy,4.75,6.85,0.14,0.80)
    b.box("accent",5.38,y,6.90,7.20,0.50,2.0)
for y in (8.6,5.6):
    for dy in (-0.55,0.55): b.box("glass",5.22,y+dy,1.05,3.35,0.14,0.85)
b.box("door",5.22,1.8,0.05,2.6,0.14,1.0); b.box("door",5.22,-0.6,0.05,2.6,0.14,1.0)
# east addition: 1.5-story flat-roof garage x 5.1..20.4, SET BACK south (y -20..-2)
# so the original east elevation stays exposed as in both photos; its garage
# door faces north on the set-back face (text: street face, not flush front)
b.box("siding",12.75,-11.0,0,4.8,15.3,18.0)
b.box("roof",12.75,-11.0,4.8,5.05,15.6,18.3)
b.box("trim",12.75,-1.92,0,3.85,4.0,0.16); b.box("door",12.75,-1.82,0.05,3.6,3.6,0.16)
# 1930 gabled shiplap handball court adjacent to original, on addition
b.box("siding",8.1,-8.0,4.8,6.6,5.0,11.0)
gable_prism(b,8.1,-8.0,5.0,11.0,6.6,7.5,axis="y",over=0.3,gable_mat="siding")
finish(b,7.6,12.6,
 ["Text: original 2-story red combed-brick ~50x100ft, low gable roof, north 3-bay front (2 garage doors west, 3 windows east, 9 casements above w/ red tile hoods), concrete belt/pilasters/sills, stucco gable dormer w/ oval window + flagpole, hip extensions, brick chimney, south stepped parapet; east 1964 1.5-story flat-roof mechanics garage + 1930 gabled shiplap handball court adjacent to old building; whole complex ~100x110ft",
  "Photos viewed (north+east elevations): brick 2-story block, belt course, tile-hooded casement rows, garage bays, central stucco dormer gable",
  "Footprint 30.6x30.3m matches text whole-complex dimensions; subdivided west original/east addition with differentiated heights, addition labelled non-contributing in text; independent review: addition set back south so original east elevation is exposed as in both photos, true N-S gable ridge"],
 ["Footprint merges original + non-contributing addition (as text dimensions do); internal division at mid-width inferred from 50ft original width and addition setback inferred from photos showing east elevation exposed - division/setback line is the main uncertainty",
  "Skylights/ducts omitted; Overture height 4.8m matches addition only, original eave 7.6m from 2 stories+photo"],
 az=AZ, height_note="Eave 7.6m original 2-story (photo/text); total 12.6m flagpole, roof ridge 9.5m, chimney 11.2m; Overture 4.8m = addition height")
