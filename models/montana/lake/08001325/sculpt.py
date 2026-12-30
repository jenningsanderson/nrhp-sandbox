#!/usr/bin/env python3
"""MANUAL bespoke: Olsson, Don E., House and Garage (08001325), 1950-51 +
1954 wing, Ronan, architect Thomas Balzhiser. TEXT-ONLY: Photos PDF is NPS
not-digitized placeholder (p.1 viewed); S7 read in full incl. per-elevation
fenestration. No building photo seen. Garage = separate contributing
building ~12ft north, NOT modeled (matched building = house), flagged.
Evidence: one-story rectangular-plan gabled frame house facing EAST onto
4th Ave SW; main ridge parallels 4th Ave (N-S), 1954 NW wing perpendicular
ridge at SAME height, L-plan; reddish concrete tile roofs (ex red shingles);
ledge-stone chimney piercing main ridge near north end; deep canted fascia
eaves extending up verges, plywood soffits; wide-exposure cedar siding
mitered corners, barn-red siding, chartreuse trim/fascia/soffits; east
facade inset entrance stoop (diagonal north wall), 5 large vertical
thermopane windows floor-to-soffit north of entry (living room), ribbon
band (2 fixed + 1 slider) south of entry; south gable: 2 ribbon openings
(2-light east, 3-light west), siding into gable to metal louver at apex;
west: 2 ribbon sets; wing south: 1 large dining window near west wall;
wing west gable: 1 bath window near south corner + louver; wing north:
3 large vertical thermopane (master bedroom), dining doorway in reveal,
kitchen window in reveal west wall; north gable: doorway near west corner
+ sliding basement-stair window + louver.
FOOTPRINT FLAG (MAJOR): Overture polygon (16.1x16.2m) is an L whose leg
extends SW with a NE notch - mirrored vs text L (NW wing, east front);
likely merged house/garage/terrace trace or mis-trace (confidence medium,
provisional). Sculpted evidence L inside footprint bbox: main block east
x[0.4,8.7] y[-7.6,5.4], wing west at north x[-7.0,0.4] y[0.6,5.4].
Heights: Overture ML 4.38 rejected as eave for 1-story ranch; eave 2.95,
ridge 5.35 (normal pitch over 8.3m main width; wing same ridge per text),
chimney 6.0. Estimated, flagged. Trim color: writer trim is cream, so
chartreuse approximated pale - flagged.
Coords: x east, y north (footprint centroid origin).
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'d8dca7f5-0c96-4d75-bab9-10cf433d4643','version':2,
  'outline':[[-114.1035928,47.526949],[-114.1035865,47.526806],[-114.1035275,47.5268072],[-114.1035289,47.526838],[-114.1033788,47.526841],[-114.1033816,47.5269043],[-114.1034164,47.5269036],[-114.1034186,47.5269525],[-114.1035928,47.526949]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "08001325", "d8dca7f5-0c96-4d75-bab9-10cf433d4643"
EAVE, RIDGE = 2.95, 5.35
MX0, MX1, MY0, MY1 = 0.4, 8.7, -7.6, 5.4     # main block
WX0, WY0, WY1 = -7.0, 0.6, 5.4               # NW wing (x to MX0+overlap)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # --- main block walls ---
    B.c = ((MX0+MX1)/2, (MY0+MY1)/2)
    east = ([MX1, MY0], [MX1, MY1]); south = ([MX1, MY0], [MX0, MY0])
    north = ([MX0, MY1], [MX1, MY1]); west = ([MX0, MY1], [MX0, MY0])
    for seg in (east, south, north, west):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.28, "trim", 0.05)       # concrete foundation
    # --- wing walls ---
    B.c = ((WX0+MX0)/2, (WY0+WY1)/2)
    w_north = ([WX0, WY1], [MX0+1.5, WY1]); w_west = ([WX0, WY1], [WX0, WY0])
    w_south = ([MX0+1.5, WY0], [WX0, WY0])
    for seg in (w_north, w_west, w_south):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.28, "trim", 0.05)
    B.c = ((MX0+MX1)/2, (MY0+MY1)/2)
    # --- roofs: main ridge N-S, wing ridge E-W same height, deep eaves ---
    over = 0.62
    mrx = (MX0+MX1)/2
    g.quad("roof", P([MX1+over, MY0-over], EAVE), P([MX1+over, MY1+over], EAVE),
           P([mrx, MY1+over], RIDGE), P([mrx, MY0-over], RIDGE), u=8, v=3)
    g.quad("roof", P([MX0-over, MY1+over], EAVE), P([MX0-over, MY0-over], EAVE),
           P([mrx, MY0-over], RIDGE), P([mrx, MY1+over], RIDGE), u=8, v=3)
    wry = (WY0+WY1)/2
    g.quad("roof", P([WX0-over, WY1+over], EAVE), P([mrx, WY1+over], EAVE),
           P([mrx, wry], RIDGE), P([WX0-over, wry], RIDGE), u=6, v=3)
    g.quad("roof", P([mrx, WY0-over], EAVE), P([WX0-over, WY0-over], EAVE),
           P([WX0-over, wry], RIDGE), P([mrx, wry], RIDGE), u=6, v=3)
    # deep canted fascia: trim strips at eaves + up verges (gable slopes)
    for seg in (east, west):
        B.strip(seg[0], seg[1], EAVE-0.34, EAVE+0.02, "trim", over-0.06)
    B.c = ((WX0+MX0)/2, (WY0+WY1)/2)
    for seg in (w_north, w_south):
        B.strip(seg[0], seg[1], EAVE-0.34, EAVE+0.02, "trim", over-0.06)
    B.c = ((MX0+MX1)/2, (MY0+MY1)/2)
    # gable triangles with siding + louver at apex (S, N main; W wing)
    for y in (MY0, MY1):
        g.triangle("wall", P([MX0, y], EAVE), P([MX1, y], EAVE), P([mrx, y], RIDGE-0.1))
    g.triangle("wall", P([WX0, WY0], EAVE), P([WX0, WY1], EAVE), P([WX0, wry], RIDGE-0.1))
    B.disc(south[0], south[1], 0.5, 0.42, RIDGE-0.55, mat="accent", off=0.06, seg=10)
    B.disc(north[0], north[1], 0.5, 0.42, RIDGE-0.55, mat="accent", off=0.06, seg=10)
    B.c = ((WX0+MX0)/2, (WY0+WY1)/2)
    B.disc(w_west[0], w_west[1], 0.5, 0.42, RIDGE-0.55, mat="accent", off=0.06, seg=10)
    B.c = ((MX0+MX1)/2, (MY0+MY1)/2)
    # ledge-stone chimney piercing ridge near north end
    B.box("trim", mrx-0.42, mrx+0.42, 3.9, 4.75, RIDGE-1.2, 6.0)
    for i in range(4):
        B.box("accent", mrx-0.44, mrx+0.44, 3.88, 4.77, 5.0+i*0.26, 5.04+i*0.26)
    B.box("trim", mrx-0.52, mrx+0.52, 3.8, 4.85, 5.92, 6.05)
    # --- east facade: inset entry, 5 tall windows north, ribbon south ---
    def et(y): return (y-MY0)/(MY1-MY0)
    # entry recess: dark inset panel + door + stoop step, diagonal cheek
    B.rect(east[0], east[1], et(-0.6), 1.7, 0.28, 2.62, mat="accent", trim=True, mullions=0)
    B.door(east[0], east[1], et(-0.6), w=1.0, h0=0.35, h1=2.45, transom=False)
    B.steps(east[0], east[1], et(-0.6), w=2.0, top=0.35, n=1)
    for i in range(5):   # five vertical thermopane, near floor to soffit
        y = 1.15 + i * 0.92
        B.rect(east[0], east[1], et(y), 0.78, 0.42, 2.78, mullions=0)
    # ribbon band south of entry: 3 openings
    for i, y in enumerate((-5.9, -4.75, -3.6)):
        B.rect(east[0], east[1], et(y), 1.0, 1.55, 2.55, mullions=0)
    B.rect(east[0], east[1], et(-4.75), 3.6, 2.58, 2.68, mat="trim", trim=False, mullions=0)
    # --- south gable elevation: ribbons 2-light (east) + 3-light (west) ---
    def st(x): return (MX1-x)/(MX1-MX0)
    for x in (6.9, 5.9):
        B.rect(south[0], south[1], st(x), 0.88, 1.55, 2.55, mullions=0)
    for x in (3.4, 2.45, 1.5):
        B.rect(south[0], south[1], st(x), 0.82, 1.55, 2.55, mullions=0)
    # --- west elevation of main (south of wing): two ribbon sets ---
    def wt(y): return (MY1-y)/(MY1-MY0)
    for y in (-6.3, -5.35):
        B.rect(west[0], west[1], wt(y), 0.82, 1.55, 2.55, mullions=0)
    B.rect(west[0], west[1], wt(-3.4), 0.9, 1.7, 2.55, mullions=0)  # bath slider
    # --- north gable: door near west corner + basement-stair slider ---
    def nt(x): return (x-MX0)/(MX1-MX0)
    B.door(north[0], north[1], nt(1.35), w=0.95, h0=0.28, h1=2.4, transom=False)
    B.rect(north[0], north[1], nt(2.7), 0.95, 1.5, 2.5, mullions=1)
    B.steps(north[0], north[1], nt(1.35), w=1.5, top=0.28, n=1)
    # --- wing elevations ---
    B.c = ((WX0+MX0)/2, (WY0+WY1)/2)
    def wnt(x): return (x-WX0)/((MX0+1.5)-WX0)
    for i in range(3):   # 3 large vertical thermopane, master bedroom
        x = -5.9 + i * 1.05
        B.rect(w_north[0], w_north[1], wnt(x), 0.9, 0.42, 2.78, mullions=0)
    # dining doorway in reveal + kitchen window east of it
    B.door(w_north[0], w_north[1], wnt(-1.7), w=0.95, h0=0.28, h1=2.4, transom=False)
    B.rect(w_north[0], w_north[1], wnt(-0.35), 1.15, 1.25, 2.6, mullions=1)
    # wing south: large dining window near west wall
    def wst(x): return ((MX0+1.5)-x)/((MX0+1.5)-WX0)
    B.rect(w_south[0], w_south[1], wst(-5.6), 1.5, 0.95, 2.6, mullions=1)
    # wing west gable: bath window near south corner
    B.rect(w_west[0], w_west[1], 0.78, 0.85, 1.35, 2.55, mullions=0)
    # flagstone terrace north of house (between house and garage, 1954)
    B.c = (0, 6.2)
    B.box("trim", -6.2, 5.2, 5.45, 6.75, 0, 0.20)
    B.box("trim", -6.2, 5.2, 6.65, 6.82, 0, 0.48)   # low retaining wall
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Olsson, Don E., House and Garage", GERS, B,
      [0.46, 0.20, 0.15, 1], [0.55, 0.26, 0.18, 1], [0.16, 0.20, 0.24, 1], EAVE, 6.05,
      "Manual bespoke TEXT-ONLY (Photos PDF NPS not-digitized placeholder). 1950-51 "
      "barn-red cedar ranch, east front with inset entry + 5 floor-to-soffit windows + "
      "ribbon band, 1954 NW wing L-plan same ridge height, reddish tile gable roofs, "
      "deep canted fascia, ledge-stone ridge chimney, gable louvers; fenestration per S7 "
      "each elevation. Eave 2.95/ridge 5.35/chimney 6.05 estimated. Footprint L mirrored "
      "vs text (likely merged garage/terrace) - evidence form sculpted, flagged; garage "
      "contributing building not modeled. No generator, no photo textures.",
      texture="clapboard")
