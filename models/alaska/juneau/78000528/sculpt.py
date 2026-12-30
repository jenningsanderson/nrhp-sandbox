#!/usr/bin/env python3
"""Holy Trinity Church, Juneau (78000528). Evidence: Section 7 + Photos
p.1. 30x60 ft shingle-finish frame church (1896), exceptionally high-pitched
cedar-shaked roof, no tower/steeple (simple crosses on front/rear naves),
graceful Gothic tall narrow leaded windows five on each side and a trio in
front, cut-stone basement, 1955-56 Parish Hall wing to the east at right
angle. Original church later burned/rebuilt; nomination form modelled.
Named footprint is the whole complex, flagged too-big. Origin = anchor.Stage 5 fix: hall fenestration/basement/link completed inside too-big footprint; entry hood clear of Gothic trio; proud Gothic openings, wall baseColorFactor (dark shingle). PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "78000528"; NAME = 'Holy Trinity Church'
GERS = "1120ada8-f147-492e-af7d-88b6aa1d3eb1"
ANG = 50; EAVE = 5.2; TOTAL = 11.4
WALL = [0.36, 0.29, 0.24, 1]; ROOF = [0.28, 0.25, 0.23, 1]; ACCENT = [0.16, 0.18, 0.22, 1]; TEXTURE = "clapboard"
ANCHOR = (-134.40706032, 58.30265876)
WKB = "0103000000010000000b0000002f01536107cd60c08573b279c1264d40bdb502f908cd60c010632d99be264d400800338408cd60c0cf31207bbd264d4084d95fd108cd60c04cf7dfefbc264d40eee64e5506cd60c0d2bfc9dbb6264d40756671b504cd60c02a8991cab9264d405a89d40f05cd60c0a61a07a8ba264d40c0ca468c03cd60c0873da363bd264d4065be28e605cd60c0de9ed623c3264d406d6fb72407cd60c09dfd37e5c0264d402f01536107cd60c08573b279c1264d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '1120ada8-f147-492e-af7d-88b6aa1d3eb1', 'version': 5, 'outline': [[-134.4071509, 58.3027794], [-134.4073453, 58.3026916], [-134.4072896, 58.3026575], [-134.4073264, 58.3026409], [-134.4070231, 58.3024554], [-134.4068248, 58.3025449], [-134.4068679, 58.3025713], [-134.4066831, 58.3026547], [-134.4069701, 58.3028302], [-134.407122, 58.3027617], [-134.4071509, 58.3027794]]},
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
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(-5, 5))
    # === stage 1: footprint lock + massing ===
    # Church 18.3x9.1m + parish hall wing inside footprint u[-15.8,17.9] v[-18.6,15.1].
    seg_walls(s, -14.5, 3.8, 1.0, 10.1, 0, EAVE)
    s.roof_gable(-14.5, 3.8, 1.0, 10.1, EAVE, TOTAL, axis="u", over=0.45)
    seg_walls(s, 3.8, 12.5, -5.5, 5.5, 0, 4.4, sides="NES")            # Parish Hall wing
    s.roof_gable(3.8, 12.5, -5.5, 5.5, 4.4, 7.4, axis="v", over=0.4)
    seg_walls(s, 3.8, 6.2, 5.5, 8.6, 0, 3.2, sides="NE")               # low link church->hall
    s.roof_gable(3.8, 6.2, 5.5, 8.6, 3.2, 4.6, axis="u", over=0.3)
    # === stage 2: openings/features ===
    for seg in (((-14.5, 1.0), (3.8, 1.0)), ((3.8, 10.1), (-14.5, 10.1))):
        for t in (0.14, 0.32, 0.50, 0.68, 0.86):
            s.win(seg, t, 1.0, 2.0, 5.0, "gothic")                # five Gothic windows/side
    front = ((-14.5, 1.0), (-14.5, 10.1))
    for t in (0.34, 0.50, 0.66):
        s.win(front, t, 0.95, 2.2, 5.6, "gothic")                 # front trio
    s.win(front, 0.5, 1.5, 0.2, 2.9, "door")
    for seg in (((3.8, -5.5), (12.5, -5.5)), ((12.5, 5.5), (3.8, 5.5))):
        for t in (0.18, 0.38, 0.58, 0.78, 0.92):
            s.win(seg, t, 1.1, 1.4, 3.6)
    s.win(((12.5, 5.5), (12.5, -5.5)), 0.5, 1.4, 0.2, 2.9, "door")
    for t in (0.22, 0.78):
        s.win(((12.5, 5.5), (12.5, -5.5)), t, 1.0, 1.4, 3.4)
    s.win(((6.2, 8.6), (3.8, 8.6)), 0.5, 1.0, 1.2, 2.7)          # link window
    # === stage 3: materials/refinement ===
    s.band(-14.5, 3.8, 1.0, 10.1, 0, 1.1, mat="accent", off=0.08) # cut-stone basement
    s.band(3.8, 12.5, -5.5, 5.5, 0, 0.9, mat="accent", off=0.07)  # hall basement
    for u in (-13.8, 3.1):                                        # nave crosses, no steeple
        s.box(u - 0.09, u + 0.09, 5.46, 5.64, TOTAL - 0.2, TOTAL + 1.0, "trim")
        s.box(u - 0.42, u + 0.42, 5.49, 5.61, TOTAL + 0.42, TOTAL + 0.6, "trim")
    # Entry hood lowered/narrowed so the front Gothic trio reads clear.
    s.box(-15.05, -14.5, 4.55, 6.55, 2.92, 3.08, "roof")
    for v in (4.7, 6.4):
        s.box(-15.0, -14.88, v - 0.06, v + 0.06, 0.5, 2.92, "trim")
    s.steps(((-14.5, 1.0), (-14.5, 10.1)), 0.5, w=2.2, top=0.5, n=3)
    s.chimney(9.0, 0.0, 6.2, 8.2, 0.65, mat="accent")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Steep cedar-shake roof: eave 5.2m, ridge 11.4m (Photo p.1). No Overture height.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint too-big"}))
