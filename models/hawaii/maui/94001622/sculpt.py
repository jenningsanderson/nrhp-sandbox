#!/usr/bin/env python3
"""Iao Theater, 68 N. Market St, Wailuku (94001622). Evidence read/seen:
nomination Section 7 pp.1-2 + Photo 1 of 1 (front view, 1989). Two-story
reinforced poured-concrete 1928 theater, Spanish Mission/Hawaiian-Oriental,
pink stucco, rolled-metal roofing; symmetrical facade, square turret at
each corner with balconettes, arched transom windows above arched double-
door entries to small commercial spaces, slightly hipped flat red-tile
turret caps; second-story segmented-arched arcade between turrets capped
with red tile, rounded false gable above with three intersecting circular
attic vents, decorative iron railing over corrugated-metal canopy sheltering
entry lanai; hexagonal ticket booth centered in lanai between double doors;
auditorium seven bays with pilasters. Boundary: building 7,475 sq ft
(695 m2) fronting N. Market St. Match: point-in candidate 680e7f3e is only
79 m2 - a fragment; other candidates 6cf7e6a3 (75 m2), e10c5070 (152 m2),
969d591f (180 m2) also fragments, none converges on 695 m2, so no
reassignment; theatre modelled at documented area (19 m facade x 36 m
deep) rooted on the point-in fragment, facade W to Market St, auditorium
extending E - flagged held. Local frame u E (depth), v N (facade width).
Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '680e7f3e-edb7-4fe6-a13c-a66c681a4845', 'version': 4, 'outline': [[-156.502187, 20.890562], [-156.502154, 20.8905], [-156.502066, 20.890542], [-156.5021, 20.890604], [-156.502187, 20.890562]]},
]
import math, sys
from pathlib import Path

REF = "94001622"; NAME = "Iao Theater"
GERS = "680e7f3e-edb7-4fe6-a13c-a66c681a4845"
ANG = 0; EAVE = 8.0; TOTAL = 11.6
WALL = [0.92, 0.71, 0.64, 1]; ROOF = [0.6, 0.3, 0.23, 1]  # pink stucco / red tile
ACCENT = [0.38, 0.46, 0.44, 1]; TEXTURE = "stucco"  # rolled metal / green tile
ANCHOR = (-156.5021388, 20.890554)
WKB = "010300000001000000050000003eaf78ea119063c0730f09dffbe33440c7f143a5119063c08716d9cef7e33440e04db7ec109063c0e5b67d8ffae334404bea0434119063c0d1afad9ffee334403eaf78ea119063c0730f09dffbe33440"
CU, CV = 2.0, 0.0  # model centre offset in uv from footprint vertex-mean anchor
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]  # panelize large planes so painter renders don't wedge over openings
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u + CU, v + CV)


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(13, 0)  # opening offsets outward from model centre, not footprint centroid
    # Stage 1 massing: facade block + corner turrets W, auditorium E.
    # Documented 7,475 sq ft: 19 m wide x 36 m deep overall.
    s.walls(-2, 32, -9.5, 9.5, 0, EAVE)                       # auditorium body
    s.roof_gable(-2, 32, -9.5, 9.5, EAVE, 8.8, axis="u", over=0.2, gable="wall", mat="accent")  # low rolled-metal roof, not a dominant gable
    s.walls(-4.5, -2, -9.5, 9.5, 0, 9.0)                      # facade block
    for v0, v1 in ((-9.5, -5.8), (5.8, 9.5)):                 # square corner turrets
        s.walls(-5.2, -1.6, v0, v1, 0, 10.2)
        s.pyramid(-3.4, (v0 + v1) / 2, 2.05, 2.1, 10.2, 11.3, mat="roof")  # hipped red-tile caps
    arc = [(-4.6 + 0.92 * i, 9.0 + 2.6 * math.sqrt(max(0.0, 1 - ((-4.6 + 0.92 * i) / 4.6) ** 2))) for i in range(11)]  # rounded false gable profile
    for u in (-4.95, -3.95):
        for i in range(len(arc) - 1):
            s.B.g.triangle("wall", P(s.T(u, 0), 9.0), P(s.T(u, arc[i][0]), arc[i][1]), P(s.T(u, arc[i + 1][0]), arc[i + 1][1]))
    for i in range(len(arc) - 1):
        s.B.g.triangle("wall", P(s.T(-4.95, arc[i][0]), arc[i][1]), P(s.T(-3.95, arc[i][0]), arc[i][1]), P(s.T(-3.95, arc[i + 1][0]), arc[i + 1][1]))
        s.B.g.triangle("wall", P(s.T(-4.95, arc[i][0]), arc[i][1]), P(s.T(-3.95, arc[i + 1][0]), arc[i + 1][1]), P(s.T(-4.95, arc[i + 1][0]), arc[i + 1][1]))
    # Openings/features: turret arched doors/transoms/balconettes, arcade,
    # canopy, hexagonal ticket booth, entry doors, pilaster bays.
    for vc in (-7.65, 7.65):
        seg = ((-5.2, vc + 1.85), (-5.2, vc - 1.85))
        s.win(seg, 0.5, 1.8, 0, 3.3, "arch")                  # arched double-door entry
        s.win(seg, 0.5, 1.9, 5.6, 8.3, "arch")                # arched transom window
        s.box(-6.05, -5.15, vc - 1.25, vc + 1.25, 4.55, 4.8, "trim")   # balconette slab
        s.rail(((-6.0, vc - 1.2), (-6.0, vc + 1.2)), 4.8, 5.55, n=7)
    for t in (0.14, 0.32, 0.5, 0.68, 0.86):                   # segmented arcade arches
        s.win(((-4.5, 5.8), (-4.5, -5.8)), t, 1.7, 5.1, 8.35, "arch")
    s.roof_shed_u(-5.3, -3.6, -5.9, 5.9, 8.75, 9.35, over=0.12)  # red-tile arcade cap
    s.box(-7.6, -4.4, -6.2, 6.2, 3.75, 4.05, "accent")        # entry canopy (corrugated metal)
    s.rail(((-4.55, -5.7), (-4.55, 5.7)), 4.15, 4.95, n=15)   # iron railing over canopy
    s.cyl(-5.9, 0, 1.05, 0, 2.9, "accent", seg=6)             # hexagonal ticket booth
    s.cone(-5.9, 0, 1.3, 2.9, 3.55, "roof", seg=6)
    for vc in (-3.1, 3.1):
        s.win(((-4.5, vc + 1.6), (-4.5, vc - 1.6)), 0.5, 1.9, 0, 3.4, "door")  # theatre doors
    for i in range(8):                                        # seven-bay pilasters, sides
        u = 1.5 + i * 4.2
        for v in (-9.65, 9.65):
            s.box(u - 0.24, u + 0.24, v - 0.22, v + 0.22, 0, EAVE, "trim")  # pilasters, wider than sticks
    for v in (-9.5, 9.5):                                     # clerestory hints
        seg = ((-2, v), (32, v)) if v < 0 else ((32, v), (-2, v))
        for t in (0.18, 0.4, 0.62, 0.84):
            s.win(seg, t, 1.8, 5.5, 7.35)
    s.box(-6.4, -5.5, -5.9, -5.45, 3.9, 8.6, "accent")        # vertical blade sign (lettering not modelled)
    s.box(-6.25, -5.65, -5.98, -5.9, 4.3, 8.2, "trim")        # pale sign panel inset
    # Materials/refinement: circular attic vents, tile wainscot, cornices.
    for vc in (-1.7, 0, 1.7):                                 # three intersecting circular vents
        s.win(((-5.02, vc + 0.85), (-5.02, vc - 0.85)), 0.5, 1.45, 9.5, 10.75, "disc")
    s.band(-4.5, -2, -9.5, 9.5, 0, 1.7, mat="accent", off=0.06)  # green/ochre tile wainscot zone
    s.band(-4.5, -2, -9.5, 9.5, 8.65, 9.0, mat="trim", off=0.09)  # facade cornice
    for v0, v1 in ((-9.5, -5.8), (5.8, 9.5)):
        s.band(-5.2, -1.6, v0, v1, 9.75, 10.2, mat="trim", off=0.09)  # turret cornice
    s.band(-2, 32, -9.5, 9.5, 0, 0.6, mat="trim", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Auditorium eave 8.0 m, turrets 10.2 m + red-tile caps, false gable to 11.6 m from 1989 front photo proportion (cars as scale).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "HELD fragment footprint (stage-5 fix applied); point-in footprint 79m2 fragment vs documented 7475sqft building, no candidate converges; modelled at documented area rooted on fragment; anchor unverified"}))
