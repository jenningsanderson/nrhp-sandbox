#!/usr/bin/env python3
"""MANUAL bespoke: Rosebud County Courthouse (86000807), Forsyth, Neo-Classical.
Read S7 + Photos pp.1(south),3(east),5(west), captions 2,4,6. Evidence:
two-story reinforced concrete/masonry on elevated sandstone foundation,
symmetrical, colossal pedimented frontispiece dominating south central
entrance, seven steps flanked by globe lamps on pedestals, paired wooden
doors multi-paned transom, egg-and-dart molding, small masonry balustraded
balcony on brackets, pair of Ionic columns + large pilasters supporting giant
pediment with oval tympanum window, basement 3 windows each side of entrance,
sandstone beltcourse wrapping building, spandrels between floors, copper
cornice with dentils/modillions + copper parapet cap, east/west 3 bays with
recessed central bays, basement entrances, 3 windows per bay per upper floor,
north doors + windows flanked by projecting columns, sandstone shed NE corner,
octagonal belvedere with 8 windows between paired Ionic columns, ribbed
copper dome designed for clock faces, 20ft flagpole.
Photos: south 7 bays (3+portico+3) x basement+2 floors, pediment, balcony;
east/west 9 windows/floor grouped 3-3-3, basement door center.
Footprint: rotated rectangle 28.6 (S facade) x 20.6m fits main block; north
edge of polygon is indented (ML artifact / shed) - modeled straight per text
symmetry, flagged. Heights by photo proportion vs 28.6m facade: cornice
11.4, parapet 12.3, pediment apex 14.0, dome top 17.8 (flagpole above,
excluded from total). Manifest area-default 8.85m rejected - far too low.
Local: u along south facade W->E, v inward (NW)."""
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
 {'gersId':'09201d6c-a003-40da-aa30-2fda4cefe8ba','version':1,
  'outline':[[-106.6749849,46.2677586],[-106.6751255,46.2679183],[-106.6751875,46.2678922],[-106.6752042,46.2679112],[-106.6753956,46.2678308],[-106.6753765,46.2678091],[-106.6754411,46.2677819],[-106.6753029,46.2676249],[-106.6749849,46.2677586]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000807", "09201d6c-a003-40da-aa30-2fda4cefe8ba"
EU = (0.857, 0.517); EV = (-0.517, 0.857); ORIGIN = (-6.5, -16.9)  # SW corner
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
W, D, CORN, PAR = 28.6, 20.6, 11.4, 12.3
YAW = math.atan2(-EU[1], EU[0])
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    faces = {"s": (T(0,0), T(W,0)), "e": (T(W,0), T(W,D)),
             "n": (T(W,D), T(0,D)), "w": (T(0,D), T(0,0))}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], PAR, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 2.15, "trim", 0.04)       # sandstone foundation
        B.strip(seg[0], seg[1], 2.15, 2.55, "trim", 0.22)    # beltcourse
        B.strip(seg[0], seg[1], 6.55, 6.95, "trim", 0.08)    # spandrel band
        # copper cornice: dentil strip + projecting cap + parapet cap
        B.strip(seg[0], seg[1], 10.75, 11.05, "accent", 0.30)
        B.strip(seg[0], seg[1], 11.05, CORN, "accent", 0.48)
        B.strip(seg[0], seg[1], PAR-0.18, PAR, "accent", 0.16)
        n, L = B.outward(seg[0], seg[1])
        for i in range(int(L/1.15)):
            B.rect(seg[0], seg[1], (i+0.5)/int(L/1.15), 0.4, 10.78, 11.02,
                   mat="wall", trim=False, mullions=0)
    # flat roof behind parapet
    a,bb,c,d = T(0,0),T(W,0),T(W,D),T(0,D)
    g.quad("roof", P(a,11.9),P(bb,11.9),P(c,11.9),P(d,11.9), u=8, v=6, normal=[0,1,0])
    # corner pilasters + parapet ball finials (photo)
    for name, seg in faces.items():
        L = W if name in "sn" else D
        for t in (0.035, 0.965):
            B.rect(seg[0], seg[1], t, 0.9, 2.55, 10.75, mat="wall", trim=False, mullions=0)
    for (u, v) in [(0.6,0.6),(W-0.6,0.6),(W-0.6,D-0.6),(0.6,D-0.6)]:
        c = T(u, v); g.sphere("trim", [c[0], PAR+0.32, -c[1]], 0.34, y_scale=1.0, segments=12, rings=8)
        g.box("trim", [c[0], PAR+0.05, -c[1]], [0.5,0.22,0.5], yaw=YAW)
    def win(seg, t, h0, h1, w=1.35):
        B.rect(seg[0], seg[1], t, w, h0, h1, mullions=1)
        B.rect(seg[0], seg[1], t, w, h1+0.02, h1+0.42, mat="trim", trim=False, mullions=0)  # infilled panel
    # SOUTH: 3 bays each side x basement+2 floors; central portico
    s = faces["s"]
    for u in (2.9, 6.0, 9.1, 19.5, 22.6, 25.7):
        t = u/W
        win(s, t, 0.55, 1.95, 1.25)
        win(s, t, 3.35, 6.35); win(s, t, 7.35, 10.35)
    # portico: projecting frontispiece, columns, pilasters, pediment, balcony
    pu0, pu1 = W/2-4.1, W/2+4.1
    pface = (T(pu0,-1.15), T(pu1,-1.15))
    B.wall(pface[0], pface[1], 11.05, "wall", 0, 0)
    for seg in [(T(pu0,0), T(pu0,-1.15)), (T(pu1,-1.15), T(pu1,0))]:
        B.wall(seg[0], seg[1], 11.05, "wall", 0, 0)
    B.strip(pface[0], pface[1], 10.75, 11.1, "accent", 0.25)
    # pediment triangle + raking cornice
    g.triangle("wall", P(T(pu0-0.3,-1.2),11.1), P(T(pu1+0.3,-1.2),11.1), P(T(W/2,-1.2),14.45))
    g.triangle("wall", P(T(pu1+0.3,0.2),11.1), P(T(pu0-0.3,0.2),11.1), P(T(W/2,0.2),14.45))
    g.quad("roof", P(T(pu0-0.3,-1.2),11.1), P(T(W/2,-1.2),14.45), P(T(W/2,0.2),14.45), P(T(pu0-0.3,0.2),11.1), u=3, v=1)
    g.quad("roof", P(T(W/2,-1.2),14.45), P(T(pu1+0.3,-1.2),11.1), P(T(pu1+0.3,0.2),11.1), P(T(W/2,0.2),14.45), u=3, v=1)
    B.disc(pface[0], pface[1], 0.5, 0.9, 12.3, "accent", 0.10, ring=True)  # oval tympanum window approx
    for u in (W/2-2.9, W/2+2.9):  # Ionic columns on pedestals
        c = T(u, -1.55)
        g.box("trim", [c[0], 2.9, -c[1]], [0.95,1.15,0.95], yaw=YAW)
        g.cylinder("trim", [c[0], 3.45, -c[1]], 0.34, 7.0, segments=14)
        g.box("trim", [c[0], 10.62, -c[1]], [1.0,0.36,1.0], yaw=YAW)
    for u in (pu0+0.55, pu1-0.55):  # giant pilasters
        B.rect(pface[0], pface[1], (u-pu0)/(pu1-pu0), 0.95, 2.55, 10.75, mat="trim", trim=False, mullions=0)
    # entrance: paired doors, transom, balcony above, steps, globe lamps
    B.door(pface[0], pface[1], 0.5, w=2.1, h0=2.15, h1=5.1, double=True, transom=True)
    win(pface, 0.5, 7.6, 9.9, 1.7)
    balc = (T(W/2-1.7,-1.95), T(W/2+1.7,-1.95))  # balcony face proud of portico wall
    B.strip(balc[0], balc[1], 6.5, 6.68, "trim", 0.02)
    B.strip(balc[0], balc[1], 7.22, 7.4, "trim", 0.02)
    for i in range(11):
        B.rect(balc[0], balc[1], (i+0.5)/11, 0.15, 6.68, 7.22, mat="trim", trim=False, mullions=0)
    for u in (W/2-1.2, W/2+1.2):  # brackets
        c = T(u, -1.55); g.box("trim", [c[0], 6.25, -c[1]], [0.35,0.55,0.8], yaw=YAW)
    B.steps(pface[0], pface[1], 0.5, w=4.6, top=2.15, n=7)
    for u in (W/2-3.9, W/2+3.9):
        c = T(u, -2.7)
        g.box("trim", [c[0], 0.55, -c[1]], [0.6,1.1,0.6], yaw=YAW)
        g.cylinder("accent", [c[0], 1.1, -c[1]], 0.07, 1.7, segments=8)
        g.sphere("trim", [c[0], 3.05, -c[1]], 0.30, y_scale=1.0, segments=12, rings=8)
    # EAST/WEST: 3 bays x 3 windows, recessed center bay panel, basement door
    for name in ("e", "w"):
        seg = faces[name]
        # recessed central bay shading panel
        cseg = (T(W, D/3) if name=="e" else T(0, 2*D/3), T(W, 2*D/3) if name=="e" else T(0, D/3))
        B.strip(cseg[0], cseg[1], 2.55, 10.75, "trim", 0.03)
        for i in range(9):
            v = 2.3 + i*2.0
            t = v/D if name == "e" else 1-v/D
            win(seg, t, 3.35, 6.35, 1.15); win(seg, t, 7.35, 10.35, 1.15)
            if abs(v-D/2) > 2.2:
                win(seg, t, 0.55, 1.95, 1.05)
        B.door(seg[0], seg[1], 0.5, w=1.9, h0=0.1, h1=2.05, double=True, transom=False)
        B.steps(seg[0], seg[1], 0.5, w=3.0, top=0.35, n=2)
    # NORTH: doors, twin windows, upper windows between projecting columns
    n = faces["n"]
    B.door(n[0], n[1], 0.5, w=1.9, h0=0.1, h1=2.05, double=True, transom=False)
    for u in (4.5, 8.5, 11.5, 17.1, 20.1, 24.1):
        t = 1-u/W
        win(n, t, 0.55, 1.95, 1.2); win(n, t, 3.35, 6.35); win(n, t, 7.35, 10.35)
    win(n, 0.5, 3.35, 6.35, 1.5); win(n, 0.5, 7.35, 10.35, 1.5)
    for u in (W/2-1.6, W/2+1.6):
        B.rect(n[0], n[1], 1-u/W, 0.45, 2.55, 10.75, mat="trim", trim=False, mullions=0)
    # sandstone shed NE corner (small, attached)
    c = T(W-1.4, D-1.2)
    g.box("trim", [c[0], 1.25, -c[1]], [2.8,2.5,2.4], yaw=YAW)
    # BELVEDERE: octagonal drum, 8 windows, paired columns, ribbed copper dome
    cx, cy = T(W/2, D/2)
    g.cylinder("wall", [cx, 11.9, -cy], 3.9, 0.7, segments=8)          # base plinth
    g.cylinder("wall", [cx, 12.6, -cy], 3.35, 2.7, segments=8)         # drum
    for i in range(8):
        ang = i*math.pi/4 + math.pi/8
        # window on each octagon face (approx radial placement)
        wx = cx + 3.28*math.cos(ang); wy = cy + 3.28*math.sin(ang)
        seg = ([wx-0.55*math.sin(ang), wy+0.55*math.cos(ang)],
               [wx+0.55*math.sin(ang), wy-0.55*math.cos(ang)])
        # outward via Builder centroid may flip; use direct poly with offset 0
        B.rect(seg[0], seg[1], 0.5, 1.05, 13.0, 14.9, mullions=1)
        for sgn in (-1, 1):  # paired Ionic columns at corners
            a2 = ang + sgn*0.30
            px = cx + 3.42*math.cos(a2); py = cy + 3.42*math.sin(a2)
            g.cylinder("trim", [px, 12.6, -py], 0.13, 2.7, segments=8)
    g.cylinder("accent", [cx, 15.3, -cy], 3.85, 0.45, segments=8)      # copper cornice
    # ribbed dome: stacked shrinking cylinders + sphere cap + finial + flagpole
    prof = [(3.55,15.75),(3.42,16.5),(3.0,17.25),(2.2,17.9),(1.15,18.35)]
    for (r0,h0),(r1,h1) in zip(prof, prof[1:]):
        g.cylinder("accent", [cx, h0, -cy], r0, h1-h0, segments=16, radius_top=r1)
    g.sphere("accent", [cx, 18.42, -cy], 0.42, y_scale=1.15, segments=12, rings=8)
    g.cylinder("accent", [cx, 18.65, -cy], 0.045, 6.1, segments=6)      # 20ft flagpole
    # clock faces in cardinal directions on dome (blank discs, no hands detail)
    for ang in (0, math.pi/2, math.pi, 3*math.pi/2):
        wx = cx + 3.02*math.cos(ang); wy = cy + 3.02*math.sin(ang)
        seg = ([wx-0.8*math.sin(ang), wy+0.8*math.cos(ang)],
               [wx+0.8*math.sin(ang), wy-0.8*math.cos(ang)])
        B.disc(seg[0], seg[1], 0.5, 1.2, 16.95, "trim", 0.06, seg=18)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Rosebud County Courthouse", GERS, B,
      [0.84,0.79,0.70,1],[0.45,0.43,0.41,1],[0.24,0.38,0.34,1],CORN,18.6,
      "Manual bespoke from S7+Photos pp.1,3,5 viewed. Sandstone foundation/beltcourse, 7-bay south w/ Ionic portico+pediment+balcony+7 steps+globe lamps, E/W 3 bays x3 windows, copper dentil cornice/parapet, octagonal belvedere w/ ribbed copper dome+clock discs+flagpole. Cornice 11.4 parapet 12.3 dome 18.6 by photo proportion (area-default 8.85 rejected). Footprint 28.6x20.6 rotated rect fits; north polygon indent modeled straight, flagged. No generator, no photo textures.",
      texture="ashlar")
