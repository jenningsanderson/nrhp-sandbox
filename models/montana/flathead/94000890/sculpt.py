#!/usr/bin/env python3
"""MANUAL bespoke: Gregg--Moses House (94000890), Kalispell, 1900 four-square.
Read nomination S7/S8 + Photos pp.1,3,5,7,9,11 (captions 2,4,6,8,10,12:
W front, NW, SW, E rear, SE, garage). Evidence: two-level four-square,
painted wood-shingle siding, wide eaves, truncated hipped wood-shingle roof,
two corbeled brick chimneys in centre, hipped-roof full-width front porch
with shingled railing + square supports, 1/1 double-hung + casement windows,
narrow wood belt below second-floor windows, shed-roofed rear addition,
concrete slab foundation, contemporary slab front door. Photo p.1 front
upper: tall / small-square / small-square / tall windows; porch door centre,
large window right. P.5 south side: 2 tall upper + 2 tall lower. P.7 rear:
tall + small upper, shed addition with door south, window centre, meters N.
FOOTPRINT FLAG: Overture/OSM polygon is a stepped plus-shape 12.4x7.3m in
its own axes (u=15.5deg ENE depth, v=NNW width); it does not match the
square four-square block in every photo (corners cut, porch traced only
3.4m wide, rear block 5.3m deep). Model uses footprint extent/axes:
main block 7.0(u)x7.3(v)m, porch west to u=-6.35, rear addition east to
u=6.05 width 4.34m as traced; main corners filled per photos.
Heights: manifest area-default eave 5.0/total 8.02 rejected for a 2-story
house (porch roof alone ~3m in p.1); eave 6.0, truncated top 8.55,
chimneys 9.45 by photo proportion. Garage (noncontributing, p.11) omitted.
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
 {'gersId':'ce6181b9-3ffe-4973-ac9d-fe4638e71003','version':1,
  'outline':[[-114.3234103,48.196523],[-114.3233431,48.1965355],[-114.3233589,48.1965732],[-114.3234274,48.1965605],[-114.3234319,48.1965712],[-114.3234688,48.1965643],[-114.3234653,48.1965559],[-114.323501,48.1965493],[-114.3234994,48.1965456],[-114.3235195,48.1965419],[-114.3235072,48.1965124],[-114.3234859,48.1965163],[-114.3234834,48.1965103],[-114.3234579,48.196515],[-114.3234513,48.196499],[-114.323404,48.1965078],[-114.3234103,48.196523]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000890", "ce6181b9-3ffe-4973-ac9d-fe4638e71003"
TH = math.radians(15.5); EU = (math.cos(TH), math.sin(TH)); EV = (-math.sin(TH), math.cos(TH))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, TOP = 6.0, 8.55
def build():
    pts, b = footprint(GERS); B = Builder(pts); B.c = T(-1.1, 0); g = B.g
    def rect_walls(u0, u1, v0, v1, h, mat="wall", h0=0.0, off=0.0):
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], h, mat, h0, off)
    def strip_rect(u0, u1, v0, v1, h0, h1, mat, off):
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.strip(seg[0], seg[1], h0, h1, mat, off)
    def box_uv(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=-TH)
    def frustum(u0, u1, v0, v1, h0, iu, iv, h1, mat="roof", cap=True):
        a = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
        bb = [(u0+iu, v0+iv), (u1-iu, v0+iv), (u1-iu, v1-iv), (u0+iu, v1-iv)]
        for k in range(4):
            B.roof_quad(mat, (T(*a[k]), h0), (T(*a[(k+1) % 4]), h0),
                        (T(*bb[(k+1) % 4]), h1), (T(*bb[k]), h1))
        if cap:
            box_uv(mat, bb[0][0], bb[2][0], bb[0][1], bb[2][1], h1-0.07, h1)
    # main four-square block + foundation + belt below 2nd-floor windows
    rect_walls(-4.66, 2.34, -3.65, 3.65, EAVE)
    strip_rect(-4.66, 2.34, -3.65, 3.65, 0, 0.38, "trim", 0.07)
    strip_rect(-4.66, 2.34, -3.65, 3.65, 3.78, 3.98, "trim", 0.07)
    strip_rect(-4.66, 2.34, -3.65, 3.65, 5.78, EAVE, "trim", 0.10)  # boxed eave/frieze
    # truncated hipped roof, wide eaves
    frustum(-5.12, 2.80, -4.11, 4.11, EAVE, 2.35, 2.35, TOP)
    # two corbeled brick chimneys at centre (accent = dark brick)
    for v in (-1.25, 1.25):
        box_uv("accent", -1.48, -0.82, v-0.33, v+0.33, 7.6, 9.32)
        box_uv("accent", -1.56, -0.74, v-0.41, v+0.41, 9.02, 9.20)  # corbel course
        box_uv("trim", -1.58, -0.72, v-0.43, v+0.43, 9.32, 9.45)
    # front (west) face
    f = S(-4.66, -3.65, -4.66, 3.65)
    def tf(v): return (v+3.65)/7.3
    for v, w, h0, h1 in [(-2.5, .95, 4.15, 5.72), (-0.85, .75, 4.78, 5.65),
                         (0.85, .75, 4.78, 5.65), (2.5, .95, 4.15, 5.72)]:
        B.rect(f[0], f[1], tf(v), w, h0, h1, mullions=0)
    B.rect(f[0], f[1], tf(-2.4), 1.1, 1.0, 2.68, mullions=0)
    B.rect(f[0], f[1], tf(2.45), 1.35, 0.85, 2.68, mullions=1)
    B.rect(f[0], f[1], tf(0.1), 1.05, 0.28, 2.42, mat="accent", mullions=0)  # slab door
    # full-width front porch: floor, shingled railing, square supports, hip roof
    box_uv("trim", -6.35, -4.6, -3.65, 3.65, 0, 0.28)
    for v0, v1 in [(-3.65, -0.75), (0.95, 3.65)]:  # front railing, gap at steps
        seg = S(-6.22, v0, -6.22, v1); B.wall(seg[0], seg[1], 1.02, "wall", 0.28, 0)
        B.strip(seg[0], seg[1], 1.02, 1.12, "trim", 0.05)
    for v in (-3.65, 3.65):
        seg = S(-6.22, v, -4.66, v); B.wall(seg[0], seg[1], 1.02, "wall", 0.28, 0)
        B.strip(seg[0], seg[1], 1.02, 1.12, "trim", 0.05)
    for v in (-3.5, -1.2, 1.2, 3.5):
        c = T(-6.18, v); B.column(c[0], c[1], 0.28, 2.92, r=0.17, square=True)
    frustum(-6.58, -4.48, -3.88, 3.88, 2.92, 0.62, 0.62, 3.72)
    for i in range(2):  # entry steps west
        box_uv("trim", -6.95+i*0.32, -6.63+i*0.32, -0.55, 0.75, 0, 0.14+i*0.14)
    # south side (p.5): two tall upper, two tall lower
    s = S(-4.66, -3.65, 2.34, -3.65)
    def ts(u): return (u+4.66)/7.0
    for u in (-3.2, 0.6): B.rect(s[0], s[1], ts(u), 0.95, 4.15, 5.72, mullions=0)
    for u in (-3.0, 0.8): B.rect(s[0], s[1], ts(u), 0.95, 1.0, 2.68, mullions=0)
    # north side (p.3, partly treed): small + tall upper, small + tall lower
    n = S(2.34, 3.65, -4.66, 3.65)
    def tn(u): return (2.34-u)/7.0
    B.rect(n[0], n[1], tn(-3.3), 0.75, 4.7, 5.65, mullions=0)
    B.rect(n[0], n[1], tn(0.7), 0.95, 4.15, 5.72, mullions=0)
    B.rect(n[0], n[1], tn(-1.2), 0.8, 1.35, 2.45, mullions=0)
    B.rect(n[0], n[1], tn(1.3), 0.95, 1.0, 2.68, mullions=0)
    # rear (east) upper windows above addition (p.7)
    r = S(2.34, 3.65, 2.34, -3.65)
    def tr(v): return (3.65-v)/7.3
    B.rect(r[0], r[1], tr(2.35), 0.95, 4.15, 5.72, mullions=0)
    B.rect(r[0], r[1], tr(-2.3), 0.8, 4.7, 5.65, mullions=0)
    # shed-roofed rear addition, traced width 4.34m
    rect_walls(2.34, 6.05, -2.17, 2.17, 2.52)
    strip_rect(2.34, 6.05, -2.17, 2.17, 0, 0.35, "trim", 0.06)
    B.roof_quad("roof", (T(2.15, -2.42), 3.18), (T(2.15, 2.42), 3.18),
                (T(6.32, 2.42), 2.62), (T(6.32, -2.42), 2.62))
    for v in (-2.17, 2.17):  # shed side triangles
        g.triangle("wall", P(T(2.34, v), 2.52), P(T(6.05, v), 2.52), P(T(2.34, v), 3.12))
    e = S(6.05, 2.17, 6.05, -2.17)
    def te(v): return (2.17-v)/4.34
    B.rect(e[0], e[1], te(-1.1), 0.95, 0.22, 2.25, mat="accent", mullions=0)
    B.rect(e[0], e[1], te(0.55), 0.85, 1.05, 2.15, mullions=0)
    box_uv("trim", 6.05, 6.55, -1.75, -0.45, 0, 0.18)  # rear stoop (p.7)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Gregg--Moses House", GERS, B,
      [0.85, 0.82, 0.73, 1], [0.30, 0.28, 0.26, 1], [0.30, 0.20, 0.16, 1], EAVE, 9.45,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. Painted wood-shingle four-square, truncated hipped roof, wide eaves, belt below 2nd-floor windows, full-width hipped porch with shingled railing/square supports, two corbeled brick chimneys, shed rear addition. Eave 6.0/top 8.55/chimneys 9.45 by photo proportion (manifest area-default 5.0/8.02 rejected, flagged). Footprint stepped plus-shape does not match square block in photos; extent/axes used, corners filled (flagged). No generator, no photo textures.",
      texture="clapboard")
