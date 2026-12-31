#!/usr/bin/env python3
"""Ma'alaea General Store (13000795). Evidence read/seen: one-story vernacular store 1910, 38'-6" x 30'-8" main, west/rear additions, recessed entry, paired glazed storefronts with transoms, full-length shed lanai, corrugated-metal gable, vertical board siding, concrete knee wall; parapet removed 1984. Match: point-in-footprint ad11e5e7 (262 m2, 16.9x15.5 m) = store+additions; shrine candidate fdf2c6a8 rejected by name. Local frame u 20 deg along south front, v NW (mauka).
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "13000795"; NAME = "Ma'alaea General Store"
GERS = "ad11e5e7-92f6-4123-9a8b-98946de68835"
FOOTPRINTS=[
 {'gersId': 'ad11e5e7-92f6-4123-9a8b-98946de68835', 'version': 1, 'outline': [[-156.5115932, 20.7923471], [-156.5117452, 20.7922948], [-156.5116934, 20.7921632], [-156.5115414, 20.7922155], [-156.5115932, 20.7923471]]},
]
ANG = 20; EAVE = 3.4; TOTAL = 5.0
WALL = [0.92, 0.89, 0.82, 1]; ROOF = [0.52, 0.4, 0.33, 1]
ACCENT = [0.23, 0.16, 0.12, 1]; TEXTURE = "vertical-board"
ANCHOR = (-156.5116433, 20.792255150000003)
WKB = "0103000000010000000500000064dbb3f85e9063c098947142d7ca3440523c7837609063c076cafed4d3ca34408852d6ca5f9063c03f181d35cbca34409af1118c5e9063c061e28fa2ceca344064dbb3f85e9063c098947142d7ca3440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

# Panelize large wall planes (<=1.8 m): single-quad walls mis-sort in
# centroid/painter renderers, drawing blank triangular facets over
# openings (stage-4 judge defect).
install_panelization(Builder, [True, 1.8])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.6, shed_v_step=2.4)
    # Main store at documented 38'-6" x 30'-8" (11.7 x 9.4 m): u -3.5..8.2,
    # v -5.2..4.2, gable axis v. Front wall leaves a central recessed entry
    # bay: angled cheeks from the front plane back to paired doors at v=-4.0.
    s.walls(-3.5, 8.2, -5.2, 4.2, 0, EAVE, sides="NEW")
    s.seg((-3.5, -5.2), (1.2, -5.2), 0, EAVE)
    s.seg((3.5, -5.2), (8.2, -5.2), 0, EAVE)
    s.seg((1.2, -5.2), (1.7, -4.0), 0, EAVE)   # angled entry cheek
    s.seg((3.5, -5.2), (3.0, -4.0), 0, EAVE)   # angled entry cheek
    s.seg((1.7, -4.0), (3.0, -4.0), 0, EAVE)   # recessed entry back wall
    s.roof_gable(-3.5, 8.2, -5.2, 4.2, EAVE, TOTAL, axis="v", over=0.35, gable="wall")
    # West restaurant/kitchen addition: lower, plain shallow hip (no cross
    # gable), very dark west wall per Photo #003.
    s.walls(-8.2, -3.5, -5.2, 4.2, 0, 2.9, sides="NES")
    s.seg((-8.2, 4.2), (-8.2, -5.2), 0, 2.9, mat="accent")
    s.roof_hip(-8.2, -3.5, -5.2, 4.2, 2.9, 3.7, inset=2.0, over=0.3)
    # Rear (mauka) addition behind the main store.
    s.walls(-3.5, 8.2, 4.2, 7.6, 0, 2.7, sides="NEW")
    s.roof_shed_v(-3.5, 8.2, 4.1, 7.7, 3.0, 2.7, over=0.2)
    s.box(-8.2, 8.2, -7.7, -5.2, 0, 0.35, "trim")          # raised concrete lanai
    s.roof_shed_v(-8.4, 8.4, -7.9, -5.0, 2.55, 3.25, over=0.15)  # lanai shed, coarse panels
    # Paired glazed storefronts with paired transoms, two bays each side of
    # the recessed entry (five-bay front, bay centres 2.34 m apart). Thin
    # boxes keep the openings regular rectangles.
    for u in (-2.33, 0.02, 4.69, 7.03):
        s.box(u - 0.84, u + 0.84, -5.32, -5.13, 0.66, 3.04, "trim")
        for du in (-0.39, 0.39):
            s.box(u + du - 0.33, u + du + 0.33, -5.38, -5.17, 0.78, 2.52, "accent")
            s.box(u + du - 0.33, u + du + 0.33, -5.38, -5.17, 2.64, 2.96, "accent")
    # Paired entry doors on the recessed back wall, with transom.
    s.box(1.72, 2.98, -4.13, -3.95, 0.35, 2.98, "trim")
    for u0, u1 in ((1.78, 2.28), (2.42, 2.92)):
        s.box(u0, u1, -4.17, -3.99, 0.42, 2.52, "accent")
    s.box(1.78, 2.92, -4.17, -3.99, 2.62, 2.92, "accent")
    s.box(1.2, 3.5, -5.2, -4.0, 0.35, 0.44, "trim")       # recessed entry floor
    # West addition front: two windows flanking its door, no overlap.
    for u in (-7.35, -4.35):
        s.box(u - 0.55, u + 0.55, -5.34, -5.13, 0.85, 2.35, "accent")
    s.box(-6.35, -5.35, -5.34, -5.13, 0.35, 2.4, "accent")
    for v in (-3.0, -0.5, 2.0):                           # east wall, three sash
        s.box(8.1, 8.34, v - 0.55, v + 0.55, 1.0, 2.6, "accent")
    for v in (-2.5, 1.5):                                 # dark west wall windows
        s.box(-8.36, -8.14, v - 0.6, v + 0.6, 1.0, 2.4, "trim")
    for u in (0.5, 6.0):                                  # rear addition windows
        s.box(u - 0.55, u + 0.55, 7.5, 7.72, 1.0, 2.4, "accent")
    # Lanai posts with stepped diagonal knee braces; lattice at east end.
    for u in (-7.6, -4.6, -1.6, 1.4, 4.4, 7.4):
        s.column(u, -7.45, 0.35, 2.6, r=0.07, mat="accent")
        for i in range(3):
            s.box(u - 0.05, u + 0.05, -7.45 + i * 0.2, -7.25 + i * 0.2,
                  2.0 + i * 0.18, 2.18 + i * 0.18, "accent")
    for v in (-7.5, -7.1, -6.7, -6.3, -5.9, -5.5):
        s.box(8.02, 8.16, v, v + 0.08, 0.35, 2.55, "accent")
    s.box(8.02, 8.16, -7.6, -5.4, 2.42, 2.55, "accent")
    # Concrete knee wall (front segments stop at the entry recess), vents.
    s.box(-8.2, 1.2, -5.3, -5.13, 0, 0.74, "trim")
    s.box(3.5, 8.2, -5.3, -5.13, 0, 0.74, "trim")
    s.box(8.1, 8.28, -5.2, 4.2, 0, 0.74, "trim")
    s.box(-8.34, -8.16, -5.2, 4.2, 0, 0.74, "trim")
    for u in (-0.6, 5.4):
        s.box(u - 0.45, u + 0.45, -5.34, -5.16, 3.02, 3.32, "accent")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.4 m / gable ridge 5.0 m from Photo #001 proportion; no Overture height.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "PENDING-JUDGE; parapet/false front removed 1984 not modelled; footprint merges store+additions"}))
