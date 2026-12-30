#!/usr/bin/env python3
"""MANUAL bespoke model: Alpine Apartments (98001299), Anaconda.

Hand-sculpted from nomination Section 7 + Photos PDF pp.1,3 viewed
(cache-first, no NPS fetch), NOT the generic generator. No photo textures.
Evidence: 1915 three stories on raised basement, I-shaped plan (rectangle
flanked by wings), red brick, flat asphalt roof, symmetrical fenestration,
paired one-light casements with square fixed transoms (basement paired
without transoms), stepped parapet on flanking wings, central recessed
entry (wood door, 3-light transom, long sidelights, concrete steps;
basement pair of ten-panel doors below), brick belt courses basement/1st
and 3rd/roofline, header-brick sills/surrounds. Front (east): wings one
pair per level, return walls three singles per story, recessed main wall
five sets upper two stories + single at extreme ends. North/south similar:
seven pairs per story, iron fire escape near center parapet-to-main-level,
vertical header courses at wall ends. Rear (west): elaborate frame porch
walkways each story, central manual elevator, brick platform concealing
basement, shed addition, frame+brick+CMU additions at south wing (photo
p.3 foreground CMU block).
Frame: ML footprint east/north edges give rotated rectangle 30.6 (front,
NNE) x 21.7m; local U=east depth (front wings U=0, rear U=-21.7),
V=north along front [-15.3,15.3], origin front-center.
FLAG: ML polygon SW blob (U to -24.4, V to -20.8) merges rear additions;
I-plan regularized inside east/north edges, additions simplified at rear.
Height: basement+3 stories parapet 10.7m, stepped wing parapet 11.7m by
photo (Overture ML 5.69m unusable, stories-vs-height conflict).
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
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'59346680-9b91-4419-9399-f2d9ecd59ae2','version':4,
  'outline':[[-112.955017,46.129148],[-112.955005,46.129197],[-112.954775,46.12917],[-112.95471,46.129443],[-112.954988,46.129475],[-112.955036,46.129273],[-112.95507,46.129277],[-112.955099,46.129157],[-112.955017,46.129148]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder

ROOT = _REPO
REF, GERS = "98001299", "59346680-9b91-4419-9399-f2d9ecd59ae2"
O = (11.77, -0.73); D = (0.986, -0.164); F = (0.164, 0.986)  # east, north
PARAPET = 10.7
LEVELS = [(0.35, 1.55), (2.15, 4.15), (5.25, 7.25), (8.35, 10.05)]  # bsmt,1,2,3

def pt(u, v): return [O[0] + D[0] * u + F[0] * v, O[1] + D[1] * u + F[1] * v]

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    def seg(u0, v0, u1, v1): return pt(u0, v0), pt(u1, v1)
    def box(u0, u1, v0, v1, h0, h1, mat="wall", top=False):
        ref = pt((u0 + u1) / 2, (v0 + v1) / 2)
        for a, b in [seg(u0, v0, u1, v0), seg(u1, v0, u1, v1),
                     seg(u1, v1, u0, v1), seg(u0, v1, u0, v0)]:
            B.wall(a, b, h1, mat, h0, 0.0, ref)
        if top:
            g.quad(mat, P(pt(u0, v0), h1), P(pt(u1, v0), h1),
                   P(pt(u1, v1), h1), P(pt(u0, v1), h1), u=4, v=4)
        return ref
    def win_at(u, v, du, dv, w, h0, h1, ref, pair=True):
        a, b = seg(u - du * 4, v - dv * 4, u + du * 4, v + dv * 4)
        B.window(a, b, 0.5, w, h0, h1, mullions=1 if pair else 0,
                 transom=(h0 > 1.0), ref=ref)
    def belt(u0, v0, u1, v1, ref):
        a, b = seg(u0, v0, u1, v1)
        B.strip(a, b, 1.72, 1.95, "trim", 0.09, ref)    # basement/1st belt
        B.strip(a, b, 10.18, 10.42, "trim", 0.09, ref)  # 3rd/roofline belt
        B.strip(a, b, PARAPET - 0.18, PARAPET, "trim", 0.07, ref)

    # I-plan volumes: wings V[9.5,15.3]/[-15.3,-9.5] U[-21.7,0];
    # recessed center U[-21.7,-3.4] V[-9.5,9.5]
    refN = box(-21.7, 0, 9.5, 15.3, 0, PARAPET)
    refS = box(-21.7, 0, -15.3, -9.5, 0, PARAPET)
    refC = box(-21.7, -3.4, -9.5, 9.5, 0, PARAPET)
    for (u0, v0, u1, v1, ref) in [
            (0, 9.5, 0, 15.3, refN), (0, -15.3, 0, -9.5, refS),
            (-3.4, -9.5, -3.4, 9.5, refC), (-21.7, 15.3, 0, 15.3, refN),
            (-21.7, -15.3, 0, -15.3, refS)]:
        belt(u0, v0, u1, v1, ref)
    # flat roof slabs
    for (u0, u1, v0, v1) in [(-21.7, 0, 9.5, 15.3), (-21.7, 0, -15.3, -9.5),
                             (-21.7, -3.4, -9.5, 9.5)]:
        g.quad("roof", P(pt(u0, v0), PARAPET - 0.3), P(pt(u1, v0), PARAPET - 0.3),
               P(pt(u1, v1), PARAPET - 0.3), P(pt(u0, v1), PARAPET - 0.3), u=4, v=4)
    # stepped parapet on wing fronts + outer corners (photo p.1)
    for vc, ref in ((12.4, refN), (-12.4, refS)):
        for i, (wdt, hh) in enumerate([(5.8, 11.15), (3.9, 11.55), (2.0, 11.9)]):
            a, b = seg(0, vc - wdt / 2, 0, vc + wdt / 2)
            B.strip(a, b, PARAPET, hh, "wall", 0.02, ref)
            B.strip(a, b, hh - 0.14, hh, "trim", 0.06, ref)
    # chimney on center roof (photo p.1)
    c = pt(-12, 4)
    g.box("wall", [c[0], PARAPET + 0.7, -c[1]], [0.9, 1.9, 0.9],
          yaw=math.atan2(-D[1], D[0]))

    # front wings: one pair per level; returns: three singles per story
    for vc, ref in ((12.4, refN), (-12.4, refS)):
        for h0, h1 in LEVELS:
            win_at(0, vc, 0, 1, 1.35, h0, h1, ref)
    for v, ref in ((9.5, refN), (-9.5, refS)):
        for u in (-2.75, -1.7, -0.65):
            for h0, h1 in LEVELS[1:]:
                win_at(u, v, 1, 0, 0.72, h0, h1, ref, pair=False)
    # recessed center wall: five sets upper two stories, singles at ends;
    # first level four sets flanking entry, basement pairs
    for v in (-6.4, -3.2, 0, 3.2, 6.4):
        for h0, h1 in LEVELS[2:]:
            win_at(-3.4, v, 0, 1, 1.3, h0, h1, refC)
    for v in (-8.6, 8.6):
        for h0, h1 in LEVELS[1:]:
            win_at(-3.4, v, 0, 1, 0.72, h0, h1, refC, pair=False)
    for v in (-6.4, -3.2, 3.2, 6.4):
        win_at(-3.4, v, 0, 1, 1.3, *LEVELS[1], refC)
        win_at(-3.4, v, 0, 1, 1.3, *LEVELS[0], refC)
    # central recessed entry + sidelights/transom, steps; basement doors
    a, b = seg(-3.4, -4, -3.4, 4)
    B.rect(a, b, 0.5, 2.5, 1.95, 4.55, "trim", 0.06, refC)
    B.door(a, b, 0.5, w=1.15, h0=2.0, h1=4.05, ref=refC)
    for t in (0.5 - 0.85 / 8, 0.5 + 0.85 / 8):
        B.rect(a, b, t, 0.42, 2.05, 4.0, "accent", 0.09, refC)  # sidelights
    B.rect(a, b, 0.5, 1.15, 4.12, 4.48, "accent", 0.09, refC)   # 3-light transom
    B.steps(a, b, 0.5, w=2.4, top=2.0, nsteps=6, ref=refC)
    B.door(a, b, 0.5, w=1.6, h0=0.15, h1=1.75, ref=refC)        # basement pair

    # north/south elevations: seven pairs per story + fire escape center
    for v, ref in ((15.3, refN), (-15.3, refS)):
        for i in range(7):
            u = -19.6 + i * 2.95
            for h0, h1 in LEVELS:
                win_at(u, v, 1, 0, 1.3, h0, h1, ref)
        for u in (-21.2, -0.5):  # vertical header courses at ends
            a, b = seg(u - 2, v, u + 2, v)
            B.rect(a, b, 0.5, 0.34, 0.2, PARAPET - 0.3, "trim", 0.05, ref)
        # iron fire escape: platforms + zigzag stairs, parapet to main level
        sgn = 1 if v > 0 else -1
        for lvl, h in enumerate((4.3, 7.4, 10.45)):
            c = pt(-10.8, v + sgn * 0.75)
            g.box("accent", [c[0], h, -c[1]], [4.6, 0.12, 1.5],
                  yaw=math.atan2(-D[1], D[0]))
            c = pt(-10.8, v + sgn * 1.45)
            g.box("accent", [c[0], h + 0.55, -c[1]], [4.6, 0.07, 0.07],
                  yaw=math.atan2(-D[1], D[0]))
            if lvl < 2:
                for k in range(6):
                    c = pt(-12.6 + k * 0.72, v + sgn * 0.75)
                    g.box("accent", [c[0], h + 0.28 + k * 0.5, -c[1]],
                          [0.75, 0.09, 1.3], yaw=math.atan2(-D[1], D[0]))

    # rear west: frame porch walkways each story + posts, elevator center,
    # brick platform, unit doors/windows opening onto porch
    box(-23.0, -21.7, -9.5, 9.5, 0, 1.7, "wall", top=True)  # brick platform
    for h in (2.05, 5.15, 8.25):  # walkway decks at floor levels
        c = pt(-22.55, 0)
        g.box("trim", [c[0], h, -c[1]], [1.7, 0.16, 19.0], yaw=math.atan2(-D[1], D[0]))
        c = pt(-23.35, 0)
        g.box("trim", [c[0], h + 0.55, -c[1]], [0.08, 0.08, 19.0],
              yaw=math.atan2(-D[1], D[0]))
    for v in range(-9, 10, 3):
        c = pt(-23.3, v)
        g.box("trim", [c[0], 4.8, -c[1]], [0.16, 9.6, 0.16], yaw=math.atan2(-D[1], D[0]))
    for v in (-7.5, -4.5, 4.5, 7.5):
        for h0, h1 in LEVELS[1:]:
            win_at(-21.7, v, 0, 1, 1.3, h0, h1, refC)
            win_at(-21.7, v + (1.4 if v < 0 else -1.4), 0, 1, 0.85,
                   h0 - 0.15, h1 - 0.25, refC, pair=False)  # unit door (dark)
    refE = box(-24.3, -21.7, -1.3, 1.3, 0, 11.3, "roof", top=True)  # elevator
    a, b = seg(-24.3, -1.3, -24.3, 1.3)
    B.window(a, b, 0.5, 1.0, 8.6, 10.2, ref=refE)
    # south-wing rear additions (simplified): frame 3-story, brick 1.5,
    # CMU gable block (photo p.3 foreground)
    box(-24.6, -21.7, -15.3, -10.5, 0, 9.6, "trim", top=True)
    box(-25.4, -24.6, -14.6, -11.2, 0, 4.6, "wall", top=True)
    refG = box(-27.2, -25.4, -14.2, -11.6, 0, 3.1, "roof")
    g.quad("roof", P(pt(-27.3, -14.3), 3.1), P(pt(-27.3, -11.5), 3.1),
           P(pt(-26.3, -11.5), 4.35), P(pt(-26.3, -14.3), 4.35), u=2, v=1)
    g.quad("roof", P(pt(-25.3, -11.5), 3.1), P(pt(-25.3, -14.3), 3.1),
           P(pt(-26.3, -14.3), 4.35), P(pt(-26.3, -11.5), 4.35), u=2, v=1)
    a, b = seg(-24.6, -10.5, -21.7, -10.5)
    B.rect(a, b, 0.5, 2.2, 0.1, 2.5, "accent", 0.08, refS)  # garage door
    return B

def main():
    B = build()
    bm.facade_texture = plain_texture("brick")
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": REF, "name": "Alpine Apartments", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.58, 0.31, 0.24, 1],   # red brick
             "roofColor": [0.36, 0.34, 0.33, 1],   # asphalt flat roof
             "accentColor": [0.15, 0.18, 0.21, 1],
             "eaveHeightM": PARAPET, "totalHeightM": 11.9,
             "heightNote": "Manual model from nomination S7+photos; raised basement+3 stories parapet 10.7m, stepped wing parapet 11.9m by photo (Overture ML height 5.69m unusable); I-plan regularized in ML east/north edges, SW merged blob flagged."}
    print(bm.write_gltf(model, B.g, b""))

if __name__ == "__main__":
    main()
