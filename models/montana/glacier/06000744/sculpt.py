#!/usr/bin/env python3
"""MANUAL bespoke: Chief Mountain Border Station and Quarters (06000744),
1939, NPS Rustic, A. Paul Brown. Read S7 in full + site plan (Text PDF
p.23) + first-floor plan (p.24). Photos PDF is NPS not-digitized
placeholder and Text PDF contains only photo captions (pp.27-29), so
this is TEXT+PLAN ONLY, labeled as such. Evidence: symmetrical 1.5-story
T-plan ~94x64 ft, front (east/NE) facade to MT 17 with inspection
canopy over two lanes on two heavy stone columns + two wood columns,
main paired entry with 10-light sidelights, dark brown horizontal
siding, white trim, wood-shake multiple roofs (side-gable/hip/shed),
four stone chimneys, rubble stone foundation exposed to walk-out
basement at west, two stone terraces flanking N/S at back, multi-light
wood casements everywhere (east 12, west 12 first-story in 4 triples +
4 basement 6/6 + 4 half-story, north 29, south 25), shed dormers N/S
and east, gable ends N/S with louvered vents + 9-light window in
western gables, west shed-roof entry porch to studio apartments with
wood stairs to terraces, south access ramp + batten doors. Contributing
garage (1941), pump house, water tank NOT modeled (separate resources;
garage is south of station per site plan).
FOOTPRINT: OSM polygon is a clean rotated T: local u (NE, to front)
-10.3..13.47, v (NW) -10.49..11.3; stem v-4.18..5.06, canopy
u6.6..13.47 v-7.89..5.07, cross u-10.3..-2.65 v-10.49..11.3. Fits
T+canopy; 94 ft length incl. canopy/terraces vs 23.8 m polygon,
flagged minor. Heights inferred: eave 4.4, ridge 7.5 m (1.5 story,
roofs come low); manifest area-default 5.0/8.2 not used, flagged.
Local: u toward front (NE), v toward north (NW); T(u,v) to plan.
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
 {'gersId':'087d5211-bc3a-4a74-b7bf-54b5aa9702c3','version':1,
  'outline':[[-113.6602069,48.9967881],[-113.6602976,48.9968889],[-113.6604868,48.9968157],[-113.6605305,48.9968643],[-113.6606203,48.9968296],[-113.6604678,48.9966601],[-113.6603835,48.9966927],[-113.6604276,48.9967418],[-113.660314,48.9967858],[-113.6602879,48.9967568],[-113.6602069,48.9967881]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "06000744", "087d5211-bc3a-4a74-b7bf-54b5aa9702c3"
EU = (math.cos(math.radians(30.3)), math.sin(math.radians(30.3)))
EV = (-EU[1], EU[0])
def T(u, v): return [u*EU[0] + v*EV[0], u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 4.4, 7.5
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # --- masses: stem (front block) + west cross block ---
    # stem u-3..6.6, v-4.18..5.06 ; cross u-10.3..-2.65, v-10.49..11.3
    stem = {"front": S(6.6, -4.18, 6.6, 5.06), "north": S(6.6, 5.06, -2.65, 5.06),
            "south": S(-2.65, -4.18, 6.6, -4.18)}
    cross = {"west": S(-10.3, 11.3, -10.3, -10.49),
             "north": S(-2.65, 11.3, -10.3, 11.3),
             "south": S(-10.3, -10.49, -2.65, -10.49),
             "eastN": S(-2.65, 5.06, -2.65, 11.3),
             "eastS": S(-2.65, -10.49, -2.65, -4.18)}
    for seg in list(stem.values()) + list(cross.values()):
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.85, "trim", 0.08)       # stone foundation
        B.strip(seg[0], seg[1], EAVE-0.3, EAVE, "trim", 0.06)  # white frieze
    # west walk-out basement: taller stone base on west face
    B.strip(cross["west"][0], cross["west"][1], 0, 1.7, "trim", 0.03)
    B.wall(cross["west"][0], cross["west"][1], 6.0, "wall", EAVE, 0)  # half-story west wall
    # --- roofs: stem gable ridge along u; cross gable ridge along v ---
    def roof_quad(a, bb, c, d, ha, hb, hc, hd):
        g.quad("roof", P(T(*a), ha), P(T(*bb), hb), P(T(*c), hc), P(T(*d), hd), u=4, v=2)
    # stem roof (overhang 0.45), ridge v=0.44: two slopes + front gable
    roof_quad((7.05, -4.63), (-3.1, -4.63), (-3.1, 0.44), (7.05, 0.44),
              EAVE, EAVE, RIDGE, RIDGE)
    roof_quad((-3.1, 5.51), (7.05, 5.51), (7.05, 0.44), (-3.1, 0.44),
              EAVE, EAVE, RIDGE, RIDGE)
    g.triangle("wall", P(T(6.6, -4.18), EAVE), P(T(6.6, 5.06), EAVE),
               P(T(6.6, 0.44), RIDGE))
    # cross roof ridge along v at u=-6.5, gable ends N/S
    # west slope terminates high (shed overhang over half-story entry)
    roof_quad((-10.75, 11.75), (-10.75, -10.94), (-6.5, -10.94), (-6.5, 11.75),
              5.65, 5.65, RIDGE, RIDGE)
    roof_quad((-2.2, -10.94), (-2.2, 11.75), (-6.5, 11.75), (-6.5, -10.94),
              EAVE, EAVE, RIDGE, RIDGE)
    for vv in (11.3, -10.49):
        g.triangle("wall", P(T(-10.3, vv), EAVE), P(T(-2.65, vv), EAVE),
                   P(T(-6.5, vv), RIDGE))
        # louvered attic vent + 9-light gable window
        seg = S(-10.3, vv, -2.65, vv) if vv > 0 else S(-2.65, vv, -10.3, vv)
        B.rect(seg[0], seg[1], 0.5, 0.55, 6.15, 6.85, mat="accent", mullions=2)
        B.rect(seg[0], seg[1], 0.5, 0.95, 4.75, 5.9, mat="accent", mullions=2)
    # shed dormers on stem north + south slopes (4 single-light each N,
    # two double sets S) as low boxes breaking the slope
    def dormer(u, side):
        v0 = 5.06 if side > 0 else -4.18
        seg = S(u-1.5, v0+side*0.28, u+1.5, v0+side*0.28) if side > 0 else S(u+1.5, v0+side*0.28, u-1.5, v0+side*0.28)
        B.wall(seg[0], seg[1], 5.65, "wall", EAVE-0.2, 0)
        for i in range(4):
            B.rect(seg[0], seg[1], (i+0.5)/4, 0.55, 4.55, 5.45,
                   mat="accent", mullions=0)
        a, bb = T(u-1.7, v0 + side*0.35), T(u+1.7, v0 + side*0.35)
        c, d = T(u+1.7, v0 - side*1.6), T(u-1.7, v0 - side*1.6)
        g.quad("roof", P(a, 5.8), P(bb, 5.8), P(c, 6.35), P(d, 6.35), u=2, v=1)
    B.c = tuple(T(1.8, 0.44)); dormer(2.2, 1); dormer(2.2, -1)
    B.c = tuple(T(-6.5, 0))
    # east shed dormers on cross east slopes (9-light, text) simplified:
    for vv in (8.2, -7.4):
        seg = S(-2.65, vv-0.8, -2.65, vv+0.8)
        B.rect(seg[0], seg[1], 0.5, 1.05, 4.7, 5.8, mat="accent", mullions=2)
    # --- canopy over two inspection lanes, east of front facade ---
    # slab u6.6..13.47, v-7.89..5.07, slight slope, shake top
    a, bb, c, d = T(6.4, -8.1), T(13.65, -8.1), T(13.65, 5.3), T(6.4, 5.3)
    g.quad("roof", P(a, 4.05), P(bb, 3.75), P(c, 3.75), P(d, 4.05), u=4, v=4,
           normal=[0, 1, 0])
    for seg in [S(13.47, -7.89, 13.47, 5.07), S(6.6, 5.07, 13.47, 5.07),
                S(13.47, -7.89, 6.6, -7.89)]:
        B.strip(seg[0], seg[1], 3.35, 3.78, "wall", 0.05)   # canopy fascia
    # two heavy stone columns at canopy end + two wood columns mid-lane
    for vv in (-7.3, 4.5):
        cc = T(12.9, vv); yaw = math.atan2(-EU[1], EU[0])
        g.box("trim", [cc[0], 1.7, -cc[1]], [0.85, 3.4, 0.85], yaw=yaw)
    for vv in (-3.4, 0.6):
        cc = T(12.9, vv); B.column(cc[0], cc[1], 0, 3.4, r=0.13, mat="accent")
    # --- fenestration ---
    B.c = tuple(T(1.8, 0.44))
    f = stem["front"]
    B.door(f[0], f[1], 0.5, w=1.7, h0=0.25, h1=2.6, double=True, transom=False)
    B.steps(f[0], f[1], 0.5, w=2.6, top=0.25, n=2)
    for t in (0.36, 0.64):  # 10-light sidelights
        B.rect(f[0], f[1], t, 0.5, 0.7, 2.75, mat="accent", mullions=1)
    for t in (0.08, 0.17, 0.83, 0.92):  # double 6-light sets each side
        B.rect(f[0], f[1], t, 0.72, 1.15, 2.7, mat="accent", mullions=2)
    # north stem: row of nine 6-light near canopy + fire-escape door west
    n = stem["north"]
    for i in range(9):
        B.rect(n[0], n[1], 0.08 + i*0.075, 0.62, 1.15, 2.7,
               mat="accent", mullions=2)
    B.door(n[0], n[1], 0.93, w=0.95, h0=0.3, h1=2.5, transom=False)
    # south stem: group of five + group of two divided by batten door+ramp
    s = stem["south"]
    for i in range(5):
        B.rect(s[0], s[1], 0.1 + i*0.085, 0.62, 1.15, 2.7,
               mat="accent", mullions=2)
    B.door(s[0], s[1], 0.58, w=0.95, h0=0.35, h1=2.5, transom=False)
    for t in (0.72, 0.83):
        B.rect(s[0], s[1], t, 0.62, 1.15, 2.7, mat="accent", mullions=2)
    B.c = tuple(T(-6.5, 0))
    # cross east faces: double 6-light sets + terrace doors
    for key in ("eastN", "eastS"):
        seg = cross[key]
        for t in (0.3, 0.48):
            B.rect(seg[0], seg[1], t, 0.72, 1.15, 2.7, mat="accent", mullions=2)
        B.door(seg[0], seg[1], 0.78, w=0.95, h0=0.3, h1=2.5, transom=False)
    # cross north/south ends: five 9-light second-story + first-story pair
    for key in ("north", "south"):
        seg = cross[key]
        for i in range(5):
            B.rect(seg[0], seg[1], 0.22 + i*0.14, 0.68, 3.35, 4.25,
                   mat="accent", mullions=2)
        for t in (0.3, 0.7):
            B.rect(seg[0], seg[1], t, 0.72, 1.15, 2.7, mat="accent", mullions=2)
    # west back: 4 triple sets first story, 4 basement 6/6, half-story
    # double sets + two studio doors under shed porch, stone terraces
    w = cross["west"]
    for base in (0.12, 0.37, 0.62, 0.87):
        for k in (-0.028, 0, 0.028):
            B.rect(w[0], w[1], base+k, 0.6, 2.0, 3.55, mat="accent", mullions=2)
    for t in (0.18, 0.4, 0.62, 0.84):
        B.rect(w[0], w[1], t, 0.8, 0.45, 1.55, mat="accent", mullions=1)
    for t in (0.42, 0.58):
        B.door(w[0], w[1], t, w=0.92, h0=3.85, h1=5.9, transom=False)
    for t in (0.3, 0.36, 0.64, 0.7):
        B.rect(w[0], w[1], t, 0.66, 4.35, 5.75, mat="accent", mullions=2)
    # west shed porch slab + posts; stone terraces at both ends
    a, bb = T(-12.3, 3.6), T(-12.3, -3.6); c, d = T(-10.2, -3.6), T(-10.2, 3.6)
    g.quad("roof", P(a, 6.05), P(bb, 6.05), P(c, 6.45), P(d, 6.45), u=3, v=2)
    for vv in (-3.4, 0, 3.4):
        cc = T(-12.1, vv); B.column(cc[0], cc[1], 1.7, 6.0, r=0.11, mat="accent")
    for vv in (9.2, -8.4):
        cc = T(-11.6, vv); yaw = math.atan2(-EU[1], EU[0])
        g.box("trim", [cc[0], 0.85, -cc[1]], [2.6, 1.7, 4.2], yaw=yaw)
    # four stone chimneys
    for (u, v) in [(4.6, 0.44), (-0.5, 0.44), (-6.5, 6.5), (-6.5, -5.8)]:
        cc = T(u, v); yaw = math.atan2(-EU[1], EU[0])
        g.box("trim", [cc[0], RIDGE-0.4, -cc[1]], [0.85, 2.6, 0.85], yaw=yaw)
        g.box("accent", [cc[0], RIDGE+0.95, -cc[1]], [1.0, 0.18, 1.0], yaw=yaw)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Chief Mountain Border Station and Quarters", GERS, B,
        [0.40, 0.28, 0.20, 1], [0.38, 0.34, 0.30, 1], [0.16, 0.20, 0.22, 1],
        EAVE, RIDGE+1.05,
        "Manual bespoke TEXT+PLAN ONLY (Photos PDF not-digitized placeholder; Text PDF captions only) from S7+site/floor plans pp.23-24. Dark brown siding, white trim, shake roofs, T-plan stem+west cross, inspection canopy on stone+wood columns, stone foundation/terraces, 4 stone chimneys, grouped multi-light casements, shed dormers. Eave 4.4/ridge 7.5m inferred (manifest 5.0/8.2 area-default not used). OSM T footprint fits; garage/pump house/water tank not modeled. No generator, no photo textures.",
        texture="clapboard")
