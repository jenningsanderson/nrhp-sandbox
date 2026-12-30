#!/usr/bin/env python3
"""MANUAL bespoke: Gallatin Gateway Inn (80002417), 1927, Spanish Colonial
Revival, Schack Young & Myers. Read nomination Description + Photos
pp.1,3,5 viewed (captions pp.2,4,6: east elevation looking west; south
elevation looking north; end of kitchen wing looking NE, Sept 1978).
Evidence: linear north/south structure approx 250x40 ft (76x12.2m),
kitchen/residential wing angling off to southwest, moderately textured
buff stucco, red clay tile roof, east entrance elevation with raised
terrace almost full length, main entrance large canopy patterned copper
+ decorative glass, copper gutters, entrance hall 60x40ft ~35ft high
vaulted, arched windows Beaux Arts, ballroom east wall arched French
doors opening to exterior Doric colonnade, dining/ballroom ~30-35ft
ceilings south, 32 bedrooms originally, main entrances 13ft wide ~25ft
high four doors + glazed panel + small-paned band.
Photos: long 2-story buff wings, central projecting gabled entrance bay
with large semicircular fan window + sign band (modeled blank, no
lettering), south gable end + colonnade, arched ground windows, small
paired upper windows, tall stucco chimneys with tile caps (kitchen wing
three), small tile dormers, low-pitched tile roofs.
FOOTPRINT FLAG (MAJOR): Overture polygon 47x84m, width 30-40m vs text
12.2m main bar - terrace/west areas merged into polygon. Model is
evidence form: 12.5m main bar along east edge + terrace/colonnade east,
west wings at footprint north/middle notches, diagonal SW kitchen wing;
much of polygon west side left empty. Heights: Overture 8.0m ~ eave;
eave 7.8, ridge 10.6, central bay 11.4 (entrance hall 35ft=10.7m text).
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
 {'gersId':'a8d9f5b5-51c3-4c00-b6a9-b09748cfbfcb','version':2,
  'outline':[[-111.1985619,45.5936377],[-111.198556,45.5939195],[-111.1990215,45.5939244],[-111.1990217,45.5939149],[-111.1990461,45.5939092],[-111.1990593,45.5939024],[-111.1990684,45.5938917],[-111.199071,45.5938821],[-111.1990689,45.5938708],[-111.1990476,45.5938523],[-111.1990257,45.5938477],[-111.1990267,45.5938083],[-111.1987386,45.593805],[-111.1987403,45.5937324],[-111.1988936,45.5937341],[-111.1988958,45.5936401],[-111.1987618,45.5936386],[-111.1987685,45.5933497],[-111.1989373,45.5933516],[-111.19911,45.5932469],[-111.1990078,45.5931644],[-111.1988778,45.5932431],[-111.1985132,45.5932394],[-111.1985048,45.5936371],[-111.1985619,45.5936377]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "80002417", "a8d9f5b5-51c3-4c00-b6a9-b09748cfbfcb"
EAVE, RIDGE = 7.8, 10.6

def block(B, x0, x1, y0, y1, h, mat="wall", base=0.5):
    B.c = ((x0+x1)/2, (y0+y1)/2)
    f = {"S": ([x0,y0],[x1,y0]), "E": ([x1,y0],[x1,y1]),
         "N": ([x1,y1],[x0,y1]), "W": ([x0,y1],[x0,y0])}
    for a, b in f.values():
        B.wall(a, b, h, mat)
        if base: B.strip(a, b, 0, base, "trim", 0.06)
    return f

def chimney_cap(B, x, y, h1, w=1.1):
    B.box("wall", x-w/2, x+w/2, y-w/2, y+w/2, h1-4.5, h1-0.55)
    B.box("accent", x-w/2+0.18, x+w/2-0.18, y-w/2+0.18, y+w/2-0.18, h1-0.55, h1-0.28)
    B.box("roof", x-w/2-0.22, x+w/2+0.22, y-w/2-0.22, y+w/2+0.22, h1-0.28, h1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # ---------- west wings (footprint north/middle notches) ----------
    f = block(B, -20, 1.5, 27, 39.5, 7.2)
    B.gable(-20, 1.5, 27, 39.5, 7.2, 9.7, axis="x", mat="roof", over=0.45)
    B.c = (-9, 33)
    for t in (0.2,0.4,0.6,0.8):
        B.arch(f["N"][0], f["N"][1], t, 1.5, 1.4, 4.2)
        B.rect(f["N"][0], f["N"][1], t, 1.1, 5.2, 6.7, mullions=1)
    for t in (0.3, 0.7):
        B.arch(f["W"][0], f["W"][1], t, 1.5, 1.4, 4.2)
    f = block(B, -12, 1.5, 8, 19, 7.0)
    B.gable(-12, 1.5, 8, 19, 7.0, 9.3, axis="x", mat="roof", over=0.45)
    B.c = (-5, 13.5)
    for t in (0.25, 0.5, 0.75):
        B.arch(f["W"][0], f["W"][1], t, 1.5, 1.4, 4.2)
        B.rect(f["W"][0], f["W"][1], t, 1.1, 5.0, 6.5, mullions=1)
    # ---------- main linear bar, east facade ----------
    f = block(B, 1, 13.5, -36, 39, EAVE)
    B.gable(1, 13.5, -36, 39, EAVE, RIDGE, axis="y", mat="roof", over=0.55)
    B.c = (7.25, 1.5)
    seg = f["E"]  # east face y-36 -> 39
    # ground arched French doors/windows, upper small paired windows
    for y in range(-33, 37, 6):
        if -6 <= y <= 8: continue          # central bay zone
        t = (y + 36) / 75
        B.arch(seg[0], seg[1], t, 1.9, 0.8, 4.3)
        B.rect(seg[0], seg[1], t, 1.35, 5.5, 7.1, mullions=1)
    segw = f["W"]
    for y in range(-30, 37, 7):
        t = (39 - y) / 75
        B.arch(segw[0], segw[1], t, 1.7, 1.0, 4.2)
        B.rect(segw[0], segw[1], t, 1.25, 5.5, 7.1, mullions=1)
    for name, sgn in [("S",-1),("N",1)]:   # gable ends
        seg = f[name]; B.c = (7.25, sgn*20)
        for t in (0.28, 0.5, 0.72):
            B.arch(seg[0], seg[1], t, 1.5, 1.2, 4.2)
            B.rect(seg[0], seg[1], t, 1.1, 5.4, 7.0, mullions=1)
        B.disc(seg[0], seg[1], 0.5, 1.0, 9.0, mat="accent", ring=True)
    # raised terrace east, almost full length + low balustrade
    B.box("trim", 13.5, 17.2, -33, 35, 0, 0.75)
    B.box("trim", 16.9, 17.2, -33, 35, 0.75, 1.35)
    # Doric colonnade, ballroom (south) east side
    B.c = (15, -19)
    for y in range(-31, -7, 4):
        B.column(16.3, y, 0.75, 4.7, r=0.21, mat="trim")
    B.box("trim", 13.4, 17.1, -32.5, -7.5, 4.7, 4.95)
    # ---------- central projecting entrance bay ----------
    fc = block(B, 9.5, 16.8, -4.5, 6.5, 8.6)
    B.gable(9.5, 16.8, -4.5, 6.5, 8.6, 11.4, axis="x", mat="roof", over=0.5)
    B.c = (13, 1); seg = fc["E"]
    B.arch(seg[0], seg[1], 0.5, 4.4, 4.9, 9.3)                 # semicircular fan window
    B.poly(seg[0], seg[1], 0.5, 4.6, [(-.5,9.55),(.5,9.55),(.5,10.2),(-.5,10.2)], "trim", off=0.42)  # blank sign band
    B.door(seg[0], seg[1], 0.5, w=3.4, h0=0.75, h1=4.1, double=True, transom=True)
    B.steps(seg[0], seg[1], 0.5, w=5.0, top=0.75, n=4)
    # entrance canopy, patterned copper/glass (accent slab on posts)
    B.box("accent", 16.8, 19.3, -2.6, 4.6, 4.55, 4.85)
    for y in (-2.2, 4.2):
        B.column(19.0, y, 0.75, 4.55, r=0.13, mat="accent")
    for name in ("S","N"):
        seg = fc[name]
        B.arch(seg[0], seg[1], 0.55, 1.8, 1.2, 5.2)
        B.rect(seg[0], seg[1], 0.55, 1.2, 6.2, 7.8, mullions=1)
    # small tile dormers east roof slope
    for y in (-22, 18, 30):
        B.box("wall", 10.6, 12.6, y-0.85, y+0.85, 8.3, 9.5)
        B.box("roof", 10.4, 12.8, y-1.05, y+1.05, 9.5, 9.85)
        B.c = (14, y)
        B.rect([12.6,y-0.85],[12.6,y+0.85], 0.5, 0.95, 8.55, 9.35, mullions=1)
    # tall stucco chimneys, tile caps
    for x, y, h in [(4,21,12.3),(4,-17,12.3),(8,33,11.9),(5,-30,11.9)]:
        chimney_cap(B, x, y, h, w=1.25)
    # ---------- SW kitchen/residential wing, angled ----------
    ang = math.radians(-158)  # axis pointing SW from south end
    EU = (math.cos(ang), math.sin(ang)); EV = (-math.sin(ang), math.cos(ang))
    O = (0.5, -31.5)
    def T(u, v): return [O[0]+u*EU[0]+v*EV[0], O[1]+u*EU[1]+v*EV[1]]
    B.c = T(11, 0)
    fw = {"S": (T(0,-5.5),T(23,-5.5)), "E": (T(23,-5.5),T(23,5.5)),
          "N": (T(23,5.5),T(0,5.5)), "W": (T(0,5.5),T(0,-5.5))}
    for a, bb in fw.values():
        B.wall(a, bb, 7.0, "wall"); B.strip(a, bb, 0, 0.5, "trim", 0.06)
    # gable roof ridge along wing axis
    B.roof_quad("roof", (T(-0.5,-6.1),7.0),(T(23.5,-6.1),7.0),(T(23.5,0),9.5),(T(-0.5,0),9.5))
    B.roof_quad("roof", (T(23.5,6.1),7.0),(T(-0.5,6.1),7.0),(T(-0.5,0),9.5),(T(23.5,0),9.5))
    g.triangle("wall", P(T(23,-5.5),7.0), P(T(23,5.5),7.0), P(T(23,0),9.5))
    for name in ("S","N"):
        seg = fw[name]
        for t in (0.2,0.42,0.64,0.86):
            B.arch(seg[0], seg[1], t, 1.6, 1.1, 4.1)
            B.rect(seg[0], seg[1], t, 1.15, 5.1, 6.6, mullions=1)
    seg = fw["E"]  # far SW gable end, large arch (photo p.5)
    B.arch(seg[0], seg[1], 0.5, 2.6, 0.4, 5.4)
    B.disc(seg[0], seg[1], 0.5, 0.95, 7.9, mat="accent", ring=True)
    for u in (6, 12, 18):  # three tall chimneys, tile caps
        p = T(u, 0); chimney_cap(B, p[0], p[1], 11.6, w=1.35)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Gallatin Gateway Inn", GERS, B,
        [0.87,0.80,0.67,1], [0.60,0.29,0.19,1], [0.24,0.32,0.38,1],
        EAVE, 11.4,
        "Manual bespoke from nomination Description + Photos pp.1,3,5 viewed. Buff stucco Spanish Colonial Revival linear bar 75x12.5m (text 250x40ft) red clay tile gable eave 7.8m ridge 10.6m, central gabled entrance bay 11.4m with semicircular fan window + blank sign band + copper canopy, raised east terrace, Doric colonnade ballroom, arched French doors, west wings, diagonal SW kitchen wing, tall tile-capped chimneys. Footprint polygon far wider than text bar - major mismatch flagged. No generator, no photo textures.",
        texture="ashlar")
