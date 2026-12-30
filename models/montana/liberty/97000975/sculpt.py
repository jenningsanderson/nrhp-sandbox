#!/usr/bin/env python3
"""MANUAL bespoke model: First State Bank of Chester (97000975).

Read nomination Section 7 (.cache-nrhp-text/97000975.txt) + viewed Photos
PDF pp.1,3,5,7,9 and captions pp.2,4,6,8. NOT generic; no photo textures.
Evidence: 1910 two-story rectangular brick, 30 x 60 ft (9.1 x 18.3 m),
red brick, two sandstone belt courses (2nd floor level + 2nd floor ceiling),
dentiled concrete cornice topped by brick parapet, 2nd floor bays divided
by brick pilasters (sloped concrete bases, simple capitals), diagonal
corner entry with Ionic sandstone columns + swan's-neck brackets, paired
oak full-light doors + transom, 3 curved steps, turret removed 1950s
(absent in photos - NOT modeled). Captions fix orientation the text
mislabels: photo p.1 = NORTH side (long, 5 pilaster bays, awning windows),
p.3 = EAST elevation (short, 3 upper bays, centered tripartite window,
upper-floor door), p.5 = south side plain, p.7 = west side fire stair.
Entry is NE corner. Text 'north/west facades' = actual east/north.
Footprint conflict (labeled): Overture GERS 71094751... polygon is
28.4 x 6.9 m, contradicting NRHP 18.3 x 9.1 m and photos (5 bays).
Model massing uses NRHP dimensions, oriented along footprint long axis
and centered on footprint centroid; coordinator to review match.
Height: no Overture height (area-default 5.0 rejected); photo p.1
height/length ratio => parapet 7.7 m, cornice 7.15 m (estimate).
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_common import Builder, footprint, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'71094751-0a3b-471a-909a-260090936421','version':1,
  'outline':[[-110.9647049,48.5130839],[-110.9650892,48.5130644],[-110.965082,48.5130025],[-110.9646977,48.513022],[-110.9647049,48.5130839]]},
]
footprints.use(FOOTPRINTS)

REF = "97000975"
GERS = "71094751-0a3b-471a-909a-260090936421"
H, CORNICE = 7.7, 7.15
BELT1, BELT2 = 3.9, 6.85
L, W = 18.3, 9.1        # 60 x 30 ft (NRHP text)

def build():
    pts, _ = footprint(GERS)
    # long axis from footprint north edge pts[1]->pts[0] (west -> east)
    ax = [pts[0][0] - pts[1][0], pts[0][1] - pts[1][1]]
    al = math.hypot(*ax); U = [ax[0] / al, ax[1] / al]   # east
    V = [-U[1], U[0]]                                    # north
    def pt(u, v):
        return [u * U[0] + v * V[0], u * U[1] + v * V[1]]
    hl, hw, cut = L / 2, W / 2, 1.7     # NE corner chamfer leg
    # polygon CCW from NW: NW, NE-chamfer-north, NE-chamfer-east, SE, SW
    poly = [pt(-hl, hw), pt(hl - cut, hw), pt(hl, hw - cut),
            pt(hl, -hw), pt(-hl, -hw)]
    B = Builder(poly)
    for i in range(5):
        a, b = poly[i], poly[(i + 1) % 5]
        B.wall(a, b, 0.55, "roof", 0.0, 0.03)        # stone foundation
        B.wall(a, b, H, "wall", 0.55, 0.0)
        # sandstone belt courses + dentiled cornice + parapet coping
        B.strip(a, b, BELT1 - 0.11, BELT1 + 0.11, "trim", 0.10)
        B.strip(a, b, BELT2 - 0.11, BELT2 + 0.11, "trim", 0.10)
        B.strip(a, b, CORNICE - 0.04, CORNICE + 0.22, "trim", 0.24)
        B.dentils(a, b, CORNICE - 0.30)
        B.strip(a, b, H - 0.14, H, "trim", 0.12)
    B.roof_slab(poly, H - 0.3)

    north = (poly[0], poly[1])      # t 0 west -> 1 east (chamfer)
    diag = (poly[1], poly[2])       # NE diagonal entry face
    east = (poly[2], poly[3])       # t 0 north -> 1 south
    south = (poly[3], poly[4])
    west = (poly[4], poly[0])       # t 0 south -> 1 north
    # --- north long facade: 5 pilaster bays ---
    bay_ts = [0.11, 0.30, 0.50, 0.70, 0.89]
    for t in (0.015, 0.205, 0.40, 0.60, 0.795, 0.975):
        B.pilaster(*north, t, 0.55, BELT1 + 0.11, BELT2 - 0.11, off=0.15)
    for t in bay_ts:                # awning windows (photo p.1)
        B.window(*north, t, 1.05, 4.55, 6.35)
        B.rect(*north, t, 1.05, 5.85, 5.93, "trim", 0.09)  # awning sash bar
    # ground north, east->west per photo: 2 windows, door, window+door
    B.window(*north, 0.89, 1.15, 1.15, 3.15)
    B.window(*north, 0.70, 1.15, 1.15, 3.15)
    B.rect(*north, 0.50, 2.2, 3.05, 3.55, "trim", 0.10)    # sign panel
    B.door(*north, 0.50, w=0.95, h0=0.15, h1=2.45)
    B.window(*north, 0.30, 1.15, 1.15, 3.15)
    B.door(*north, 0.11, w=0.95, h0=0.15, h1=2.45, transom_h=0.4)
    # --- east short facade: 3 upper bays, tripartite, side door ---
    for t in (0.04, 0.36, 0.68, 0.97):
        B.pilaster(*east, t, 0.55, BELT1 + 0.11, BELT2 - 0.11, off=0.15)
    B.window(*east, 0.20, 1.15, 4.55, 6.35)     # north bay
    B.window(*east, 0.52, 1.15, 4.55, 6.35)     # center bay
    B.window(*east, 0.83, 0.70, 4.55, 6.35)     # narrow south bay
    B.window(*east, 0.42, 2.6, 1.05, 3.05, mullions=2)   # tripartite
    B.rect(*east, 0.42, 2.6, 3.12, 3.62, "wall", 0.06)   # boarded transom
    B.door(*east, 0.85, w=0.95, h0=0.15, h1=2.5)         # upper-floor door
    B.steps(*east, 0.85, w=1.3, top=0.3, nsteps=2)
    # --- diagonal NE entry: paired doors, Ionic columns, brackets ---
    B.door(*diag, 0.5, w=1.55, h0=0.42, h1=2.75, transom_h=0.45)
    n, dl = B.outward(*diag)
    mid = [(diag[0][0] + diag[1][0]) / 2, (diag[0][1] + diag[1][1]) / 2]
    d = [(diag[1][0] - diag[0][0]) / dl, (diag[1][1] - diag[0][1]) / dl]
    for s in (-1, 1):
        c = [mid[0] + d[0] * s * 1.05 + n[0] * 0.55,
             mid[1] + d[1] * s * 1.05 + n[1] * 0.55]
        B.box_at(c, [0.62, 0.42, 0.62], 0.21, mat="trim")       # pedestal
        B.column(c, 0.19, 0.42, 3.35)                            # Ionic shaft
        B.box_at(c, [0.55, 0.22, 0.55], 3.46, mat="trim")       # capital
    # swan's-neck entablature slab over entry (photo p.9)
    yaw = math.atan2(-d[1], d[0])
    B.box_at([mid[0] + n[0] * 0.45, mid[1] + n[1] * 0.45],
             [2.85, 0.58, 1.15], 3.78, mat="trim", yaw=yaw)
    B.steps(*diag, 0.5, w=2.6, top=0.42, nsteps=3)
    # --- west short facade: fire stair, upper door/window (photo p.7) ---
    B.door(*west, 0.62, w=0.9, h0=3.95, h1=6.15)
    B.window(*west, 0.28, 1.05, 4.55, 6.35)
    B.window(*west, 0.28, 0.95, 1.2, 2.9)        # boarded ground window
    B.rect(*west, 0.28, 0.95, 1.2, 2.9, "wall", 0.10)
    # landing + diagonal stair stringers (simplified, labeled)
    n, wl = B.outward(*west)
    base = [west[0][0] + (west[1][0] - west[0][0]) * 0.62,
            west[0][1] + (west[1][1] - west[0][1]) * 0.62]
    d = [(west[1][0] - west[0][0]) / wl, (west[1][1] - west[0][1]) / wl]
    land = [base[0] + n[0] * 0.75, base[1] + n[1] * 0.75]
    B.box_at(land, [1.5, 0.12, 1.5], 3.9, mat="accent",
             yaw=math.atan2(-d[1], d[0]))
    for i in range(11):
        f = i / 10
        c = [land[0] - d[0] * f * 4.6, land[1] - d[1] * f * 4.6]
        B.box_at(c, [0.42, 0.09, 1.15], 3.75 - f * 3.55, mat="accent",
                 yaw=math.atan2(-d[1], d[0]))
    # south facade plain (photo p.5): two small upper windows inferred
    for t in (0.35, 0.65):
        B.window(*south, t, 0.95, 4.55, 6.2)
    return B

def main():
    model = {"slug": REF, "name": "First State Bank of Chester",
             "nrhpRef": REF, "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.48, 0.22, 0.16, 1],    # red brick (text)
             "roofColor": [0.50, 0.47, 0.42, 1],    # stone foundation/asphalt
             "accentColor": [0.17, 0.20, 0.24, 1],
             "eaveHeightM": CORNICE, "totalHeightM": H,
             "heightNote": "Manual model from nomination text+photos; massing 18.3x9.1m from NRHP 60x30ft (Overture footprint 28.4x6.9m conflicts, oriented/centered on it), parapet 7.7m photo-ratio estimate, turret removed not modeled."}
    return write_model(model, build())

if __name__ == "__main__":
    main()
