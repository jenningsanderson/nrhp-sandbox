#!/usr/bin/env python3
"""MANUAL bespoke: Smith House (94000915), 1907, 476 Fourth Ave E N, Kalispell.
Read S7 + Photos pp.1,3,5,7,9,11 (captions even pp.: SE, SE, NE, NW, SW, NW;
p.11 is the contributing side-gabled garage, NOT modeled). Text: 1.5-story
gambrel-roofed transitional Colonial Revival, clapboard + decorative wood
shinglework above first floor, wrap-around front porch on square columns,
gambrel-roofed front wing, gabled rear wing, leaded-glass window in front,
bay window on south, partial native-rock basement, 1/1 double-hung windows,
small rear porch (enclosed) shown on 1927 Sanborn, kitchen extending rear.
Photos: main block gambrel ridge N-S w/ paired upper windows in shingled
north+south gambrel ends, south bay below paired windows, front (east)
wing gambrel end w/ paired upper windows, porch wrapping east+south with
lattice skirt + square columns, north side small horizontal window +
projecting north bay, rear gabled wing + enclosed porch west, tall brick
chimney at junction, composition shingles, white paint.
Footprint (u east 14.1deg, v north): main block u[-4.9,2.7] v[-4.6,5.5],
front wing + porch to u6.95 v[-4.6,1.94], enclosed rear porch u[-5.83,-4.9];
porch/bay taken as inside footprint (interpretation, minor flag).
Principal facade = east gambrel front wing (4th Ave frontage).
Heights: wall/gambrel eave 3.5 m, main peak 8.73 m (Overture height kept
as peak), front wing peak 8.3 m; chimney ~10.2 m above ridge per photos.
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
 {'gersId':'4c4decf8-2e29-4a0b-b4da-ffc5d8b1ee15','version':2,
  'outline':[[-114.3104445,48.2055074],[-114.3102783,48.2055355],[-114.3102994,48.2055925],[-114.3103554,48.2055835],[-114.3103662,48.205614],[-114.3104783,48.2055959],[-114.3104445,48.2055074]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000915", "4c4decf8-2e29-4a0b-b4da-ffc5d8b1ee15"
A = math.radians(14.1); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, PEAK = 3.5, 8.73

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def box_uv(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0 + u1) / 2, (v0 + v1) / 2)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [abs(u1 - u0), h1 - h0, abs(v1 - v0)], yaw=-A)
    def walls(u0, u1, v0, v1, h=EAVE):
        segs = {"s": S(u0, v0, u1, v0), "e": S(u1, v0, u1, v1),
                "n": S(u1, v1, u0, v1), "w": S(u0, v1, u0, v0)}
        for seg in segs.values():
            B.wall(seg[0], seg[1], h, "wall", 0, 0)
            B.strip(seg[0], seg[1], 0, 0.45, "accent", 0.04)     # rock basement (dark)
            B.strip(seg[0], seg[1], 3.02, h, "trim", 0.045)      # shingle band
        return segs
    def gambrel_v(u0, u1, v0, v1, ridge_u, peak, break_h=6.3, inset=1.6):
        # ridge along v, slopes east/west, gambrel end profiles at v0/v1
        prof = [(u0, EAVE), (u0 + inset, break_h), (ridge_u, peak),
                (u1 - inset, break_h), (u1, EAVE)]
        for v in (v0, v1):
            for i in range(1, len(prof) - 1):
                g.triangle("trim", P(T(prof[0][0], v), prof[0][1]),
                           P(T(prof[i][0], v), prof[i][1]), P(T(prof[i + 1][0], v), prof[i + 1][1]))
        for (ua, ha), (ub, hb) in zip(prof, prof[1:]):
            B.roof_quad("roof", (T(ua - (0.28 if ua == u0 else 0), v0 - 0.25), ha),
                        (T(ua - (0.28 if ua == u0 else 0), v1 + 0.25), ha),
                        (T(ub + (0.28 if ub == u1 else 0), v1 + 0.25), hb),
                        (T(ub + (0.28 if ub == u1 else 0), v0 - 0.25), hb))
    def gambrel_u(u0, u1, v0, v1, ridge_v, peak, break_h=6.1, inset=1.3):
        prof = [(v0, EAVE), (v0 + inset, break_h), (ridge_v, peak),
                (v1 - inset, break_h), (v1, EAVE)]
        for u in (u1,):   # east gambrel end only; west dies into main block
            for i in range(1, len(prof) - 1):
                g.triangle("trim", P(T(u, prof[0][0]), prof[0][1]),
                           P(T(u, prof[i][0]), prof[i][1]), P(T(u, prof[i + 1][0]), prof[i + 1][1]))
        for (va, ha), (vb, hb) in zip(prof, prof[1:]):
            B.roof_quad("roof", (T(u1 + 0.25, va - (0.28 if va == v0 else 0)), ha),
                        (T(u0 - 0.6, va - (0.28 if va == v0 else 0)), ha),
                        (T(u0 - 0.6, vb + (0.28 if vb == v1 else 0)), hb),
                        (T(u1 + 0.25, vb + (0.28 if vb == v1 else 0)), hb))

    M = walls(-4.9, 2.7, -4.6, 5.5)          # main block
    F = walls(2.7, 5.7, -3.4, 1.9)           # front (east) wing
    gambrel_v(-4.9, 2.7, -4.6, 5.5, -1.1, PEAK)
    gambrel_u(2.7, 5.7, -3.4, 1.9, -0.75, 8.3)
    # wrap porch east + south of front wing: floor, lattice skirt, columns, flat roof
    box_uv("trim", 5.7, 7.0, -4.6, 1.9, 0.35, 0.6)
    box_uv("trim", 2.7, 7.0, -4.6, -3.4, 0.35, 0.6)
    box_uv("accent", 6.82, 7.0, -4.6, 1.9, 0.02, 0.35)     # lattice skirt
    box_uv("accent", 2.7, 7.0, -4.6, -4.42, 0.02, 0.35)
    for v in (-4.35, -2.3, -0.25, 1.65):
        box_uv("trim", 6.68, 6.92, v - 0.12, v + 0.12, 0.6, 3.05)
    for u in (3.0, 4.9):
        box_uv("trim", u - 0.12, u + 0.12, -4.47, -4.23, 0.6, 3.05)
    box_uv("roof", 5.55, 7.2, -4.8, 2.1, 3.05, 3.32)
    box_uv("roof", 2.55, 7.2, -4.8, -3.25, 3.05, 3.32)
    box_uv("trim", 5.55, 7.2, -4.8, 2.1, 2.88, 3.05)      # fascia
    # porch steps east
    for i in range(3):
        box_uv("trim", 7.0 + i * 0.3, 7.32 + i * 0.3, -1.55, 0.05, 0, 0.42 - i * 0.14)
    # front wing east wall: door + leaded-glass window; paired upper in gambrel end
    e = F["e"]; te = lambda v: (v + 3.4) / 5.3
    B.door(e[0], e[1], te(0.55), w=1.0, h0=0.6, h1=2.75, transom=False)
    B.rect(e[0], e[1], te(-1.85), 1.35, 0.95, 2.6, mullions=2)   # leaded glass
    for v in (-1.25, -0.25):
        B.rect(e[0], e[1], te(v), 0.72, 4.55, 6.35, mullions=0)
    # front wing south wall windows behind porch; north wall small window
    fs = F["s"]
    for u in (3.6, 4.9):
        B.rect(fs[0], fs[1], (u - 2.7) / 3.0, 0.85, 0.95, 2.6, mullions=0)
    fn = F["n"]; B.rect(fn[0], fn[1], 0.45, 0.95, 1.9, 2.5, mullions=0)
    # main south: bay window + paired upper in gambrel end
    bay = [S(-1.7, -4.6, -0.9, -5.05), S(-0.9, -5.05, 1.1, -5.05), S(1.1, -5.05, 1.9, -4.6)]
    for seg in bay:
        B.wall(seg[0], seg[1], 3.05, "wall", 0, 0)
        B.rect(seg[0], seg[1], 0.5, 0.95, 0.8, 2.65, mullions=1)
    box_uv("roof", -1.85, 2.05, -5.2, -4.45, 3.05, 3.28)
    ms = M["s"]; tms = lambda u: (u + 4.9) / 7.6
    for u in (-1.65, -0.55):
        B.rect(ms[0], ms[1], tms(u), 0.72, 4.55, 6.35, mullions=0)
    B.rect(ms[0], ms[1], tms(-3.6), 0.85, 0.95, 2.6, mullions=0)
    # main north: paired upper/lower + small horizontal window (photo p.5)
    mn = M["n"]; tmn = lambda u: (2.7 - u) / 7.6
    for u in (-1.65, -0.55):
        B.rect(mn[0], mn[1], tmn(u), 0.72, 4.55, 6.35, mullions=0)
    B.rect(mn[0], mn[1], tmn(-1.1), 1.15, 0.95, 2.6, mullions=1)
    B.rect(mn[0], mn[1], tmn(1.6), 1.0, 2.0, 2.55, mullions=0)
    # main east wall exposed north of front wing
    me = M["e"]; B.rect(me[0], me[1], (4.2 + 4.6) / 10.1, 0.85, 0.95, 2.6, mullions=0)
    # rear gabled wing + enclosed porch west (photos pp.7,9)
    box_uv("wall", -5.83, -4.9, -4.6, -0.3, 0, 2.95)
    box_uv("roof", -6.0, -4.75, -4.75, -0.15, 2.95, 3.2)
    rw = S(-5.83, -0.3, -5.83, -4.6)
    for v in (-3.7, -2.5):
        B.rect(rw[0], rw[1], (-0.3 - v) / 4.3, 0.85, 1.15, 2.25, mullions=0)
    B.door(rw[0], rw[1], (-0.3 + 1.1) / 4.3, w=0.95, h0=0.35, h1=2.45, transom=False)
    # rear-wing gable profile on west face of main block, south portion
    for (v0, v1) in [(-4.6, -0.3)]:
        g.triangle("wall", P(T(-4.92, v0), EAVE), P(T(-4.92, v1), EAVE), P(T(-4.92, -2.45), 5.9))
    B.rect(S(-4.95, -0.3, -4.95, -4.6)[0], S(-4.95, -0.3, -4.95, -4.6)[1],
           (-0.3 + 2.45) / 4.3, 0.7, 3.9, 5.15, mullions=0)
    mw = M["w"]
    for v in (1.6, 4.0):
        B.rect(mw[0], mw[1], (5.5 - v) / 10.1, 0.85, 0.95, 2.6, mullions=0)
    # chimneys: tall brick at junction + smaller rear stack (photos)
    box_uv("accent", 0.55, 1.25, -0.15, 0.55, 5.5, 10.2)
    box_uv("accent", 0.45, 1.35, -0.25, 0.65, 10.2, 10.38)
    box_uv("accent", -3.3, -2.75, 3.2, 3.75, 7.0, 9.35)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Smith House", GERS, B,
      [0.90, 0.88, 0.82, 1], [0.45, 0.41, 0.37, 1], [0.16, 0.20, 0.24, 1], EAVE, PEAK,
      "Manual bespoke from S7 + Photos pp.1,3,5,7,9,11 viewed (p.11 garage not modeled). Main gambrel block ridge N-S with shingled gambrel ends + paired upper windows, south bay, east gambrel front wing with leaded-glass window, wrap porch east+south on square columns with lattice skirt, rear gabled wing + enclosed porch west, tall brick chimney. Gambrel eave 3.5m, main peak 8.73m (Overture height as peak). Footprint used with porch/bay inside it (interpretation). No generator, no photo textures.",
      texture="clapboard")
