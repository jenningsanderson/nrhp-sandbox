#!/usr/bin/env python3
"""St. Michael's Cathedral, Sitka (66000165). Evidence: 'cathedral is 67 feet in facade by 96 feet 8 inches in depth... painted light blue-grey, with white trim' '40 foot belltower topped by a cupola with eight arched openings... needle-like dome and three-bar Orthodox cross'; 'green domes' 'octagonal dome, each side having a window'; cruciform plan with side chapels
Match: named cathedral point-in-footprint 464m2 cruciform outline; footprint merges nave/chapels/belltower. Origin = footprint anchor.Stage 5 fix: nave/chapels/apse, central dome and belltower rebuilt as separate masses: lathed hemispherical dome on octagonal windowed drum with onion cupola, tall 40 ft belltower shaft with octagonal cupola (8 arched openings), balustrade, lathed needle dome, clock face, three-bar crosses, tall arched chapel/nave windows, white cornice/pilasters, dark shingle nave roofs vs green domes; proud openings, panelized walls, wall baseColorFactor; wrong-shape and anchor unverified kept. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "66000165"; NAME = "St. Michael's Cathedral"
GERS = "412e05e4-8b6e-413f-ab0d-56932b875f25"
ANG = 28.1; EAVE = 7.5; TOTAL = 18.8
WALL = [0.62, 0.72, 0.78, 1]; ROOF = [0.25, 0.45, 0.35, 1]; ACCENT = [0.15, 0.2, 0.22, 1]; TEXTURE = "siding"
ANCHOR = (-135.33539876875, 57.050029125)
WKB = "010300000001000000110000006ec89aecbaea60c06a11f6926b864c4061cf8d9fbcea60c035d6598869864c4076a73b4fbcea60c071f4424b68864c40f0e599f2bcea60c066d6f78667864c40abff18dfbcea60c0e9fcca3967864c40631f09a0bdea60c07270445266864c4001518b1cbdea60c09133034b64864c40f02d5162bcea60c0cc03fd2a65864c401d8de843bcea60c0144031b264864c407cddd8a2bbea60c0611ff87365864c40ebb8d04bbbea60c0970ae01c64864c40fdb6cc8eb9ea60c0847f113466864c40c88965e9b9ea60c0304d6c9967864c402df64d50b9ea60c08331225168864c40f42d1801baea60c0115663096b864c402481069bbaea60c029b2d6506a864c406ec89aecbaea60c06a11f6926b864c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '412e05e4-8b6e-413f-ab0d-56932b875f25', 'version': 2, 'outline': [[-135.3353179, 57.0501579], [-135.3355253, 57.0500956], [-135.335487, 57.0500578], [-135.3355649, 57.0500344], [-135.3355556, 57.0500252], [-135.3356476, 57.0499976], [-135.3355849, 57.0499357], [-135.3354961, 57.0499624], [-135.3354816, 57.049948], [-135.3354048, 57.0499711], [-135.3353633, 57.0499302], [-135.3351511, 57.049994], [-135.3351943, 57.0500366], [-135.3351213, 57.0500585], [-135.3352056, 57.0501415], [-135.335279, 57.0501195], [-135.3353179, 57.0501579]]},
]
U0, U1, V0, V1 = -8.6, 11.3, -5.5, 5.4  # main block, footprint UV metres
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
    # Stage 5: nave/chapels, central dome and tall belltower as separate
    # masses inside the cruciform outline (was cones + short bulky tower).
    seg_walls(s, -8.6, 6.5, -5.4, 5.4, 0, 7.5)                    # nave
    s.roof_gable(-8.6, 6.5, -5.4, 5.4, 7.5, 10.2, axis='u', over=0.35, mat='accent')
    seg_walls(s, 0.5, 7.0, -10.4, 10.4, 0, 7.0)                   # chapel transept
    s.roof_gable(0.5, 7.0, -10.4, 10.4, 7.0, 9.8, axis='v', over=0.35, mat='accent')
    seg_walls(s, 6.5, 11.3, -4.0, 4.0, 0, 6.8)                    # apse end
    s.roof_hip(6.5, 11.3, -4.0, 4.0, 6.8, 9.2, 2.2, over=0.3, mat='accent')
    seg_walls(s, -14.9, -8.6, -3.9, 3.9, 0, 12.2)                 # 40 ft belltower shaft
    s.band(-14.9, -8.6, -3.9, 3.9, 11.7, 12.2, mat='trim', off=0.12)
    s.band(-8.6, 11.3, -5.4, 5.4, 7.0, 7.5, mat='trim', off=0.1)  # white cornice
    for u in (-8.6, 6.5):                                         # corner pilasters
        for v in (-5.4, 5.4):
            s.box(u-0.18, u+0.18, v-0.18, v+0.18, 0, 7.5, "trim")
    # Tall arched windows: two per chapel, one large per nave side.
    for seg in (((0.5,10.4),(7.0,10.4)), ((7.0,-10.4),(0.5,-10.4))):
        for t in (0.3, 0.7): s.win(seg, t, 1.3, 1.6, 5.6, 'arch')
    s.win(((-8.6,5.4),(0.5,5.4)), 0.5, 1.4, 1.6, 5.8, 'arch')
    s.win(((0.5,-5.4),(-8.6,-5.4)), 0.5, 1.4, 1.6, 5.8, 'arch')
    s.win(((11.3,-4.0),(11.3,4.0)), 0.5, 1.4, 1.6, 5.4, 'arch')
    # Belltower: false windows upper shaft, clock, west double doors.
    for seg in (((-14.9,3.9),(-8.6,3.9)), ((-8.6,-3.9),(-14.9,-3.9))):
        for t in (0.3, 0.7): s.win(seg, t, 1.0, 8.2, 11.2, 'arch')
    s.win(((-14.9,-3.9),(-14.9,3.9)), 0.5, 1.7, 9.6, 11.3, 'disc', mat='trim')  # clock
    s.win(((-14.9,-3.9),(-14.9,3.9)), 0.5, 1.9, 0.1, 3.2, 'door')
    s.steps(((-14.9,-3.9),(-14.9,3.9)), 0.5, w=2.6, top=0.5, n=3)
    # Central octagonal drum, window per side, lathed dome + onion cupola.
    s.cyl(3.75, 0, 3.3, 9.4, 12.0, mat='wall', seg=8)
    for i in range(8):
        a1, a2 = math.radians(45*i), math.radians(45*(i+1))
        p = (3.75+3.05*math.cos(a1+0.39), 3.05*math.sin(a1+0.39))
        q = (3.75+3.05*math.cos(a2-0.39), 3.05*math.sin(a2-0.39))
        s.win((p, q), 0.5, 0.95, 10.0, 11.7, 'arch')
    lathe(s, 3.75, 0, [(3.5,12.0),(3.55,12.7),(3.15,13.6),(2.35,14.4),(1.25,15.0),(0.6,15.3)], seg=16)
    s.cyl(3.75, 0, 0.58, 15.3, 16.1, mat='wall', seg=8)
    lathe(s, 3.75, 0, [(0.62,16.1),(0.85,16.5),(0.7,17.0),(0.3,17.45),(0.05,17.7)], seg=12)
    cross(s, 3.75, 0, 17.6, 18.7, three=True)
    # Belltower cupola: 8 arched openings, balustrade, needle dome, cross.
    s.cyl(-11.75, 0, 2.5, 12.2, 12.45, mat='trim', seg=8)         # balustrade ring
    s.cyl(-11.75, 0, 2.15, 12.45, 14.1, mat='wall', seg=8)
    for i in range(8):
        a1, a2 = math.radians(45*i), math.radians(45*(i+1))
        p = (-11.75+1.98*math.cos(a1+0.39), 1.98*math.sin(a1+0.39))
        q = (-11.75+1.98*math.cos(a2-0.39), 1.98*math.sin(a2-0.39))
        s.win((p, q), 0.5, 0.8, 12.7, 13.9, 'arch')
    lathe(s, -11.75, 0, [(2.35,14.1),(2.0,14.9),(1.35,15.9),(0.65,16.9),(0.08,17.8)], seg=16)
    cross(s, -11.75, 0, 17.7, 18.8, three=True)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint wrong-shape"}))
