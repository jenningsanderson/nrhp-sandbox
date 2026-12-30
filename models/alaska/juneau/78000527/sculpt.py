#!/usr/bin/env python3
"""Alaska Steam Laundry, Juneau (78000527). Evidence: Section 7 + Photos
p.1. Modified Victorian two-story building (1901-02), 39 ft front x 60 ft
long, 32 ft to roof line, semi-circular tower jutting from left-hand corner
second story with conical roof a story higher and 6 ft flagpole, plate-glass
storefront, nine large upper front windows, horizontal shiplap, 24 scrolled
beams overhanging lower roof, parquet shingle front roof. Footprint depth is
merged with neighbors, flagged too-big. Origin = anchor.Stage 5 fix: tower juts from second story only with corbelled base; 17 windows/side, 12 rear, 9 upper front incl. tower; parquet-shingle front slope; proud openings, wall baseColorFactor. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "78000527"; NAME = 'Alaska Steam Laundry'
GERS = "4905cf44-c33d-4ab3-9f01-5ae93b2b6d7e"
ANG = 40; EAVE = 9.8; TOTAL = 14.2
WALL = [0.74, 0.68, 0.6, 1]; ROOF = [0.38, 0.34, 0.3, 1]; ACCENT = [0.2, 0.22, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-134.40528554, 58.299916640000006)
WKB = "01030000000100000006000000d90f0c7bf5cc60c0aed0ac1166264d40c939b187f6cc60c095264ae768264d40b0a3bb35facc60c0f1b73d4162264d4021d56652f9cc60c0107bfc3960264d4039a407f4f8cc60c081a66fe360264d40d90f0c7bf5cc60c0aed0ac1166264d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '4905cf44-c33d-4ab3-9f01-5ae93b2b6d7e', 'version': 1, 'outline': [[-134.4049659, 58.2999899], [-134.405094, 58.3000764], [-134.4055432, 58.2998735], [-134.4054348, 58.2998116], [-134.4053898, 58.2998318], [-134.4049659, 58.2999899]]},
]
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
        if kind not in ("rect", "door", "gothic"):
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
        if kind == "gothic":
            bx(w / 2 + 0.14, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")
            bx(w / 2, 0.09, 0.09, h0, h1 - w * 0.5, mat)
            bx(0.035, 0.17, 0.03, h0, h1 - w * 0.35, "trim")
            bx(w / 2, 0.17, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
            for half, off, hh, m in ((w/2+0.14, 0.12, h1+0.07, "trim"), (w/2, 0.18, h1, mat)):
                a = (cu - tu*half + nu*off, cv - tv*half + nv*off)
                b = (cu + tu*half + nu*off, cv + tv*half + nv*off)
                cc = (cu + nu*off, cv + nv*off)
                s.B.g.triangle(m, P(s.T(*a), h1 - w*0.5), P(s.T(*b), h1 - w*0.5), P(s.T(*cc), hh))
            return
        bx(w / 2 + 0.09, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")  # surround
        bx(w / 2, 0.09, 0.09, h0, h1, mat)                          # sash/leaf
        bx(0.035, 0.17, 0.03, h0, h1, "trim")                       # mullion/stile
        if kind == "rect":
            bx(w / 2, 0.17, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
    s.win = win


def build():
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(-5, 0))
    # Documented 39 ft front x 60 ft long (12.0x18.3 m) at the front (-u)
    # end of merged footprint u[-14.6,19.9]; remainder not modelled.
    seg_walls(s, -14.4, 3.9, -5.8, 6.2, 0, 8.6)
    # Front parquet-shingle roof slope above the upper windows, flat roof
    # behind, parapet sides - not a full shed slope.
    s.roof_shed_v(-14.4, 3.9, 4.0, 6.2, 9.8, 8.6, over=0.3)
    s.box(-14.6, 4.1, -6.0, 4.2, 8.6, 9.0, "roof")
    s.seg((-14.4, 6.2), (3.9, 6.2), 8.6, 9.8, mat="wall", off=0.02)  # side parapets
    s.seg((3.9, -5.8), (-14.4, -5.8), 8.6, 9.8, mat="wall", off=0.02)
    s.seg((3.9, 6.2), (3.9, -5.8), 8.6, 9.8, mat="wall", off=0.02)  # rear parapet
    for i in range(9):                                            # parquet shingle courses
        vv = 4.15 + i * 0.24; hh = 9.72 - i * 0.13
        s.box(-14.5, 4.0, vv, vv + 0.1, hh, hh + 0.09, "accent")
    # Stage 5: semi-circular tower JUTS FROM THE SECOND STORY at the left
    # front corner (corbelled base at storefront-cornice level), conical
    # roof rising 8 ft above the 32 ft roof line, 6 ft flagpole.
    _tx, _ty = s.T(-14.4, 6.2)
    s.B.g.cylinder("trim", [_tx, 4.35, -_ty], 1.15, 0.75, segments=14, radius_top=2.05)
    s.cyl(-14.4, 6.2, 2.05, 5.0, 10.3, mat="wall", seg=16)        # tower, 2nd storey up
    s.cone(-14.4, 6.2, 2.3, 10.3, 12.25, mat="roof", seg=16)      # steep conical roof
    for a in (95, 120, 145, 170):                           # corbel brackets under jut
        u = -14.4 + 1.55 * math.cos(math.radians(a)); v = 6.2 + 1.55 * math.sin(math.radians(a))
        s.box(u - 0.11, u + 0.11, v - 0.11, v + 0.11, 3.85, 4.5, "trim")
    front = ((-14.4, 6.2), (-14.4, -5.8))                         # S. Franklin storefront
    for tt in (0.34, 0.56, 0.78, 0.94):
        s.win(front, tt, 1.9, 0.4, 3.3)                           # plate glass
    s.win(front, 0.14, 1.5, 0.2, 3.3, "door")
    # Nine large upper front windows INCLUDING tower: 6 on front + 3 tower.
    for tt in (0.22, 0.36, 0.50, 0.64, 0.78, 0.92):
        s.win(front, tt, 1.05, 5.4, 8.3)
    for a in (100, 135, 170):                                     # tower windows (3 of the nine)
        u = -14.4 + 2.08 * math.cos(math.radians(a)); v = 6.2 + 2.08 * math.sin(math.radians(a))
        s.box(u - 0.38, u + 0.38, v - 0.38, v + 0.38, 5.7, 8.1, "accent")
        s.box(u - 0.45, u + 0.45, v - 0.45, v + 0.45, 8.1, 8.28, "trim")
    # Seventeen windows on EACH side elevation (9 upper + 8 lower), 12 rear.
    for seg in (((-14.4, 6.2), (3.9, 6.2)), ((3.9, -5.8), (-14.4, -5.8))):
        for i in range(9):
            s.win(seg, 0.07 + i * 0.1075, 0.95, 5.4, 8.0)
        for i in range(8):
            s.win(seg, 0.10 + i * 0.115, 0.95, 1.3, 3.9)
    back = ((3.9, 6.2), (3.9, -5.8))
    for f in (1.3, 5.4):
        for i in range(6):
            s.win(back, 0.10 + i * 0.16, 0.95, f, f + 2.4)
    # Twenty-four scrolled beams overhanging lower roof at tower + front.
    s.brackets(((-14.75, 6.2), (-14.75, -5.8)), 9.55, n=12)
    s.brackets(((-14.4, 6.55), (3.9, 6.55)), 9.55, n=12)
    s.band(-14.4, 3.9, -5.8, 6.2, 4.55, 4.95, mat="trim", off=0.12)  # storefront cornice
    s.cyl(-14.4, 6.2, 0.05, 12.25, TOTAL, mat="trim", seg=6)      # 6 ft flagpole
    s.band(-14.4, 3.9, -5.8, 6.2, 0, 0.7, mat="accent", off=0.06)
    s.chimney(1.5, -2.0, 8.9, 10.6, 0.7, mat="accent")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 '32ft to roof line = 9.8m; tower cone top 12.25m (8ft above), 6ft flagpole top 14.2m (Section 7).')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint too-big"}))
