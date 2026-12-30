#!/usr/bin/env python3
"""MANUAL bespoke: Roberts Building / Elmore Hotel (85002165), Great Falls, 1917.
Read nomination text + Photos pp.1,3 viewed full (captions p.2,4 in contact).
Evidence: "four story Roberts Building"; "100 feet of frontage on Central
Avenue and 150 feet on Sixth Street" (= Overture footprint 31.2x45.8m, exact);
"strecher bond brick with cut stone detailing"; "brick battlemented parapet
with stone coping and recessed panels"; "projecting stone cornice wraps fully
along the east and north walls... paired, carved consoles"; raised sign
"19 ROBERTS 17" centered in north and east parapet; first floor six retail
stores (north), hotel entrance on Sixth St (east) with glass/metal marquee.
Photo p.1 (NE corner): north facade 8 upper bays alternating wide/narrow,
east facade ~13 bays, external fire escape near north end of east wall,
ground-floor storefronts + sign band north, mostly blank east ground floor.
Photo p.3 (SE): Elmore entrance + sign band on east wall south portion,
south end wall 2-3 bays, battlement blocks along parapet.
Heights: Overture area-default 6.5m rejected (4 stories); cornice 13.6m,
parapet 14.4m, battlements 15.1m by story count + photo proportion.
West wall unseen: regular bays inferred, labeled in REVIEW.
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
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'a9310083-b1dd-40ac-89ad-c0fd6cdfbf92','version':1,
  'outline':[[-111.2974943,47.5051496],[-111.2979052,47.5051515],[-111.2979094,47.5047395],[-111.2974985,47.5047375],[-111.2974943,47.5051496]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "85002165", "a9310083-b1dd-40ac-89ad-c0fd6cdfbf92"
CORNICE, PARAPET, TOP = 13.6, 14.4, 15.1
FLOORS = [(5.0, 7.3), (8.1, 10.4), (11.2, 13.3)]  # upper window bands

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g

    def qf(a, bb, t, w, h0, h1, mat, off=0.08):
        """Single quad on a face (2 tris) for repeated small geometry."""
        n, L = B.outward(a, bb); d = [(bb[0]-a[0])/L, (bb[1]-a[1])/L]
        cx = a[0]+(bb[0]-a[0])*t+n[0]*off; cy = a[1]+(bb[1]-a[1])*t+n[1]*off
        c1 = [cx-d[0]*w/2, cy-d[1]*w/2]; c2 = [cx+d[0]*w/2, cy+d[1]*w/2]
        g.quad(mat, P(c1,h0), P(c2,h0), P(c2,h1), P(c1,h1), normal=[n[0],0,-n[1]])
    NE, NW, SW, SE = [15.6, 22.7], [-15.3, 22.9], [-15.6, -22.7], [15.3, -22.9]
    faces = {"north": (NW, NE), "east": (NE, SE), "south": (SE, SW), "west": (SW, NW)}
    for name, (a, bb) in faces.items():
        B.wall(a, bb, PARAPET, "wall", 0, 0)
        B.strip(a, bb, 0, 0.5, "trim", 0.06)                 # stone base
        B.strip(a, bb, 4.35, 4.62, "trim", 0.10)             # belt above ground floor
        for h in (7.75, 10.85):
            B.strip(a, bb, h, h + 0.16, "wall", 0.05)        # floor bands
    # flat roof behind parapet
    g.quad("roof", P(NW, 14.05), P(NE, 14.05), P(SE, 14.05), P(SW, 14.05),
           u=8, v=12, normal=[0, 1, 0])
    # projecting stone cornice + consoles, north & east (text); plainer S/W
    for name in ("north", "east"):
        a, bb = faces[name]
        B.strip(a, bb, 13.35, 13.62, "trim", 0.34)
        B.strip(a, bb, 13.62, 13.85, "trim", 0.22)
        n = 16 if name == "north" else 24
        for i in range(n):                                   # paired consoles
            t = (i + 0.5) / n
            qf(a, bb, t, 0.34, 12.85, 13.38, "trim", 0.30)
    for name in ("south", "west"):
        a, bb = faces[name]
        B.strip(a, bb, 13.35, 13.7, "trim", 0.20)
    # battlemented parapet: stone-coped blocks + recessed panels, all sides
    for name, (a, bb) in faces.items():
        L = math.hypot(bb[0] - a[0], bb[1] - a[1]); n = max(3, round(L / 6.2))
        B.strip(a, bb, PARAPET - 0.12, PARAPET, "trim", 0.10)   # stone coping
        for i in range(n + 1):
            t = i / n
            cx, cy = a[0] + (bb[0] - a[0]) * t, a[1] + (bb[1] - a[1]) * t
            yaw = math.atan2(-(bb[1] - a[1]), bb[0] - a[0])
            g.box("wall", [cx, (PARAPET + TOP) / 2, -cy], [1.5, TOP - PARAPET, 0.55], yaw=yaw)
            g.box("trim", [cx, TOP - 0.06, -cy], [1.66, 0.14, 0.68], yaw=yaw)
        for i in range(n):                                   # recessed panel
            qf(a, bb, (i + 0.5) / n, 2.6, 13.95, 14.28, "accent", 0.06)
    # raised ROBERTS sign panels centered north + east parapet (no lettering geom)
    for name in ("north", "east"):
        a, bb = faces[name]
        qf(a, bb, 0.5, 5.2, 14.42, 15.02, "trim", 0.30)
        for k in range(7):
            qf(a, bb, 0.5 + (k - 3) * 0.022, 0.34, 14.56, 14.88, "accent", 0.34)
    def bays(name, count, wide_first=True):
        """Alternating wide/narrow upper windows (photo p.1)."""
        a, bb = faces[name]
        for i in range(count):
            t = (i + 0.5) / count
            w = 1.25 if (i % 2 == 0) == wide_first else 0.78
            for h0, h1 in FLOORS:
                qf(a, bb, t, w + 0.18, h0 - 0.06, h1 + 0.06, "trim", 0.055)
                qf(a, bb, t, w, h0, h1, "accent", 0.08)
                qf(a, bb, t, w, (h0+h1)/2 - 0.04, (h0+h1)/2 + 0.04, "trim", 0.095)
    bays("north", 8); bays("east", 13); bays("south", 5); bays("west", 11)
    # north ground floor: four storefronts, display glass, sign band (photo p.1)
    a, bb = faces["north"]
    B.strip(a, bb, 3.55, 4.35, "accent", 0.16)               # sign band
    for i in range(4):
        t = (i + 0.5) / 4
        B.rect(a, bb, t, 5.6, 0.55, 3.45, mullions=3)
        B.door(a, bb, t + 0.055, w=1.3, h0=0.1, h1=2.9, double=True, transom=False)
    for i in range(5):                                       # piers between shops
        qf(a, bb, i / 4, 0.8, 0.5, 3.55, "wall", 0.14)
    # east ground floor: mostly blank, small windows, Elmore entrance S portion
    a, bb = faces["east"]
    for t in (0.10, 0.22, 0.34, 0.46):
        B.rect(a, bb, t, 0.95, 2.2, 3.6, mullions=0)
    B.strip(a, bb, 3.55, 4.35, "trim", 0.14)                 # ELMORE sign band (S half)
    B.door(a, bb, 0.68, w=2.2, h0=0.1, h1=3.1, double=True, transom=True)
    # marquee slab over hotel entrance (text: glass and metal marquee)
    cx, cy = a[0] + (bb[0] - a[0]) * 0.68, a[1] + (bb[1] - a[1]) * 0.68
    g.box("accent", [cx + 0.85, 3.45, -cy], [1.7, 0.16, 4.6])
    for t in (0.82, 0.92):
        B.rect(a, bb, t, 2.4, 0.6, 3.3, mullions=2)          # infilled former stores
    # south/west ground: plain doors + windows (inferred)
    a, bb = faces["south"]
    B.door(a, bb, 0.5, w=1.4, h0=0.1, h1=2.9, double=True, transom=False)
    for t in (0.2, 0.8):
        B.rect(a, bb, t, 1.2, 1.2, 3.2, mullions=1)
    a, bb = faces["west"]
    for i in range(6):
        B.rect(a, bb, (i + 0.5) / 6, 1.1, 1.4, 3.3, mullions=0)
    # external fire escape, east wall near north end (photo p.1)
    a, bb = faces["east"]; t0 = 0.16
    fx, fy = a[0] + (bb[0] - a[0]) * t0, a[1] + (bb[1] - a[1]) * t0
    for lvl, h in enumerate((4.7, 7.8, 10.9)):
        g.box("accent", [fx + 0.62, h, -fy], [1.15, 0.09, 3.4])          # landing
        g.box("accent", [fx + 1.16, h + 0.95, -fy], [0.07, 0.07, 3.4])   # rail
        for s in range(7):                                               # stair flight
            g.box("accent", [fx + 0.62, h + 0.25 + s * 0.42, -(fy - 1.45 + s * 0.42)],
                  [0.95, 0.07, 0.42])
    g.box("accent", [fx + 0.62, 2.2, -fy], [0.12, 4.6, 0.12])            # drop ladder
    # roof bulkheads / chimneys behind parapet
    for x, y in ((-9, 14), (8, -6), (-6, -16)):
        g.box("wall", [x, 14.55, -y], [2.6, 1.5, 2.2])
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Roberts Building", GERS, B,
        [0.58, 0.36, 0.28, 1], [0.34, 0.32, 0.30, 1], [0.16, 0.20, 0.24, 1],
        PARAPET, TOP,
        "Manual bespoke from nomination text + Photos pp.1,3. Four-story brick "
        "block on Overture footprint 31.2x45.8m (=100x150ft text frontages); "
        "battlemented parapet, stone cornice+consoles N/E, ROBERTS sign panels, "
        "8-bay north / 13-bay east alternating wide-narrow windows, north "
        "storefronts, east Elmore entrance+marquee+fire escape. Parapet 14.4m / "
        "battlements 15.1m by 4 stories+photo (Overture 6.5m area-default "
        "rejected). West elevation inferred. No generator, no photo textures.",
        texture="brick")
