#!/usr/bin/env python3
"""MANUAL bespoke: Gamble-Robinson Co. Warehouse (100000888), Lewistown, 1922.
TEXT-ONLY: Photos PDF fetch returned the NPS not-digitized placeholder
(1965-byte PNG); sculpted from Section 7 text + photo-log captions only.
Nomination directions are rotated: 'south'=SE Main St facade, 'west'=SW
rail side, 'east'=NE creek side, 'north'=NW rear (Main St runs SW-NE).
Evidence: 40'x90' brick warehouse, full basement, poured concrete
foundation built into mill-ditch bank, flat synthetic-membrane roof hidden
behind brick parapet, 12'x20' corrugated-metal elevator penthouse atop
roof just NE of centre, flat overhanging roof exposed rafter tails, small
windows all but west; south facade dark decorative brick running bond,
stepped parapet (taller central section, corbelled coping all sections),
corbelled stringcourse (stretcher flanked by rowlocks) at roofline, two
rowlock courses (bottom of central parapet; just above first-story
windows), 3 main windows (W+centre large paired 1/1 wood sash, E smaller
boarded), 3 basement windows above sidewalk (E+centre boarded, W tempered
glass), rowlock sills; west rail facade 90', loading docks ~10' deep shed
awnings exposed rafter tails: south dock 36' from SW corner, plank deck/
front, steps at south end to elevated main entrance (double white panel
doors), 4 awning posts, north end enclosed brown metal; north dock ~14'
~20' gap, enclosed metal siding, openings, ladder, concrete dock at north
end; 3 square boarded windows evenly spaced centre wall with grates,
rowlock sill/lintel courses; second elevated double door above north dock;
east creek elevation variegated common-bond brick, 3 main + 3 basement
square windows grates/tempered glass (top-centre paneled), 2 small square
feed-mill openings near north, painted sign upper south corner (lettering
omitted, blank panel); north rear solid variegated brick, elevated double
door near west end, 45'x15' corrugated metal feed-mill addition on
concrete foundation, roof sloping S-to-N, open west end.
FOOTPRINT FLAG (MAJOR): ML polygon 13.5x9.1m vs text 12.2x27.4m - width
roughly matches facade, depth is one-third of nominated building (south
portion only / truncated). Model is evidence form 12.2x27.4m anchored on
footprint facade edge centre (4.88,-4.64), extending NW; most of model
lies outside footprint polygon. Heights: no text height; parapet 6.2m /
stepped centre 6.9m by basement+main-story proportion, penthouse roof
8.45m total (manifest area-default 5.0/6.99 rejected as main-block-only
guess, flagged). Local u=NE along facade, v=NW into building.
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
 {'gersId':'e02f7ce3-c9cd-4476-8b64-fb3fec970b1e','version':1,
  'outline':[[-109.4217951,47.0686082],[-109.421924,47.0686921],[-109.422007,47.068633],[-109.4218782,47.068549],[-109.4217951,47.0686082]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100000888", "e02f7ce3-c9cd-4476-8b64-fb3fec970b1e"
A = math.radians(46.0); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
ORG = (4.88, -4.64)  # centre of footprint SE (facade) edge
def T(u, v): return [ORG[0]+u*EU[0]+v*EV[0], ORG[1]+u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U, D, PAR = 6.1, 27.4, 6.2

def build():
    pts, b = footprint(GERS)
    # Builder centroid = model centre so outward normals are correct far NW of footprint
    B = Builder([T(-U, 0), T(U, 0), T(U, D), T(-U, D)]); g = B.g
    def box(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [abs(u1-u0), h1-h0, abs(v1-v0)], yaw=-A)
    def at(a0, a1, a): return (a-a0)/(a1-a0)
    faces = {"south": S(-U, 0, U, 0), "east": S(U, 0, U, D),
             "north": S(U, D, -U, D), "west": S(-U, D, -U, 0)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], PAR, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.06)          # concrete foundation
        B.strip(seg[0], seg[1], PAR-0.08, PAR+0.08, "wall", 0.16)  # parapet coping
    # flat membrane roof below parapet + scupper east
    g.quad("roof", P(T(-U, 0), 5.9), P(T(U, 0), 5.9), P(T(U, D), 5.9), P(T(-U, D), 5.9),
           u=4, v=8, normal=[0, 1, 0])
    box("accent", U, U+0.35, 13.4, 13.9, 5.55, 5.85)
    # corbelled stringcourse + rowlock courses, primary (S+W) elevations
    for name in ("south", "west"):
        seg = faces[name]
        B.strip(seg[0], seg[1], 5.5, 5.68, "wall", 0.18)
        B.strip(seg[0], seg[1], 5.68, 5.84, "wall", 0.26)
        B.strip(seg[0], seg[1], 5.84, 6.0, "wall", 0.18)
    # --- south Main St facade ---
    seg = faces["south"]
    box("wall", -2.3, 2.3, -0.28, 0.25, PAR, 6.9)              # stepped central parapet
    box("wall", -2.45, 2.45, -0.36, 0.25, 6.82, 6.98)          # its corbelled coping
    B.strip(seg[0], seg[1], 6.18, 6.34, "wall", 0.2)           # rowlock at central parapet base line
    B.strip(seg[0], seg[1], 4.62, 4.8, "wall", 0.13)           # rowlock above 1st-story windows
    for u, w, mat in [(-3.8, 1.85, "accent"), (0.0, 1.85, "accent"), (3.9, 1.1, "trim")]:
        B.rect(seg[0], seg[1], at(-U, U, u), w, 2.55, 4.45, mat=mat, trim=True, mullions=1)
        B.rect(seg[0], seg[1], at(-U, U, u), w+0.3, 2.38, 2.52, mat="wall", trim=False, mullions=0)
    for u, mat in [(-3.8, "accent"), (0.0, "trim"), (3.9, "trim")]:  # basement, boarded E+centre
        B.rect(seg[0], seg[1], at(-U, U, u), 1.25, 0.55, 1.45, mat=mat, trim=True, mullions=1)
    # --- west rail side: windows, rowlock courses, entrances, docks ---
    seg = faces["west"]  # v from D (north) to 0 (south) along segment
    B.strip(seg[0], seg[1], 4.28, 4.46, "wall", 0.13)          # lintel rowlock course
    B.strip(seg[0], seg[1], 2.72, 2.9, "wall", 0.13)           # sill rowlock course
    for v in (8.5, 13.7, 15.9):  # centre+north between dock segments per text (conflicts even spacing, flagged)
        B.rect(seg[0], seg[1], at(D, 0, v), 1.25, 2.95, 4.2, mat="trim", trim=True, mullions=2)
    B.door(seg[0], seg[1], at(D, 0, 3.4), w=1.7, h0=1.62, h1=3.95, double=True, transom=False)
    B.rect(seg[0], seg[1], at(D, 0, 3.4), 1.62, 1.66, 3.9, mat="trim", trim=False, mullions=1)  # white panel doors
    B.door(seg[0], seg[1], at(D, 0, 19.2), w=1.7, h0=1.62, h1=3.95, double=True, transom=False)
    def dock(v0, v1, enclosed=False):
        box("trim", -U-3.05, -U, v0, v1, 0, 1.55)              # plank deck/front block
        box("wall", -U-3.2, -U+0.1, v0-0.1, v1+0.1, 1.55, 1.72)  # deck surface
        # shed awning sloping down away from wall + rafter tails
        B.roof_quad("roof", (T(-U-3.45, v0-0.25), 3.95), (T(-U-3.45, v1+0.25), 3.95),
                    (T(-U+0.1, v1+0.25), 4.75), (T(-U+0.1, v0-0.25), 4.75))
        for i in range(int((v1-v0)/1.1)+1):
            v = v0 + 0.4 + i*1.1
            box("trim", -U-3.5, -U-3.05, v-0.06, v+0.06, 3.78, 3.95)
        for v in (v0+0.5, (v0+v1)/2, v1-0.5):
            c = T(-U-2.85, v); B.column(c[0], c[1], 1.55, 3.95, r=0.11, mat="trim", square=True)
        if enclosed:
            box("roof", -U-3.05, -U-2.85, v0, v1, 1.72, 3.95)  # metal siding front
            box("roof", -U-3.05, -U, v0, v0+0.2, 1.72, 3.95)
            box("roof", -U-3.05, -U, v1-0.2, v1, 1.72, 3.95)
    dock(0.2, 11.0)                                            # south dock 36ft
    box("roof", -U-3.05, -U, 10.55, 11.0, 1.72, 3.95)         # its enclosed north end, brown metal
    for i in range(5):                                         # steps at south end
        box("trim", -U-2.6, -U-0.4, 0.2-i*0.34, 0.55-i*0.34, 0, 1.55-i*0.31)
    dock(17.1, 21.4, enclosed=True)                            # north dock 14ft, enclosed
    box("trim", -U-3.05, -U, 21.4, 23.2, 0, 1.5)               # concrete dock north of it
    for i in range(6):                                         # ladder on north dock front
        box("accent", -U-3.3, -U-3.12, 18.2, 18.75, 0.35+i*0.42, 0.45+i*0.42)
    box("accent", -U-3.3, -U-3.14, 18.14, 18.26, 0.2, 2.9)
    box("accent", -U-3.3, -U-3.14, 18.69, 18.81, 0.2, 2.9)
    # --- east creek side ---
    seg = faces["east"]
    for v in (6.8, 13.7, 20.6):
        mat = "trim" if v == 13.7 else "accent"                # top-centre paneled
        B.rect(seg[0], seg[1], at(0, D, v), 1.25, 2.95, 4.2, mat=mat, trim=True, mullions=1)
        B.rect(seg[0], seg[1], at(0, D, v), 1.25, 0.75, 1.95, mat="accent", trim=True, mullions=1)
    for h0 in (1.2, 3.3):                                      # small feed-mill openings near north
        B.rect(seg[0], seg[1], at(0, D, 24.8), 0.7, h0, h0+0.7, mat="accent", trim=True, mullions=0)
    box("trim", U+0.02, U+0.14, 1.2, 5.4, 4.55, 5.85)          # painted sign panel, lettering omitted
    box("accent", U+0.1, U+0.18, 1.2, 5.4, 5.68, 5.85)
    box("accent", U+0.1, U+0.18, 1.2, 5.4, 4.55, 4.72)
    # --- north rear + metal addition ---
    seg = faces["north"]
    B.door(seg[0], seg[1], at(U, -U, -4.3), w=1.7, h0=1.62, h1=3.95, double=True, transom=False)
    box("trim", -6.85, 6.85, D, D+4.57, 0, 0.55)               # concrete foundation
    box("roof", -6.85, 6.85, D+4.37, D+4.57, 0.55, 3.55)       # north metal wall
    box("roof", 6.65, 6.85, D, D+4.57, 0.55, 3.9)              # east metal wall
    # west end open: dark opening panel + posts (no wall)
    box("accent", -6.95, -6.8, D+0.3, D+4.3, 0.55, 3.5)
    B.roof_quad("roof", (T(-7.05, D+4.75), 3.55), (T(7.05, D+4.75), 3.55),
                (T(7.05, D-0.15), 4.05), (T(-7.05, D-0.15), 4.05))  # roof slopes S->N down
    # --- elevator penthouse 12x20ft, NE of centre ---
    pu0, pu1, pv0, pv1 = 0.4, 4.06, 12.6, 18.7
    for segp in [S(pu0, pv0, pu1, pv0), S(pu1, pv0, pu1, pv1),
                 S(pu1, pv1, pu0, pv1), S(pu0, pv1, pu0, pv0)]:
        B.wall(segp[0], segp[1], 8.28, "roof", 5.9, 0)         # corrugated metal siding
    box("roof", pu0-0.45, pu1+0.45, pv0-0.45, pv1+0.45, 8.28, 8.45)  # flat overhanging roof
    for i in range(7):                                         # exposed rafter tails
        v = pv0 + i*(pv1-pv0)/6
        box("trim", pu1, pu1+0.5, v-0.06, v+0.06, 8.08, 8.28)
        box("trim", pu0-0.5, pu0, v-0.06, v+0.06, 8.08, 8.28)
    segp = S(pu1, pv0, pu1, pv1)
    B.rect(segp[0], segp[1], 0.5, 0.8, 6.9, 7.9, mat="accent", trim=True, mullions=1)
    segp = S(pu0, pv0, pu1, pv0)
    B.rect(segp[0], segp[1], 0.5, 0.8, 6.9, 7.9, mat="accent", trim=True, mullions=1)
    segp = S(pu1, pv1, pu0, pv1)
    B.rect(segp[0], segp[1], 0.5, 0.8, 6.9, 7.9, mat="accent", trim=True, mullions=1)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Gamble--Robinson Company Warehouse", GERS, B,
      [0.50, 0.31, 0.25, 1], [0.32, 0.31, 0.30, 1], [0.16, 0.19, 0.23, 1], PAR, 8.45,
      "Manual bespoke, TEXT-ONLY (Photos PDF = NPS not-digitized placeholder). "
      "S7: 40x90ft dark-brick warehouse, stepped parapet, corbelled stringcourse, "
      "west rail loading docks, east creek windows+sign panel, north metal addition, "
      "12x20ft metal elevator penthouse. MAJOR footprint mismatch: ML polygon 13.5x9.1m "
      "vs text 12.2x27.4m; evidence form anchored on facade edge. No generator, no photo textures.",
      texture="brick")
