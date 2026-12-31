#!/usr/bin/env python3
"""Halone, Alex, House, 204 Amoretti St, Thermopolis (93001473).
Evidence: nomination Section 7 + Photos 1,3,5,7 viewed. Two-story
rock-faced ashlar sandstone house 27'6" x 27'6" (1909-10, Finnish
stonemason Alex Halone), hipped wood-shake roof, projecting eaves with
exposed rafters, centred hipped south dormer over upper double glass
doors; travertine front (south) porch added by 1928 with jack-arch
door, sidelights, casements, granite planters; east side (Second St)
paired/small double-hung windows with long sandstone surrounds and an
unusual three-material chimney (flagstone first floor, second-story
balcony with hipped cover, pink-granite/tapered upper flue); rear
(north) second story added in wood shingles under a gable roof, east
river-rock porch with enclosed window-bank porch above; west side
rough sandstone. Complex: travertine garage west of facade, barn/
garage, log sauna and yard structures are contributing but outside
the matched house footprint and are NOT modelled (flagged).
Match: explicit reassignment - top candidates 420aafe5/64a94994
(350/429 m2, 10 m from the NRHP point) rejected as wrong identity;
candidate ad926c50 named 'Alex Halone House' (164.3 m2) accepted:
published coordinates 43.64167,-108.20528 sit 14 m from its centroid,
NRHP point is ~160 m NE of the house. Footprint 11.2 x 14.9 m =
house + south porch + east chimney/porch + rear addition.
u east, v north, metres about the footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'ad926c50-f704-452a-a78b-d2da3a496c55', 'version': 2, 'outline': [[-108.205289, 43.6418501], [-108.2054257, 43.6418513], [-108.2054271, 43.6417707], [-108.205428, 43.6417174], [-108.2052913, 43.6417162], [-108.205289, 43.6418501]]},
]
import math, sys
from pathlib import Path

REF = "93001473"; NAME = "Halone, Alex, House"
GERS = "ad926c50-f704-452a-a78b-d2da3a496c55"
ANG = 0; EAVE = 5.6; TOTAL = 9.2
WALL = [0.62, 0.55, 0.45, 1]; ROOF = [0.40, 0.34, 0.28, 1]  # ashlar sandstone / wood shakes
ACCENT = [0.17, 0.19, 0.20, 1]; TEXTURE = "stone"  # dark sash; trim = pale stone/white
ANCHOR = (-108.20537222, 43.64178114)
WKB = "01030000000100000006000000a04e7974230d5bc09837e22428d2454082d0d5b1250d5bc09232f32e28d24540930db5b7250d5bc0f903d48a25d24540b16b7bbb250d5bc01723b7cb23d24540d0e91e7e230d5bc01d28a6c123d24540a04e7974230d5bc09837e22428d24540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,0.5]  # stage 5: fine panels -> continuous ashlar, regular openings (no bowties)
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=0.5)
    s.B.c = s.T(0, 0)
    # Stage 1 massing: square two-story stone house, hipped shake roof,
    # one-story travertine south porch, rear two-story addition under a
    # gable roof, east flagstone chimney/balcony stack (photos 1,5,7).
    # Stage 5: square house (shallower hip, projecting eaves) kept distinct
    # from the shingled rear gabled addition.
    s.walls(-3.6, 4.8, -5.6, 2.8, 0, EAVE)                  # 8.4 x 8.4 m house
    # Segmented hipped roof planes (projecting eaves; dormer stays legible).
    for k in range(10):
        a0, a1 = -4.25 + k * 0.97, -4.25 + (k + 1) * 0.97
        b0, b1 = -1.65 + k * 0.45, -1.65 + (k + 1) * 0.45
        s.B.roof_quad("roof", ([a0, -6.25], EAVE), ([a1, -6.25], EAVE), ([b1, -1.4], 7.05), ([b0, -1.4], 7.05))
        s.B.roof_quad("roof", ([a1, 3.45], EAVE), ([a0, 3.45], EAVE), ([b0, -1.4], 7.05), ([b1, -1.4], 7.05))
    s.B.g.triangle("roof", P(s.T(5.45, -6.25), EAVE), P(s.T(5.45, 3.45), EAVE), P(s.T(2.85, -1.4), 7.05))
    s.B.g.triangle("roof", P(s.T(-4.25, 3.45), EAVE), P(s.T(-4.25, -6.25), EAVE), P(s.T(-1.65, -1.4), 7.05))
    s.walls(-3.6, 4.8, -7.1, -5.6, 0, 3.0, mat="trim")      # travertine south porch
    s.box(-3.85, 5.05, -7.35, -5.4, 3.0, 3.22, "roof")      # porch cap
    s.walls(-3.6, 4.8, 2.8, 7.7, 0, 3.0)                    # rear addition, stone lower
    s.walls(-3.6, 4.8, 2.8, 7.7, 3.0, 5.4, mat="roof")      # rear upper in wood shingles
    s.roof_gable(-3.6, 4.8, 2.8, 7.7, 5.4, 6.75, axis="v", over=0.35)
    # Three-material chimney: flagstone base / open balcony / tapered flue.
    s.box(4.8, 6.5, -1.1, 1.3, 0, 3.1, "wall")              # flagstone chimney base
    s.box(4.8, 6.55, -1.0, 1.2, 3.1, 3.28, "trim")          # balcony floor
    s.box(5.0, 5.85, -0.55, 0.75, 3.28, 5.9, "wall")        # flue core behind balcony
    s.box(5.32, 6.18, -0.33, 0.53, 5.9, 7.0, "roof")        # tapered pink-granite flue
    s.box(5.42, 6.08, -0.23, 0.43, 7.0, 8.2, "roof")
    s.box(5.5, 6.0, -0.15, 0.35, 8.2, TOTAL, "roof")
    s.box(5.38, 6.12, -0.27, 0.47, TOTAL - 0.16, TOTAL, "trim")  # flue cap
    s.dormer(0.6, -5.2, "S", 5.5, w=1.1, h=0.95, depth=1.2) # centred south dormer, smaller
    # Stage 2 openings/features: porch door/casements, upper double
    # doors, east/rear/west windows and doors (Section 7, photos).
    porch = ((-3.6, -7.1), (4.8, -7.1))
    s.win(porch, 0.50, 1.15, 0, 2.45, "door")               # travertine porch door
    for t in (0.11, 0.25, 0.75, 0.89):                      # subdivided casement banks
        s.win(porch, t, 0.85, 0.95, 2.5)
    upper = ((-3.6, -5.6), (4.8, -5.6))
    s.win(upper, 0.50, 1.5, 3.15, 5.15, "door")             # upper double glass doors
    s.win(upper, 0.16, 1.1, 3.5, 5.0); s.win(upper, 0.85, 1.1, 3.5, 5.0)
    east = ((4.8, -5.6), (4.8, 2.8))                        # Second St elevation
    s.win(east, 0.17, 0.65, 1.25, 2.85); s.win(east, 0.27, 0.65, 1.25, 2.85)  # paired
    s.win(east, 0.62, 1.0, 1.5, 2.85)                       # small double-hung
    for v, z0, z1 in ((-3.75, 1.25, 2.85), (-0.4, 1.5, 2.85)):  # long sandstone surrounds
        s.box(4.8, 5.0, v - 0.95, v + 0.95, z1, z1 + 0.22, "trim")
        s.box(4.8, 5.0, v - 0.95, v + 0.95, z0 - 0.22, z0, "trim")
    s.win(east, 0.22, 0.9, 0.25, 0.85)                      # basement hopper
    rear_e = ((4.8, 2.8), (4.8, 7.7))                       # enclosed east porch
    s.seg((4.8, 2.8), (4.8, 7.7), 0, 3.0, mat="roof", off=0.06)  # river-rock lower porch
    for t in (0.24, 0.5, 0.76):                             # subdivided window bank
        s.win(rear_e, t, 0.95, 3.3, 5.1)
    s.win(rear_e, 0.5, 1.1, 0, 2.4, "door")
    north = ((4.8, 7.7), (-3.6, 7.7))
    s.win(north, 0.22, 1.1, 1.3, 2.8); s.win(north, 0.5, 1.05, 0, 2.5, "door")
    s.win(north, 0.78, 1.05, 0, 2.5, "door"); s.win(north, 0.35, 1.2, 3.6, 5.0)
    s.win(north, 0.68, 1.2, 3.6, 5.0); s.win(north, 0.5, 0.7, 5.65, 6.35)
    west = ((-3.6, 7.7), (-3.6, -5.6))                      # rough west side (openings approx.)
    for t in (0.3, 0.7):
        s.win(west, t, 1.05, 1.3, 2.8); s.win(west, t, 1.05, 3.6, 5.0)
    s.steps(porch, 0.5, w=1.8, top=0.45, n=3)
    # Stage 3 materials/refinement: eave bands, stone lintels, porch
    # arch + planters, balcony cover/rail, chimney bands.
    s.brackets(((-3.6, -5.6), (4.8, -5.6)), EAVE, n=9)      # exposed rafter tails, south
    s.brackets(((4.8, -5.6), (4.8, 2.8)), EAVE, n=9)        # exposed rafter tails, east
    s.band(-3.6, 4.8, -7.1, -5.6, 2.68, 3.0, mat="wall", off=0.08)
    s.box(-0.15, 1.35, -7.28, -7.08, 2.45, 2.72, "trim")     # porch jack arch
    for u in (-2.6, 2.9):                                   # granite planters
        s.box(u - 0.85, u + 0.85, -7.75, -7.15, 0, 0.62, "accent")  # granite planters
    for u in (-2.05, 0.6, 3.35):                            # upper stone lintels
        s.box(u - 0.75, u + 0.75, -5.78, -5.58, 5.02, 5.28, "trim")
    s.pyramid(5.75, 0.1, 1.05, 1.25, 5.9, 6.45, mat="roof")  # hipped balcony cover
    for cv in (-0.85, 1.05):                                 # balcony posts
        s.column(6.4, cv, 3.28, 5.9, r=0.07, mat="accent")
    s.rail(((6.45, -0.9), (6.45, 1.1)), 3.28, 4.2, n=6)     # balcony rail, east
    s.rail(((4.9, -0.9), (6.45, -0.9)), 3.28, 4.2, n=5)     # balcony rail, south
    s.rail(((6.45, 1.1), (4.9, 1.1)), 3.28, 4.2, n=5)       # balcony rail, north
    s.band(4.8, 6.5, -1.1, 1.3, 2.85, 3.1, mat="trim", off=0.06)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Two-story stone house eave 5.6 m, hipped roof 7.05 m (stage 5 shallower), east chimney 9.2 m (photo proportion; Overture height 5.86 m); south porch 3.0 m, rear addition eave 5.4 m/ridge 6.75 m.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True,
                              "heldReason": "pending-rejudge (stage 5 fix round); reassigned to named ad926c50, top candidates rejected wrong identity, NRHP point ~160m off; garage/sauna/outbuildings outside footprint not modelled; anchor unverified"}))
