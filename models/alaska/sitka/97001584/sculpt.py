#!/usr/bin/env python3
"""Sitka US Post Office and Court House, Sitka (97001584). Evidence: 'flat roofed, two-story reinforced concrete building over partially exposed basement... measures 117 x 56 feet; upper floor 91 x 56 centrally placed' 'equal bays, fenestration in vertical recessed panels, decorative concrete spandrels'; Art Deco/Stripped Classical, piers, frieze/cornice Photo: white concrete block, tall vertical window bays, central stairs, lower side wings
Match: City of Sitka Building 799m2 at 4.5m; footprint merges stepped main+upper floors/wings. Origin = footprint anchor.Stage 5 fix: rebuilt as flat-roofed stepped tiers (117x56 ft lower, 91x56 ft upper centrally placed) with thin flat asphalt slabs, parapet/frieze/cornice bands, five recessed vertical bays on both floors with piers and decorative spandrels, central entry with lettering frieze and symmetrical stairs with cheek walls, basement lights; pitched-roof reading removed; proud openings, panelized walls, wall baseColorFactor; wrong-shape kept. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "97001584"; NAME = 'Sitka US Post Office and Court House'
GERS = "006c8eab-af79-459b-bc29-bac5b7ba6d94"
ANG = 57.2; EAVE = 10.4; TOTAL = 10.65
WALL = [0.85, 0.83, 0.79, 1]; ROOF = [0.42, 0.41, 0.4, 1]; ACCENT = [0.16, 0.19, 0.22, 1]; TEXTURE = "concrete"
ANCHOR = (-135.33879925, 57.04896327272727)
WKB = "0103000000010000001700000014c7269ed8ea60c07d45121846864c400872f508daea60c013dd0e6844864c400508d5bcd9ea60c031b43a3943864c408bc6dadfd9ea60c0b408201043864c40fcb26ac6d8ea60c021b715b13e864c408ce953d8d6ea60c04411f7fd40864c40c877cebbd6ea60c0324ae18b40864c4027dfc72cd6ea60c004e621533e864c40b6b35483d5ea60c021414c1d3f864c40e61d4c2fd6ea60c0616c21c841864c409f2f078bd4ea60c07832eebc43864c402d4377a4d5ea60c00b84f81b48864c4004f2dbc6d5ea60c02398b4f347864c4021acc612d6ea60c0db41db2049864c401557957dd7ea60c070d9d77047864c40b82e466ed7ea60c094f7713447864c40b257699cd7ea60c0359314fd46864c4053211e89d7ea60c0b8b9e7af46864c402310afebd7ea60c0e8b34d3b46864c4044ef9e4dd8ea60c018aeb3c645864c40a325ea60d8ea60c000c8091346864c409d4e0d8fd8ea60c0a163acdb45864c4014c7269ed8ea60c07d45121846864c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '006c8eab-af79-459b-bc29-bac5b7ba6d94', 'version': 1, 'outline': [[-135.3389426, 57.0490141], [-135.3391156, 57.0489626], [-135.3390793, 57.0489265], [-135.339096, 57.0489216], [-135.3389618, 57.0487882], [-135.3387262, 57.0488584], [-135.3387126, 57.0488448], [-135.3386444, 57.048777], [-135.3385636, 57.0488011], [-135.3386456, 57.0488825], [-135.3384452, 57.0489422], [-135.3385794, 57.0490756], [-135.3385958, 57.0490708], [-135.338632, 57.0491067], [-135.338805, 57.0490552], [-135.3387977, 57.049048], [-135.3388197, 57.0490414], [-135.3388105, 57.0490322], [-135.3388575, 57.0490183], [-135.3389042, 57.0490044], [-135.3389134, 57.0490135], [-135.3389354, 57.0490069], [-135.3389426, 57.0490141]]},
]
U0, U1, V0, V1 = -17.8, 17.8, -8.5, 8.5  # main block, footprint UV metres
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
    footprint_from_wkb, uv_transform, ModelSpec, write_model, P)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def seg_walls(s, u0, u1, v0, v1, h0, h1, sides="NESW", mat="wall"):
    """Walls in ~4m panels so renderers sort openings correctly."""
    if (u1 - u0) >= (v1 - v0):
        n = max(1, int((u1 - u0) / 4) + 1)
        for i in range(n):
            a, b = u0 + (u1 - u0) * i / n, u0 + (u1 - u0) * (i + 1) / n
            sd = "".join(c for c in sides if c in "NS" or (c == "W" and i == 0) or (c == "E" and i == n - 1))
            s.walls(a, b, v0, v1, h0, h1, mat=mat, sides=sd)
    else:
        n = max(1, int((v1 - v0) / 4) + 1)
        for i in range(n):
            a, b = v0 + (v1 - v0) * i / n, v0 + (v1 - v0) * (i + 1) / n
            sd = "".join(c for c in sides if c in "EW" or (c == "S" and i == 0) or (c == "N" and i == n - 1))
            s.walls(u0, u1, a, b, h0, h1, mat=mat, sides=sd)



install_panelization(Builder, [True, 1.7])  # stage 5: panelized walls (painter-sort)

def proud_windows(s, centre=(0, 0)):
    """Stage 5: openings as shallow proud boxes offset outward; flat polys
    were diagonal-clipped by centroid-sorted (painter) renderers."""
    orig = s.win
    def win(seg, t, w, h0, h1, kind="rect", mat="accent"):
        if kind not in ("rect", "door", "gothic", "arch"):
            return orig(seg, t, w, h0, h1, kind, mat)
        cu = seg[0][0] + (seg[1][0] - seg[0][0]) * t
        cv = seg[0][1] + (seg[1][1] - seg[0][1]) * t
        du, dv = seg[1][0] - seg[0][0], seg[1][1] - seg[0][1]
        L = math.hypot(du, dv) or 1; tu, tv = du / L, dv / L
        nu, nv = tv, -tu
        if (cu - centre[0]) * nu + (cv - centre[1]) * nv < 0: nu, nv = -nu, -nv
        def bx(half_w, off, half_d, a, b, m):
            pts = [(cu + nu * (off + sn * half_d) + tu * st * half_w,
                    cv + nv * (off + sn * half_d) + tv * st * half_w)
                   for sn in (-1, 1) for st in (-1, 1)]
            c = [(pts[0], a), (pts[1], a), (pts[3], a), (pts[2], a),
                 (pts[0], b), (pts[1], b), (pts[3], b), (pts[2], b)]
            for f in ((3, 2, 6, 7), (1, 0, 4, 5), (2, 0, 4, 6), (1, 3, 7, 5), (7, 6, 5, 4)):
                s.B.g.quad(m, *[P(s.T(*c[i][0]), c[i][1]) for i in f])
        def tri(half, off, hb, hh, m):
            a = (cu - tu*half + nu*off, cv - tv*half + nv*off)
            b = (cu + tu*half + nu*off, cv + tv*half + nv*off)
            cc = (cu + nu*off, cv + nv*off)
            s.B.g.triangle(m, P(s.T(*a), hb), P(s.T(*b), hb), P(s.T(*cc), hh))
        if kind in ("gothic", "arch"):
            spring = h1 - w * (0.55 if kind == "gothic" else 0.5)
            bx(w/2 + 0.14, 0.03, 0.09, h0 - 0.07, spring + 0.07, "trim")
            bx(w/2, 0.09, 0.09, h0, spring, mat)
            bx(0.035, 0.17, 0.03, h0, spring + w*0.25, "trim")
            tri(w/2 + 0.14, 0.12, spring + 0.07, h1 + 0.12, "trim")
            tri(w/2, 0.18, spring, h1, mat)
            return
        bx(w/2 + 0.09, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")
        bx(w/2, 0.09, 0.09, h0, h1, mat)
        bx(0.035, 0.17, 0.03, h0, h1, "trim")
        if kind == "rect":
            bx(w/2, 0.17, 0.03, (h0+h1)/2 - 0.035, (h0+h1)/2 + 0.035, "trim")
    s.win = win

def lathe(s, u, v, prof, mat="roof", seg=16):
    """Lathed dome profile [(radius, height), ...] (stage 5)."""
    cx, cy = s.T(u, v)
    for (r0, h0), (r1, h1) in zip(prof, prof[1:]):
        s.B.g.cylinder(mat, [cx, h0, -cy], r0, h1 - h0, segments=seg, radius_top=r1)

def cross(s, u, v, h0, h1, three=False):
    s.box(u-0.07, u+0.07, v-0.07, v+0.07, h0, h1, "trim")
    s.box(u-0.42, u+0.42, v-0.06, v+0.06, h1-0.55, h1-0.4, "trim")
    if three:
        s.box(u-0.28, u+0.28, v-0.06, v+0.06, h1-0.22, h1-0.1, "trim")
        s.box(u-0.3, u+0.3, v-0.06, v+0.06, h0+0.18, h0+0.3, "trim")

def quad_uv(s, pts, mat):
    s.B.g.quad(mat, *[P(s.T(u, v), h) for u, v, h in pts])

def tri_uv(s, pts, mat):
    s.B.g.triangle(mat, *[P(s.T(u, v), h) for u, v, h in pts])

def build():
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(0, 0))
    # Stage 5: flat-roofed stepped tiers (117x56 ft lower, 91x56 ft upper
    # centrally placed) with parapet/cornice, five recessed bays both
    # floors, spandrels, symmetrical entry stairs. No pitched planes.
    seg_walls(s, -17.85, 17.85, -8.55, 8.55, 0, 6.6)              # lower tier
    s.box(-18.1, 18.1, -8.8, 8.8, 6.6, 6.85, 'accent')            # flat roof slab
    seg_walls(s, -13.87, 13.87, -8.55, 8.55, 6.6, 10.4)           # upper tier
    s.box(-14.12, 14.12, -8.8, 8.8, 10.4, 10.65, 'accent')        # flat asphalt roof
    s.band(-13.87, 13.87, -8.55, 8.55, 9.85, 10.4, mat='trim', off=0.14)  # frieze/cornice
    s.band(-17.85, 17.85, -8.55, 8.55, 6.05, 6.6, mat='trim', off=0.14)
    # Five recessed vertical bays both floors, piers + spandrels between.
    for (a, b, vv) in ((-13.87, 13.87, 8.55), (13.87, -13.87, -8.55)):
        seg = ((a, vv), (b, vv))
        for i in range(5):
            t = 0.12 + i * 0.19
            s.win(seg, t, 2.0, 1.9, 5.9)                          # lower bay
            s.win(seg, t, 2.0, 7.0, 9.75)                         # upper bay
            u = a + (b - a) * t
            s.box(u-1.15, u+1.15, vv-0.1, vv+0.1, 5.95, 6.6, "trim")  # spandrel
        for i in range(6):                                         # piers
            u = a + (b - a) * (0.025 + i * 0.19)
            s.box(u-0.28, u+0.28, vv-0.12, vv+0.12, 0.6, 10.4, "trim")
    for seg in (((17.85,-8.55),(17.85,8.55)), ((-17.85,8.55),(-17.85,-8.55))):
        for t in (0.22, 0.5, 0.78):
            s.win(seg, t, 1.6, 1.9, 5.9)
            s.win(seg, t, 1.4, -0.0, 1.1)                         # basement light
    for seg in (((13.87,-8.55),(13.87,8.55)), ((-13.87,8.55),(-13.87,-8.55))):
        for t in (0.25, 0.5, 0.75):
            s.win(seg, t, 1.6, 7.0, 9.75)
    # Central entry, lettering plaque band, symmetrical stairs + cheeks.
    s.win(((-17.85,8.55),(17.85,8.55)), 0.5, 2.2, 1.2, 4.4, 'door')
    s.box(-3.4, 3.4, 8.55, 8.78, 4.7, 5.35, "trim")               # lettering frieze
    s.steps(((-17.85,8.55),(17.85,8.55)), 0.5, w=5.2, top=1.2, n=5)
    for u in (-2.85, 2.85):
        s.box(u-0.25, u+0.25, 8.55, 11.3, 0, 1.35, "trim")        # stair cheeks
    s.band(-17.85, 17.85, -8.55, 8.55, 0, 0.6, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 9.6.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint wrong-shape"}))
