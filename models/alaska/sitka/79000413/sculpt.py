#!/usr/bin/env python3
"""Sitka Pioneers' Home, Sitka (79000413). Evidence: 'reinforced concrete with a tile roof... three story building plus a full basement'; 69,479 sq ft total 'Two additional two-story structures... stucco finished on solid concrete base' (manager residence, nurses building) Photo: white three-story block with dormered tile/mansard roof behind Prospector statue, regular windows
Match: named Sitka Pioneer Home point-in-footprint 1798m2 merged complex outline; main 3-story home modeled, ancillary structures flagged. Origin = footprint anchor.Stage 5 fix: main home rebuilt with central and end pavilions projecting from the front, cross-gable tile roofs over pavilions, stepped front massing, larger regular windows over three storeys plus basement windows, cornice, central entrance porch/steps; ancillary manager/nurses structures flagged separately in README (not modelled); proud openings, panelized walls, wall baseColorFactor; too-big kept. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "79000413"; NAME = "Sitka Pioneers' Home"
GERS = "20703ef7-4ec6-4e67-829f-d2269c6d440e"
ANG = 100.3; EAVE = 10.2; TOTAL = 13.9
WALL = [0.86, 0.84, 0.8, 1]; ROOF = [0.52, 0.36, 0.28, 1]; ACCENT = [0.18, 0.2, 0.22, 1]; TEXTURE = "concrete"
ANCHOR = (-135.33776113095237, 57.05002182857143)
WKB = "0103000000010000002b00000090d6bdbacfea60c0dd859cad72864c4078d90af5cfea60c007a9256772864c40086c184fceea60c04cf84ac56b864c404caebdaaceea60c01cea77616b864c404f609566ceea60c0e1eb6b5d6a864c4082093774ceea60c0d6b37b4d6a864c40343edd8aceea60c0d0807a336a864c40517cc6cfd0ea60c0f9cbdd9d6b864c404a5d328ed1ea60c05e914e136c864c403e5354a2d1ea60c0aba45f6c6b864c406b0e10ccd1ea60c0237fd5366a864c403ec681fcd1ea60c0e2f1a3d068864c40d39c610fd2ea60c05fb7634568864c40e9047e9ed0ea60c03624496b67864c407b9f4f89d0ea60c084937e0c67864c401e04d31fd0ea60c001b562c966864c406cb823f7cfea60c0369a12ff66864c40dac12dc4cfea60c0baeef7d566864c4057e31181cfea60c01fbaa0be65864c408179c894cfea60c0ae4676a565864c4037323443cfea60c00eb10b5064864c4084b872f6ceea60c0cd51ec0d63864c4096c73fd8ceea60c0a400513063864c4058b89b96ceea60c0c80a7e1b62864c40c30fcea7ceea60c0570d1d9661864c4049ced3caceea60c04ba71a6261864c406f6d97ecceea60c052989c7f60864c40ba2af5d1ceea60c07b8d131560864c403d372339cfea60c0ad4b32175d864c40073b6af1ceea60c0a1e52fe35c864c4076d14664ceea60c018d412865c864c403d5464becdea60c000080e1e5c864c40deef0687cdea60c001dafbf95b864c40b55cecacccea60c027cbff9a62864c406bb93313ccea60c026b15a4f63864c403003df7ecaea60c0cc03fd2a65864c4027a83c15cbea60c024e7696567864c407106da78cbea60c0596abddf68864c403ee4d29dccea60c045bf11386d864c40e1287975ceea60c0f4c1323674864c40191c25afceea60c0b3a492f073864c40a5695034cfea60c0a7b4595073864c4090d6bdbacfea60c0dd859cad72864c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '20703ef7-4ec6-4e67-829f-d2269c6d440e', 'version': 1, 'outline': [[-135.3378576, 57.0503747], [-135.3378854, 57.0503663], [-135.3376842, 57.0501639], [-135.3377279, 57.050152], [-135.3376954, 57.050121], [-135.3377019, 57.0501191], [-135.3377127, 57.050116], [-135.3379897, 57.0501592], [-135.3380805, 57.0501732], [-135.3380901, 57.0501533], [-135.33811, 57.0501164], [-135.3381331, 57.0500737], [-135.3381421, 57.0500571], [-135.3379662, 57.0500311], [-135.3379561, 57.0500198], [-135.3379058, 57.0500118], [-135.3378864, 57.0500182], [-135.3378621, 57.0500133], [-135.3378301, 57.04998], [-135.3378395, 57.049977], [-135.3378006, 57.0499363], [-135.337764, 57.0498979], [-135.3377496, 57.049902], [-135.3377183, 57.049869], [-135.3377265, 57.0498531], [-135.3377432, 57.0498469], [-135.3377593, 57.0498199], [-135.3377466, 57.0498072], [-135.3377958, 57.0497159], [-135.3377616, 57.0497097], [-135.3376943, 57.0496986], [-135.3376152, 57.0496862], [-135.3375888, 57.0496819], [-135.3374848, 57.0498842], [-135.3374115, 57.0499057], [-135.3372187, 57.0499624], [-135.3372904, 57.0500304], [-135.3373379, 57.0500755], [-135.3374776, 57.0502081], [-135.3377025, 57.0504215], [-135.33773, 57.0504132], [-135.3377935, 57.0503941], [-135.3378576, 57.0503747]]},
]
U0, U1, V0, V1 = -30, 30, -11, 11  # main block, footprint UV metres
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
    # Stage 5: main-home pavilion massing rebuilt from photo front -
    # central + end pavilions with cross-gables, larger regular windows,
    # basement; ancillary structures flagged in README, not modelled.
    seg_walls(s, -26, 26, -9, 9, -1.1, 1.2, mat="accent")         # basement
    seg_walls(s, -26, 26, -9, 9, 1.2, 10.2)                       # three storeys
    s.roof_gable(-26, 26, -9, 9, 10.2, 12.9, axis='u', over=0.45)  # tile roof
    for (a, b) in ((-26, -19), (19, 26)):                         # end pavilions
        seg_walls(s, a, b, 9, 10.4, 1.2, 10.6, sides="NEW")
        s.roof_gable(a, b, -9, 10.4, 10.6, 13.5, axis='v', over=0.4)
    seg_walls(s, -6, 6, 9, 10.8, 1.2, 10.8, sides="NEW")          # central pavilion
    s.roof_gable(-6, 6, -9, 10.8, 10.8, 13.9, axis='v', over=0.4)
    # Larger regular windows, three floors + basement, both long faces.
    for seg in (((-26,9),(26,9)), ((26,-9),(-26,-9))):
        for i in range(14):
            t = 0.04 + i * 0.071
            s.win(seg, t, 1.25, -0.7, 0.75)
            for (h0, h1) in ((2.0, 4.0), (5.2, 7.2), (8.3, 10.0)):
                s.win(seg, t, 1.3, h0, h1)
    for seg in (((-6,10.8),(6,10.8)), ((-26,10.4),(-19,10.4)), ((19,10.4),(26,10.4))):
        for t in (0.28, 0.72):
            for (h0, h1) in ((2.0, 4.0), (5.2, 7.2), (8.3, 10.3)):
                s.win(seg, t, 1.3, h0, h1)
    for seg in (((26,-9),(26,9)), ((-26,9),(-26,-9))):
        for t in (0.25, 0.5, 0.75):
            for (h0, h1) in ((2.0, 4.0), (5.2, 7.2), (8.3, 10.0)):
                s.win(seg, t, 1.25, h0, h1)
    s.band(-26, 26, -9, 9, 9.75, 10.2, mat='trim', off=0.14)       # cornice
    s.band(-6, 6, 9, 10.8, 10.35, 10.8, mat='trim', off=0.14)
    # Central entrance porch + steps.
    s.box(-3.2, 3.2, 10.8, 13.0, 0, 0.5, "accent")
    for u in (-2.8, 2.8):
        s.column(u, 12.6, 0.5, 4.3, r=0.17)
    s.box(-3.5, 3.5, 10.7, 13.3, 4.3, 4.6, "trim")
    s.pyramid(0, 12.0, 3.8, 1.6, 4.6, 5.8, mat='roof')
    s.win(((-6,10.8),(6,10.8)), 0.5, 2.1, 0.5, 3.9, 'door')
    s.steps(((-3.2,13.0),(3.2,13.0)), 0.5, w=3.6, top=0.5, n=3)
    for u in (-15, -10, 10, 15):                                  # roof dormers
        s.dormer(u, 7.4, 'N', 10.7, w=1.5, h=1.5)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 12.2.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint too-big"}))
