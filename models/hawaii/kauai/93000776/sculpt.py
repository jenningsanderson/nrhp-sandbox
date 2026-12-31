#!/usr/bin/env python3
"""Kong Lung Store, Lighthouse Rd, Kilauea (93000776). Evidence read/seen:
nomination Section 7 + Photo p.1. Stone commercial building ca.1941,
117 x 67 ft (35.7 x 20.4 m); field stone up to lower gable, wood upper gable
with five ventilating jalousie windows at each end; corrugated fiberglass
roof; five-bay front, two end bays step forward, central three an inset
lanai with three stone piers supporting the roof; two screen doors; long
bay windows replacing picture windows on front, extra bay window on left
side; loft over right section. Match: nearest candidate 068714e5 rejected
(23.8 m long vs 117 ft); reassigned to 20dacb26, min-rect 35.2 m long,
matching 117 ft - see README. Local frame u at 60 deg from east (NE along
the 35 m front), v NW; front/lanai on SE long side (v<0). Sculpt origin =
footprint ring vertex-mean anchor. No arguments; writes candidate.gltf
beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "93000776"; NAME = "Kong Lung Store"
GERS = "20dacb26-d827-4290-9c80-2df18df6c989"
ANG = 60; EAVE = 3.6; TOTAL = 6.4
WALL = [0.40, 0.36, 0.31, 1]; ROOF = [0.72, 0.73, 0.70, 1]
ACCENT = [0.13, 0.17, 0.18, 1]; TEXTURE = "stone"
ANCHOR = (-159.40667340000002, 22.21216935714286)
WKB = "01030000000100000008000000f2cf0ce203ed63c0bd1704fb54363640c864ccb804ed63c053b538be513636403c00982104ed63c08fde15664636364049f6083503ed63c0ed2296de48363640d20ac2cb02ed63c0ba72ac414e363640accabe2b02ed63c0571e49ee5536364090018f5e03ed63c0b49e10f05a363640f2cf0ce203ed63c0bd1704fb54363640"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '20dacb26-d827-4290-9c80-2df18df6c989', 'version': 1, 'outline': [[-159.406724, 22.2122342], [-159.4068264, 22.2121848], [-159.4067543, 22.2120117], [-159.4066415, 22.2120494], [-159.4065913, 22.2121316], [-159.406515, 22.2122487], [-159.4066613, 22.2123251], [-159.406724, 22.2122342]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Massing: long stone store body; end bays step forward to the SE front
    # line (v=-9.6), central three bays inset as lanai (back wall v=-7.3).
    # Rear NW wall follows the footprint's straight NE portion; the irregular
    # SW footprint tail is a low rear lean-to, flagged in README.
    s.walls(-16.5, 15.7, -7.3, 7.6, 0, EAVE, sides="NEW")
    s.walls(-16.5, -9.7, -9.6, -7.3, 0, EAVE, sides="SEW")    # SW end bay steps forward
    s.walls(8.9, 15.7, -9.6, -7.3, 0, EAVE, sides="SEW")      # NE end bay steps forward
    s.box(-9.7, 8.9, -9.6, -7.3, 0, 0.3, "trim")              # lanai slab
    s.prism([(-18.6, 0.6), (-16.5, -0.9), (-16.5, 3.5), (-10.0, 9.5)],
            0, 2.7, mat="wall", cap="roof")                   # rear lean-to in footprint tail,
    # kept clear of the left-side bay window (stage-5 fix)
    s.roof_gable(-16.5, 15.7, -9.6, 7.6, EAVE, TOTAL, axis="u", over=0.45, gable="wall")
    # === stage 2: openings/features ===
    for u in (-6.2, -0.4, 5.4):                               # three stone lanai piers
        s.box(u - 0.28, u + 0.28, -9.85, -9.3, 0.3, EAVE, "wall")
    # Stage-5 fix (judge 285a1c70): every storefront head aligned at 2.85 m,
    # uniformly below the 3.05-3.45 m sign band; bay windows rebuilt as
    # white-framed (trim) projecting glass bays with mullions/transom,
    # replacing the solid accent slabs.
    lanai_wall = ((-9.7, -7.3), (8.9, -7.3))
    s.win(lanai_wall, 0.36, 1.3, 0.3, 2.85, "door")           # screen doors
    s.win(lanai_wall, 0.58, 1.3, 0.3, 2.85, "door")
    for t in (0.12, 0.80):                                    # storefront windows
        s.win(lanai_wall, t, 2.2, 0.52, 2.85)
    for cu in (-13.1, 12.3):                                  # long bay windows, end bays
        s.box(cu - 1.78, cu + 1.78, -10.32, -9.52, 0.28, 0.52, "trim")   # sill/base
        s.box(cu - 1.58, cu + 1.58, -10.24, -10.08, 0.52, 2.85, "accent")  # front glass
        for sgn in (-1, 1):                                   # side glass + corner posts
            s.box(cu + sgn * 1.58, cu + sgn * 1.72, -10.24, -9.6, 0.52, 2.85, "accent")
            s.box(cu + sgn * 1.64, cu + sgn * 1.80, -10.32, -10.16, 0.52, 2.85, "trim")
            s.box(cu + sgn * 1.64, cu + sgn * 1.80, -9.68, -9.52, 0.52, 2.85, "trim")
            s.box(cu + sgn * 1.66, cu + sgn * 1.76, -9.95, -9.86, 0.52, 2.85, "trim")
        for du in (-0.79, 0.0, 0.79):                         # front mullions
            s.box(cu + du - 0.045, cu + du + 0.045, -10.30, -10.20, 0.52, 2.85, "trim")
        s.box(cu - 1.72, cu + 1.72, -10.30, -10.20, 2.18, 2.27, "trim")  # transom rail
        s.box(cu - 1.82, cu + 1.82, -10.38, -9.48, 2.85, 3.02, "trim")   # head/cornice
    # Added bay window, left (SW) side: same white-framed glass construction,
    # projecting west from the u=-16.5 end wall, centred v=-3.2.
    s.box(-17.22, -16.42, -4.68, -1.72, 0.28, 0.52, "trim")
    s.box(-17.14, -16.98, -4.48, -1.92, 0.52, 2.85, "accent")
    for vc in (-4.55, -1.85):
        s.box(-17.14, -16.5, vc - 0.07, vc + 0.07, 0.52, 2.85, "accent")
        s.box(-17.22, -17.06, vc - 0.08, vc + 0.08, 0.52, 2.85, "trim")
        s.box(-16.66, -16.50, vc - 0.08, vc + 0.08, 0.52, 2.85, "trim")
    for cv in (-3.99, -3.2, -2.41):
        s.box(-17.20, -17.10, cv - 0.045, cv + 0.045, 0.52, 2.85, "trim")
    s.box(-17.20, -17.10, -4.62, -1.78, 2.18, 2.27, "trim")
    s.box(-17.28, -16.38, -4.72, -1.68, 2.85, 3.02, "trim")
    ne = ((15.7, -9.6), (15.7, 7.6))
    s.win(ne, 0.3, 1.1, 0.8, 2.85)
    s.win(ne, 0.62, 1.1, 0.3, 2.85, "door")
    back = ((15.7, 7.6), (-16.5, 7.6))
    for t in (0.15, 0.38, 0.62, 0.85):
        s.win(back, t, 1.1, 0.9, 2.85)
    # === stage 3: materials/refinement ===
    for u, sgn in ((-16.62, -1), (15.82, 1)):                  # wood upper gables:
        # dark wood-tone panel (accent; palette has no separate wood mat),
        # not cream trim (stage-5 fix). Panel stays inside the gable slope.
        s.box(u - 0.09, u + 0.09, -3.45, 1.45, EAVE + 0.45, TOTAL - 0.8, "accent")
        for i in range(5):                                    # five jalousie vents each end,
            v = -2.96 + i * 0.98                             # enlarged, white-framed
            s.box(u - 0.15, u + 0.15, v - 0.36, v + 0.36,
                  EAVE + 0.75, EAVE + 1.9, "trim")            # vent frame/backing
            for k in range(4):                                # jalousie slats
                h = EAVE + 0.88 + k * 0.26
                s.box(u - 0.19, u + 0.19, v - 0.30, v + 0.30, h, h + 0.11, "accent")
    s.band(-16.5, 15.7, -9.6, 7.6, 3.05, 3.45, mat="trim", off=0.07)  # sign band (photo)
    s.band(-16.5, 15.7, -9.6, 7.6, 0, 0.35, mat="trim", off=0.05)     # concrete slab edge
    for u in (-12.0, -4.0, 4.0, 12.0):                        # roof sheet seams / braces hint
        s.box(u - 0.07, u + 0.07, -1.2, -0.9, TOTAL - 0.12, TOTAL + 0.05, "trim")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.6 m / gable ridge 6.4 m from Photo p.1 proportion (cars as scale); no Overture height.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True,
                              "heldReason": "judge 3.40 HELD (bay-window slabs, depth short of 67 ft, cream gables); stage-5 fix applied, awaiting re-judge; reassigned from nearest candidate by 117 ft size convergence, footprint irregular"}))
