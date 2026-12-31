#!/usr/bin/env python3
"""Gras House, 616 W. Elias, Rock Springs (86000355).
Evidence: Section 7 read; Photos viewed (front from south, side/rear, side detail,
SW front+side). 1914 California bungalow, one storey, frame, poured-concrete foundation,
clapboard, low hipped roof with short ridge perpendicular to street, entrance at corner at
right angle to facade, entrance porch room-size with intersecting gambrel roof on battered
pedestals + square piers, knee-brace brackets, stucco/stickwork gambrel faces with wide
louvered panels, two interior chimneys either side of ridge, one gable dormer facing street,
asymmetrical 1/1 sash single/double/triple with canted bays, wide watertable, exposed rafters/
purlins/bargeboards, corbelled fireplace-chimney cap, small rear stoop.
Match REASSIGNED (flagged): match-file top candidate 5f2d0f7f (87 m2, reverse-geocodes
630 Elias Ave) and next candidates (624 Elias etc.) rejected by address. Chosen 9ca001a4
(9.8x16.6 m axis-aligned, 163 m2) reverse-geocodes exactly 616 Elias Ave, 9 m from its
centroid; address+size+frontage convergence. It was outside the match file top-5 because
the NRHP point sits ~35 m east. footprintProblem=reassigned-address. Compass note: text says
entrance SE corner; photos show porch on the left of the south front (SW); modelled per photos.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stages: 1 massing, 2 openings/features, 3 materials/refinement, 4 judge gate (HELD 2.8),
5 fix round (candidate = stage 5, pending re-judge). Stage 5 stops carrying the full
16.6 m depth as main mass: compact main body + integrated gambrel porch at the street
corner + lower stepped rear extent, true gambrel face with stickwork/louvers, larger
street dormer, brick chimneys, 1/1 sash, and an angled canted bay."""
FOOTPRINTS=[
 {'gersId': '9ca001a4-5ec9-4e22-95a8-1186669684b9', 'version': 2, 'outline': [[-109.220753, 41.590027], [-109.220637, 41.590027], [-109.220637, 41.590177], [-109.220753, 41.590177], [-109.220753, 41.590027]]},
]
import math, sys
from pathlib import Path
REF = '86000355'; NAME = 'Gras House'
GERS = '9ca001a4-5ec9-4e22-95a8-1186669684b9'
ANG = 0; EAVE = 3.5; TOTAL = 5.9
WALL = [0.93, 0.88, 0.76, 1]; ROOF = [0.36, 0.33, 0.3, 1]
ACCENT = [0.2, 0.18, 0.16, 1]; TEXTURE = 'clapboard'
ANCHOR = (-109.220695, 41.590102)
WKB = '010300000001000000050000009cdf30d1204e5bc0e560360186cb444067d2a6ea1e4e5bc0e560360186cb444067d2a6ea1e4e5bc0faec80eb8acb44409cdf30d1204e5bc0faec80eb8acb44409cdf30d1204e5bc0e560360186cb4440'
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4, shed_v_step=30.0)
    def win11(seg, t, w, h0, h1):
        # 1/1 sash: trim surround + single horizontal meeting rail, no muntin grid.
        a, b = s.T(*seg[0]), s.T(*seg[1])
        s.B.rect(a, b, t, w, h0, h1, "accent", mullions=0)
    # Stage 5 re-mass within the reassigned 9.8 x 16.6 m footprint: compact main
    # body (9.8 wide x 9.5 deep) at the street, porch integrated at its SW corner,
    # rear extent stepped down and inset as a lower secondary mass.
    s.walls(-4.9, 4.9, -5.0, 4.5, 0.45, EAVE)  # main bungalow body
    s.band(-4.9, 4.9, -5.0, 4.5, 0, 0.5, mat="trim", off=0.06)  # concrete foundation
    s.roof_hip(-4.9, 4.9, -5.0, 4.5, EAVE, TOTAL, inset=3.1, over=0.62)  # low wide-eaved hip, short ridge N-S
    s.walls(-4.25, 4.25, 4.5, 8.3, 0.45, 2.75)  # lower stepped rear extent (absorbed depth, labelled)
    s.band(-4.25, 4.25, 4.5, 8.3, 0, 0.5, mat="trim", off=0.06)
    s.roof_hip(-4.25, 4.25, 4.5, 8.3, 2.75, 3.85, inset=1.7, over=0.45)
    # Room-size entrance porch at the SW corner, front flush with the footprint.
    s.walls(-4.9, -0.55, -8.3, -5.0, 0.45, 1.02, sides="SW")  # low cemented porch wall
    s.box(-4.9, -0.55, -8.3, -5.0, 0.35, 0.52, "trim")  # porch deck
    # True intersecting gambrel porch roof: steep lower + shallow upper slopes
    # each side of a N-S ridge, bargeboards proud of the main eaves.
    for (u0, u1, h0, h1) in [(-5.30, -4.25, 2.98, 4.28), (-4.25, -2.72, 4.28, 4.92),
                             (-2.72, -1.20, 4.92, 4.28), (-1.20, -0.15, 4.28, 2.98)]:
        s.roof_shed_u(u0, u1, -8.62, -4.55, h0, h1, over=0.04)
    # Stucco gambrel face (south) as a gambrel-shaped polygon, not a rectangle.
    s.B.poly(s.T(-5.12, -8.38), s.T(-0.32, -8.38), 0.5, 4.8,
             [(-0.5, 2.95), (-0.32, 4.28), (0.0, 4.92), (0.32, 4.28), (0.5, 2.95)], "trim", 0.05)
    # Stickwork on the gambrel face + wide louvered panel with slats.
    s.box(-2.82, -2.62, -8.52, -8.40, 3.05, 4.82, "accent")
    for du in (-1.55, 1.55):
        s.box(-2.72 + du - 0.09, -2.72 + du + 0.09, -8.52, -8.40, 3.05, 4.05, "accent")
    s.box(-4.95, -0.50, -8.52, -8.40, 3.02, 3.18, "accent")
    s.box(-3.42, -2.02, -8.56, -8.42, 3.70, 4.34, "accent")  # louver panel
    for i in range(4):
        s.box(-3.37, -2.07, -8.60, -8.56, 3.80 + i * 0.15, 3.87 + i * 0.15, "trim")
    # Bargeboards: thin dark trim under the gambrel eaves.
    s.box(-5.34, -0.10, -8.66, -8.54, 2.88, 3.00, "accent")
    F = ((-4.9, -5.0), (4.9, -5.0)); E = ((4.9, -5.0), (4.9, 4.5))
    W = ((-4.9, 4.5), (-4.9, -5.0)); N = ((4.25, 8.3), (-4.25, 8.3))
    RE = ((4.25, 4.5), (4.25, 8.3)); RW = ((-4.25, 8.3), (-4.25, 4.5))
    # Street front: triple 1/1 window east of the porch, entrance door under porch.
    for u in (1.05, 2.15, 3.25):
        win11(F, (u + 4.9) / 9.8, 0.92, 1.18, 2.88)
    win11(F, 0.055, 0.85, 1.25, 2.80)
    s.win(F, 0.225, 1.12, 0.52, 2.72, "door")  # entrance at porch corner, right angle read
    for t in (0.20, 0.82):  # east side 1/1 sash (canted bay between)
        win11(E, t, 1.05, 1.18, 2.88)
    for t in (0.24, 0.52, 0.80):  # west side sash
        win11(W, t, 1.05, 1.18, 2.88)
    for t in (0.28, 0.72):  # rear extent windows + rear door/stoop
        win11(N, t, 1.0, 1.15, 2.55)
    s.win(N, 0.5, 1.02, 0.52, 2.45, "door")
    win11(RE, 0.5, 0.95, 1.15, 2.5); win11(RW, 0.5, 0.95, 1.15, 2.5)
    # Canted bay on the east side: angled faces, own hip cap, sash on each face.
    bay = [(4.9, -0.55), (5.62, 0.25), (5.62, 2.35), (4.9, 3.15)]
    s.prism(bay, 0.55, 3.08, mat="wall")
    s.roof_hip(4.85, 5.68, -0.45, 3.05, 3.08, 3.62, inset=0.85, over=0.16)
    win11(((5.62, 0.25), (5.62, 2.35)), 0.5, 1.15, 1.18, 2.85)
    win11(((4.9, -0.55), (5.62, 0.25)), 0.5, 0.62, 1.25, 2.78)
    win11(((5.62, 2.35), (4.9, 3.15)), 0.5, 0.62, 1.25, 2.78)
    # Larger street gable dormer, seated on the south hip slope clear of the eave.
    s.dormer(2.15, -4.72, "S", 3.82, w=1.55, h=1.12, depth=1.65)
    for (u, v) in [(-4.55, -7.95), (-0.90, -7.95), (-4.55, -5.40)]:  # battered pedestals + square piers
        s.box(u - 0.46, u + 0.46, v - 0.46, v + 0.46, 0.45, 1.02, "trim")
        s.box(u - 0.38, u + 0.38, v - 0.38, v + 0.38, 1.02, 1.52, "trim")
        s.box(u - 0.30, u + 0.30, v - 0.30, v + 0.30, 1.52, 1.78, "trim")
        s.box(u - 0.17, u + 0.17, v - 0.17, v + 0.17, 1.78, 3.08, "trim")  # square pier
        s.box(u - 0.24, u + 0.24, v - 0.24, v + 0.24, 2.92, 3.10, "accent")  # pier capital
    for (u, v) in [(-4.55, -7.95), (-0.90, -7.95)]:  # knee braces, both directions (stepped)
        for i in range(3):
            s.box(u - 0.10, u + 0.10, v + 0.08 + i * 0.22, v + 0.34 + i * 0.22, 2.42 + i * 0.20, 2.62 + i * 0.20, "accent")
            s.box(u + (0.08 + i * 0.22 if u < -2 else -0.34 - i * 0.22),
                  u + (0.34 + i * 0.22 if u < -2 else -0.08 - i * 0.22),
                  v - 0.10, v + 0.10, 2.42 + i * 0.20, 2.62 + i * 0.20, "accent")
    s.band(-4.9, 4.9, -5.0, 4.5, 0.50, 0.88, mat="trim", off=0.13)  # wide watertable
    s.brackets(((-4.9, -5.0), (4.9, -5.0)), 3.48, n=11)  # exposed rafter tails
    s.brackets(((4.9, -5.0), (4.9, 4.5)), 3.48, n=10)
    s.brackets(((-4.9, 4.5), (-4.9, -5.0)), 3.48, n=10)
    # Modest brick chimneys either side of the ridge; corbelled fireplace cap.
    s.chimney(-1.65, 1.35, 4.55, 6.28, w=0.56, mat="trim")
    s.box(1.42, 2.08, 2.72, 3.38, 4.55, 6.18, "trim")
    s.box(1.34, 2.16, 2.64, 3.46, 6.18, 6.34, "trim")  # corbel course
    s.box(1.28, 2.22, 2.58, 3.52, 6.34, 6.50, "trim")  # corbelled cap
    s.box(-0.9, 0.9, 8.3, 9.12, 0, 0.45, "trim")  # rear concrete stoop
    return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'One storey bungalow: eave 3.5 m, low hip ridge 5.9 m, gambrel porch roof to 5.2 m, from nomination and front/side photos.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, extras={"held": True, "heldReason": "stage3-held-pending-rejudge", "stage3Mean": 2.8}))
