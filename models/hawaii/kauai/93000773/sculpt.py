#!/usr/bin/env python3
"""Camp Sloggett lodge, Kokee (93000773). Evidence read/seen: nomination
Section 7 + Photos pp.1-2. Single-story board-and-batten lodge (1921),
corrugated-metal hip roof, kitchen wing, bathroom projecting beyond main
wall, covered porch along entire length facing forest, X-pattern balustrade,
center steps, four square porch posts, shuttered windows, green walls with
white balcony/shutters/frames. Complex: only the matched lodge is modelled;
enclosed fire pit (Photo p.2), caretaker cabin, bunk house and pavilion are
flagged in README, not modelled. Local frame u at 52 deg from east (NE along
the 28.7 m footprint), v NW. Sculpt origin = footprint ring vertex-mean
anchor, never the NRHP point. No arguments; writes candidate.gltf beside
itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "93000773"; NAME = "Camp Sloggett"
GERS = "944e15ee-1f15-4ed3-aa8e-71ebb161034f"
ANG = 52; EAVE = 3.1; TOTAL = 5.7
WALL = [0.16, 0.32, 0.22, 1]; ROOF = [0.78, 0.80, 0.78, 1]
ACCENT = [0.10, 0.14, 0.12, 1]; TEXTURE = "clapboard"
ANCHOR = (-159.65031016666669, 22.1235705)
WKB = "0103000000010000000700000090d959f4cef463c061a5828aaa1f3640e3a6069acff463c0bec0ac50a41f36409696917acff463c0d61c2098a31f36405ad76839d0f463c069ad68739c1f3640efc7ed97cff463c04182e2c7981f3640e4da5031cef463c0f2cd3637a61f364090d959f4cef463c061a5828aaa1f3640"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '944e15ee-1f15-4ed3-aa8e-71ebb161034f', 'version': 4, 'outline': [[-159.650263, 22.123696], [-159.650342, 22.123601], [-159.650327, 22.12359], [-159.650418, 22.123481], [-159.650341, 22.123425], [-159.65017, 22.12363], [-159.650263, 22.123696]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Massing: main lodge body inside the footprint; NW strip is the covered
    # porch (2.1 m deep SW half, 4.1 m NE half, per footprint step at u~0.6);
    # kitchen wing at the NE end, bathroom bump on the SE wall.
    s.walls(-14.6, 10.8, -7.4, 0.6, 0, EAVE)
    s.walls(10.8, 14.1, -7.4, 1.2, 0, 2.7, sides="NES")       # kitchen wing
    s.walls(-6.5, -3.5, -8.3, -7.4, 0, 2.6, sides="SEW")     # bathroom projection
    s.roof_hip(-14.6, 10.8, -7.4, 0.6, EAVE, TOTAL, inset=4.2, over=0.55)
    s.roof_hip(10.8, 14.1, -7.4, 1.2, 2.7, 4.1, inset=1.6, over=0.4)
    s.roof_shed_v(-6.5, -3.5, -8.3, -7.3, 2.45, 2.75, over=0.15)
    s.box(-14.6, 0.6, 0.6, 2.67, 0, 0.35, "trim")             # porch deck SW
    s.box(0.6, 14.1, 0.6, 4.71, 0, 0.35, "trim")              # porch deck NE
    s.roof_shed_v(-14.6, 0.6, 0.6, 2.67, 3.0, 2.62, over=0.3)   # porch roof
    s.roof_shed_v(0.6, 14.1, 0.6, 4.71, 3.0, 2.5, over=0.3)
    # === stage 2: openings/features ===
    porch_wall = ((-14.6, 0.6), (10.8, 0.6))
    for t in (0.10, 0.24, 0.38, 0.64, 0.78, 0.92):            # shuttered windows
        s.win(porch_wall, t, 1.05, 0.95, 2.45)
    s.win(porch_wall, 0.51, 1.15, 0.35, 2.5, "door")          # center entry
    for u in (-11.0, -3.7, 3.7, 11.0):                        # four square posts
        v = 2.45 if u < 0.6 else 4.45
        s.box(u - 0.11, u + 0.11, v - 0.11, v + 0.11, 0.35, 2.58, "trim")
    s.rail(((-14.4, 2.45), (-1.6, 2.45)), 0.35, 1.15, n=16)   # balustrade (X approx.)
    s.rail(((1.8, 4.45), (13.9, 4.45)), 0.35, 1.15, n=16)
    s.steps((( -1.6, 2.67), (1.8, 4.71)), 0.5, w=2.2, top=0.35, n=2)  # center steps
    back = ((10.8, -7.4), (-14.6, -7.4))
    for t in (0.15, 0.38, 0.62, 0.85):
        s.win(back, t, 1.0, 0.95, 2.45)
    s.win(((14.1, 1.2), (14.1, -7.4)), 0.32, 1.1, 0.3, 2.35, "door")  # kitchen-end door (photo)
    s.win(((14.1, 1.2), (14.1, -7.4)), 0.68, 1.0, 1.0, 2.3)
    s.win(((-14.6, -7.4), (-14.6, 0.6)), 0.5, 1.0, 0.95, 2.45)
    s.win(((-3.5, -8.3), (-6.5, -8.3)), 0.5, 0.7, 1.2, 2.2)   # bathroom window
    # === stage 3: materials/refinement ===
    for t in (0.10, 0.24, 0.38, 0.64, 0.78, 0.92):            # white shutters
        u = -14.6 + 25.4 * t
        s.box(u - 0.85, u - 0.58, 0.62, 0.72, 0.95, 2.45, "trim")
        s.box(u + 0.58, u + 0.85, 0.62, 0.72, 0.95, 2.45, "trim")
    s.band(-14.6, 10.8, -7.4, 0.6, 0, 0.4, mat="trim", off=0.05)  # concrete foundation
    s.roof_shed_v(13.2, 14.35, -2.6, -0.9, 2.62, 2.62, over=0.1)  # door awning (photo)
    s.box(-0.6, 0.6, -1.6, -0.4, 5.05, 5.45, "trim")          # roof vent/skylight (photo)
    s.chimney(-9.5, -3.4, 3.8, 6.0, 0.6, mat="accent")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.1 m / hip ridge 5.7 m from Photo p.1 proportion; no Overture height. Chimney to 6.0 m.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True,
                              "heldReason": "provisional pending judge; complex - lodge only, fire pit/noncontributing flagged"}))
