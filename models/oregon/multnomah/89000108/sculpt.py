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
 {'gersId':'aff95e90-e4f0-446b-80c3-695048143b37','version':1,
  'outline':[[-122.6589531,45.5090046],[-122.6589529,45.5090759],[-122.6592899,45.5090766],[-122.6592902,45.5090148],[-122.6592082,45.5090145],[-122.6592083,45.5090049],[-122.6590905,45.5090047],[-122.6589531,45.5090046]]},
]
footprints.use(FOOTPRINTS, name='Portland Fire Station No. 23')
from _oregon_tranche1_helpers import band, prism, cone, gable_prism
from _oregon_helpers import panels
from _oregon_finish import finish
REF="89000108"; AZ=55
# Text+photo: 1913, 2-story rectangular masonry, flat roof/full parapet, east
# buff-brick symmetrical facade, 4 huge glazed wooden doors, 2 three-part
# round-arch 2nd-story windows, central bullseye, plaques, projecting cornice
# w/ scroll rafters+brackets; red/parged side walls, few 1/1 sash; rear
# 3-story stairwell above roof, SW rear gable addition. Footprint 26.3x8.0m:
# east edge0 = 7.9m facade (~25ft lot in text), depth ~86ft.
b=B(REF, wall=(0.55,0.32,0.24), roof=(0.30,0.28,0.26), trim=(0.85,0.78,0.64), accent=(0.35,0.22,0.16))
b.colors["buff"]=(0.76,0.62,0.42); b.colors["door"]=(0.42,0.30,0.18)
b.walls(7.4, mat="wall")
b.flat_roof(7.4)
# buff east facade overlay (edge0, x=12.9)
b.box("buff",13.02,1.65,0,7.4,0.22,7.9)
b.box("trim",13.18,1.65,6.72,7.18,0.55,8.15)          # projecting cornice
for y in (-1.6,4.9): b.box("trim",13.12,y,6.15,6.75,0.35,0.35)  # brackets
panels(b,0,4,0.05,3.65,w=1.35,mat="glass",ts=[0.14,0.38,0.62,0.86])  # 4 glazed doors
for y in (-1.05,0.85,2.75,4.65):  # glazed doors: white frame/mullions + solid bottom panel (photo)
    for h in (1.0,1.9,2.8): b.box("trim",13.24,y,h,h+0.08,0.08,1.35)
    for dy in (-0.45,0.0,0.45): b.box("trim",13.24,y+dy,0.55,3.62,0.08,0.07)
    b.box("trim",13.20,y,0.05,0.55,0.10,1.35)
for y in (-2.05,5.35): b.box("trim",13.18,y,0,6.7,0.12,0.12)  # drainpipes at facade edges (text)
b.box("trim",13.16,1.65,3.72,3.95,0.30,7.6)           # stone lintel
panels(b,0,2,4.15,6.02,w=1.45,arch=True,ts=[0.25,0.75])  # tall round-arch windows (photo)
for y in (-0.32,3.62):
    for dy in (-0.24,0.24): b.box("trim",13.26,y+dy,4.15,6.05,0.08,0.07)  # 3-part mullions
b.box("trim",13.16,1.65,5.32,5.88,0.18,0.56)          # small bullseye between arches (photo)
b.box("glass",13.24,1.65,5.42,5.78,0.12,0.36)
for y in (-0.35,3.65): b.box("buff",13.14,y,3.80,4.08,0.16,1.5)  # raised header rectangles below windows
b.box("trim",13.16,1.65,4.52,4.92,0.16,1.15)          # Engine #23 plaque below bullseye (photo)
b.box("trim",13.16,1.65,6.28,6.56,0.16,1.35)          # 19 PFD 13 plate above/between arches (photo)
# side sash windows (few, text) north edge1 / south edges5-6
# sides concealed by neighbours, only a few sash pierce them (text) - sparse, not a full rhythm
panels(b,1,2,4.7,6.25,w=0.9,ts=[0.35,0.7])
panels(b,6,1,4.7,6.25,w=0.9,ts=[0.5])
# rear 3-story stairwell rising above roof (west end)
b.box("wall",-11.4,2.6,0,9.7,3.0,2.6)
b.box("roof",-11.4,2.6,9.7,10.05,3.6,3.8)
b.box("glass",-9.75,2.6,7.9,9.1,0.14,0.9)
b.box("brick",-4.0,3.6,7.4,8.7,0.7,0.7)               # chimney
finish(b,7.4,10.05,
 ["Text: 2-story rectangular masonry, flat roof/full parapet; east buff-brick symmetrical facade; 4 huge glazed wooden doors w/ strap hinges + stone lintel; two 3-part round-arch 2nd-story windows w/ voussoirs, central bullseye, raised header rectangles, Engine #23 + PFD 1913 plaques, projecting cornice w/ scroll rafters/brackets; red/parged sides, few 1/1 sash; rear 3-story stairwell above roof, SW rear gable addition",
  "Photo viewed (eastern elevation): narrow 2-story facade, paired arched windows, bullseye, cornice, 4 glazed doors filling ground floor",
  "Footprint 26.3x8.0m, east facade 7.9m vs text 25ft lot width; Overture height 7.4m/2 floors adopted"],
 ["SW rear gable addition not separately volumed (footprint notch there; stairwell modelled, addition labelled gap); door 3x7 pane grid simplified to rails; buff colour from text (photo B/W)"],
 az=AZ, height_note="Overture 7.4m eave adopted; total 10.05m = rear 3-story stairwell from text")
