#!/usr/bin/env python3
"""Brooks Camp Boat House (10000071). Evidence: nomination Section 7 + current photos in Text PDF (Photos PDF not digitized, placeholder). Rectangular saddle-notch log cabin 21'6" x 16'6", rock-pier foundation, west door with small plank porch, two six-light windows west, three adjacent six-light windows on north and south walls, shallow gable, wood-shake roof over original green corrugated metal, dark brown logs. Footprint 71.6 m2 is about twice the documented cabin area, so the documented cabin is modelled centred in the footprint and footprintProblem=too-big is recorded. Now used as ranger station (OSM name).
Local frame u at 0 deg from east. Sculpt origin = footprint ring
vertex-mean anchor, never the NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures.
Stage 5 fix (2026-12-30): east double plywood boat doors added, horizontal
log-course banding; cabin not enlarged to fill oversize footprint.
PENDING RE-JUDGE."""
import math, sys
from pathlib import Path

REF = "10000071"; NAME = "Brooks Camp Boat House"
GERS = "a0f7dca2-6f83-4620-85a6-8eb0c131e13e"
ANG = 0; EAVE = 2.6; TOTAL = 3.9
WALL = [0.23, 0.15, 0.09, 1]; ROOF = [0.35, 0.28, 0.2, 1]
ACCENT = [0.12, 0.09, 0.06, 1]; TEXTURE = "clapboard"
ANCHOR = (-155.7785749, 58.556662975)
WKB = "010300000001000000050000000c40a374e97863c079dc01e841474d40cf21bab1ea7863c09d56c0f341474d4017ff2db7ea7863c03308628f3f474d40531d177ae97863c07acecc823f474d400c40a374e97863c079dc01e841474d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'a0f7dca2-6f83-4620-85a6-8eb0c131e13e', 'version': 1, 'outline': [[-155.778498, 58.5566988], [-155.7786492, 58.5567002], [-155.7786518, 58.5566272], [-155.7785006, 58.5566257], [-155.778498, 58.5566988]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Massing: documented 6.55 x 5.03 m log cabin centred in oversize footprint.
    s.walls(-3.3, 3.3, -2.5, 2.5, 0.15, EAVE)
    s.roof_gable(-3.3, 3.3, -2.5, 2.5, EAVE, TOTAL, axis="u", over=0.45)
    s.box(-4.3, -3.3, -0.9, 0.9, 0, 0.45, "trim")          # west plank porch deck
    # === stage 2: openings/features ===
    s.win(((-3.3, 2.5), (-3.3, -2.5)), 0.5, 0.95, 0.45, 2.35, "door")   # west door
    s.win(((-3.3, 2.5), (-3.3, -2.5)), 0.18, 0.8, 1.1, 2.1)
    s.win(((-3.3, 2.5), (-3.3, -2.5)), 0.82, 0.8, 1.1, 2.1)
    for t in (0.32, 0.5, 0.68):                            # three adjacent windows N+S
        s.win(((-3.3, 2.5), (3.3, 2.5)), t, 0.85, 1.05, 2.15)
        s.win(((3.3, -2.5), (-3.3, -2.5)), t, 0.85, 1.05, 2.15)
    # East gable: large double plywood boat-storage doors (Section 7), paired
    # plain-plywood (trim) leaves centred on the east end, accent centre seam.
    s.box(3.3, 3.4, -1.45, -0.04, 0.15, 2.35, "trim")
    s.box(3.3, 3.4, 0.04, 1.45, 0.15, 2.35, "trim")
    s.box(3.38, 3.44, -0.05, 0.05, 0.15, 2.35, "accent")
    s.box(3.3, 3.42, -1.55, 1.55, 2.35, 2.48, "accent")   # door header
    for v in (-1.2, 1.2):                                  # strap hinges
        s.box(3.4, 3.45, v - 0.3, v + 0.3, 0.55, 0.65, "accent")
        s.box(3.4, 3.45, v - 0.3, v + 0.3, 1.95, 2.05, "accent")
    s.rail(((-4.3, -0.9), (-4.3, 0.9)), 0.45, 1.25, n=7)  # porch railing (photo)
    s.steps(((-4.3, -0.9), (-4.3, 0.9)), 0.5, w=1.2, top=0.45, n=2)
    # === stage 3: materials/refinement ===
    s.band(-3.3, 3.3, -2.5, 2.5, 0, 0.22, mat="accent", off=0.05)  # rock piers approx.
    for i in range(7):  # saddle-notched log courses (banding, not clapboard)
        h = 0.48 + i * 0.3
        s.band(-3.3, 3.3, -2.5, 2.5, h, h + 0.07, mat="accent", off=0.03)
    s.box(-3.45, -3.28, -0.75, 0.75, 2.42, 2.58, "trim")   # door header / sign board
    s.chimney(-2.2, 0, 3.2, 4.35, 0.32, mat="accent")      # stove pipe (photo)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 2.6 m / total 3.9 m from nomination dimensions and photo proportion.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint too-big"}))
