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
from _oregon_builder import B, record, render, ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish

REF="96001050"; AZ=215  # NW photo viewpoint: north window bank + west vestibule
# HELD: queue footprint (2179m2, 55x64m) is the modern 1947 school across the
# road (text p.5-1), NOT the 1889 one-room schoolhouse 24x32ft (7.3x9.8m).
# Sculpt true form at footprint centroid; held for rematch, do not publish sited.
# Text/photos: single-story balloon frame, front-gabled main volume facing west,
# 7x14ft gabled vestibule centred on west front (belfry removed after 1943,
# bell cote missing at nomination), shiplap/drop siding white, boxed eaves,
# pent hood over entry, rock-pier foundation w/ waterskirt, tall 4/4 sash:
# north bank of 7 contiguous (c.1930), south wall blind/shingle-covered,
# rear (east) blind, west windows flanking vestibule.
b=B(REF, wall=(0.92,0.90,0.85), roof=(0.25,0.24,0.23), trim=(0.72,0.80,0.86))  # indep review: white w/ light-blue trim (text)
cx,cy=b.cx,b.cy
# main volume 9.8 (E-W) x 7.3, eave 3.6 ridge 6.1 (photo steep pitch)
b.box("stone",cx,cy,0,0.45,9.9,7.4)            # rock pier/waterskirt base
b.box("wall",cx,cy,0.4,3.6,9.8,7.3)
gable_prism(b,cx,cy,9.8,7.3,3.6,6.1,axis="x",over=0.35)
# vestibule/ante room west: text 14ft WIDE x 7ft DEEP (4.27x2.13m), 8ft8 ceiling
# indep review fix: was 3.0x2.4 (near-square, too narrow vs photos 2-3)
vx=cx-9.8/2-1.07
b.box("wall",vx,cy,0.35,2.8,2.13,4.27)
gable_prism(b,vx,cy,2.13,4.27,2.8,4.15,axis="x",over=0.28)
b.colors["door"]=(0.88,0.86,0.80)              # pale flush door (photo 3)
b.box("door",vx-1.10,cy,0.05,2.1,0.14,0.92)   # west entry
shed(b,vx-1.35,cy,0.62,1.5,2.55,2.32,-1,0)    # pent hood over door only
b.box("stone",vx-1.45,cy,0,0.16,0.85,1.3)     # step/ramp
for sgn in (-1,1):  # small 24x30in ante windows, one each side (text)
    b.box("trim",vx,cy+sgn*2.16,1.25,2.05,0.68,0.12); b.box("glass",vx,cy+sgn*2.20,1.32,1.98,0.56,0.12)
# north bank of seven tall windows; south blind; west flanking pair
for k in range(7):
    x=cx-3.9+k*1.3
    b.box("trim",x,cy+3.68,1.0,3.15,1.02,0.14); b.box("glass",x,cy+3.73,1.08,3.07,0.86,0.14)
for dy in (-3.05,3.05):  # west tall windows clear of widened ante room
    b.box("trim",cx-4.93,cy+dy,1.05,2.95,0.14,1.02); b.box("glass",cx-4.98,cy+dy,1.13,2.87,0.14,0.86)
# shingle-covered south wall tint panel (text), corner boards
b.colors["accent"]=(0.72,0.66,0.58)
b.box("accent",cx,cy-3.67,0.45,3.55,9.7,0.08)
for dx in (-4.9,4.9):
    for dy in (-3.65,3.65): b.box("trim",cx+dx,cy+dy,0.4,3.6,0.22,0.22)
finish(b,3.6,6.1,
 ["Text S.5: 1889 single-story one-room balloon-frame school, front-gabled 24x32ft main volume facing west, centred gabled vestibule, rock-pier foundation/waterskirt, shiplap siding, boxed eaves, pent hood, tall 4/4 sash, north bank of 7 (c.1930), south/rear blind, belfry removed after 1943 and bell cote missing",
  "Photos 1-4 viewed: white shiplap, steep dark gable, lower vestibule gable, blind shingled south elevation, tall side windows",
  "FOOTPRINT WRONG: queue footprint 2179m2/55x64m is the modern school across the road (opened 1947, text), ~30x the 71m2 schoolhouse; true form sculpted at centroid only"],
 ["Held for rematch to the small schoolhouse footprint NE of Doerfler/Victor Point Rd intersection; not publishable as sited",
  "Belfry/bell cote modelled absent as at nomination; chimney removed in 1980s, absent"],
 held=True, held_reason="Footprint mismatch: Overture footprint is the modern 1947 Victor Point School across the road (2179 m2), not the 1889 24x32 ft schoolhouse; model is true-form at centroid, held for rematch",
 mismatch={"footprintAreaM2":2179,"expectedAreaM2":71,"note":"modern school across road"},
 az=AZ, height_note="Eave/ridge from text storey + photo pitch; Overture heightM 4.54 belongs to wrong (modern) footprint")
