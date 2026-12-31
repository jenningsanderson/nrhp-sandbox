#!/usr/bin/env python3
"""US Post Office--Thermopolis Main, 440 Arapahoe St (87000784).
Evidence: nomination Section 7 + Photos 1,3 viewed. One story (attic
behind parapet) on raised basement, 1933, Neo-Classical: seven-bay
south front, five central semicircular-arched bays in a slightly
projecting buff-limestone salient divided by six flat fluted Ionic
pilasters, broken-pediment entry frontispiece with urn, red-brick end
wings each with one flat-arched window and limestone quoins,
balustraded limestone parapet over centre / solid brick over wings,
low truncated hipped red quarry-tile roof, five front dormers (three
each side, paired+triplet rear), granite entry steps with lamp
standards, identical four-bay side facades, rear loading vestibule +
platform with three loading bays. Footprint matches exactly: main
block 28.4 x 14.7 m, central salient projecting south, rear vestibule
projecting north. u east, v north, metres about the footprint ring
vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'ca2fb6fd-3084-41f9-a7eb-69367f09b227', 'version': 2, 'outline': [[-108.2097032, 43.6476475], [-108.2098567, 43.64765], [-108.209859, 43.6475759], [-108.2099525, 43.6475774], [-108.2099563, 43.6474547], [-108.2098485, 43.647453], [-108.2098497, 43.6474143], [-108.2097255, 43.6474123], [-108.2097246, 43.6474445], [-108.2096081, 43.6474426], [-108.2096041, 43.6475736], [-108.2097054, 43.6475752], [-108.2097032, 43.6476475]]},
]
import math, sys
from pathlib import Path

REF = "87000784"; NAME = "US Post Office--Thermopolis Main"
GERS = "ca2fb6fd-3084-41f9-a7eb-69367f09b227"
ANG = 0; EAVE = 6.4; TOTAL = 9.3  # stage 5: lower truncated roof/chimneys per photos
WALL = [0.58, 0.30, 0.23, 1]; ROOF = [0.55, 0.28, 0.20, 1]  # red brick / red quarry tile
ACCENT = [0.16, 0.19, 0.21, 1]; TEXTURE = "brick"  # dark sash; trim = buff limestone
ANCHOR = (-108.2097828, 43.64751842)
WKB = "0103000000010000000d0000007677f8c66b0d5bc007ebff1ce6d245402dd6cb4a6e0d5bc090a0f831e6d245405c7171546e0d5bc0c11660c4e3d24540a94d9cdc6f0d5bc07a50f5d0e3d24540b5858cec6f0d5bc01c12adcbdfd24540572767286e0d5bc03a596abddfd24540d4a46f2d6e0d5bc03bbbc678ded24540c9e880246c0d5bc09ac3ff67ded24540ab8aba206c0d5bc0cfbc1c76dfd24540829e17386a0d5bc0c3842c66dfd24540e2a650276a0d5bc062e014b1e3d24540dbb232d06b0d5bc0afd980bee3d245407677f8c66b0d5bc007ebff1ce6d24540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,0.7]  # stage 5: fine panels -> continuous brick/limestone, regular openings (no bowties)
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=0.7)
    s.B.c = s.T(0, 0)
    # Stage 1 massing: main block + projecting limestone salient (south)
    # + rear loading vestibule (north), parapet, truncated hipped tile
    # roof behind it, dormers, chimneys (photos 1,3).
    s.walls(-14.0, 14.3, -8.3, 6.4, 0, EAVE)
    s.walls(-5.4, 4.6, -11.6, -8.3, 0, EAVE, mat="trim", sides="SEW")
    s.walls(-6.0, 6.3, 6.4, 14.4, 0, 4.2)                   # loading vestibule
    s.box(-6.0, 6.3, 6.4, 14.4, 4.2, 4.34, "roof")
    # Stage 5 (largest discrepancy): low TRUNCATED hipped tile roof set
    # back behind the parapet (flat top, steep front slope), not a tall
    # steep hip swallowing the parapet. Dormers proud in the slope.
    # Segmented truncated-hip planes (front/back/sides + flat cap).
    for k in range(14):
        a0, a1 = -13.2 + k * 26.7 / 14, -13.2 + (k + 1) * 26.7 / 14
        b0, b1 = -10.6 + k * 21.5 / 14, -10.6 + (k + 1) * 21.5 / 14
        s.B.roof_quad("roof", ([a0, -7.5], 6.35), ([a1, -7.5], 6.35), ([b1, -4.9], 8.15), ([b0, -4.9], 8.15))
        s.B.roof_quad("roof", ([a1, 5.6], 6.35), ([a0, 5.6], 6.35), ([b0, 3.0], 8.15), ([b1, 3.0], 8.15))
        s.box(b0, b1, -4.9, 3.0, 8.07, 8.15, "roof")  # flat cap segment
    for k in range(7):
        a0, a1 = -7.5 + k * 13.1 / 7, -7.5 + (k + 1) * 13.1 / 7
        b0, b1 = -4.9 + k * 7.9 / 7, -4.9 + (k + 1) * 7.9 / 7
        s.B.roof_quad("roof", ([13.5, a0], 6.35), ([13.5, a1], 6.35), ([10.9, b1], 8.15), ([10.9, b0], 8.15))
        s.B.roof_quad("roof", ([-13.2, a1], 6.35), ([-13.2, a0], 6.35), ([-10.6, b0], 8.15), ([-10.6, b1], 8.15))
    for u in (-7.6, -3.8, 0.0, 3.8, 7.6):                   # five front dormers
        s.dormer(u, -7.9, "S", 6.3, w=1.2, h=1.15, depth=1.6)
    for v in (-4.5, -0.9, 2.7):                             # three dormers each side
        s.dormer(13.9, v, "E", 6.3, w=1.2, h=1.15, depth=1.6)
        s.dormer(-13.6, v, "W", 6.3, w=1.2, h=1.15, depth=1.6)
    for u in (-8.0, -6.2, 5.0, 7.0, 9.0):                   # rear paired + triplet dormers
        s.dormer(u, 6.0, "N", 6.3, w=1.2, h=1.15, depth=1.6)
    s.chimney(9.5, 2.5, 7.9, TOTAL, w=0.9, mat="wall")
    s.chimney(-9.5, 2.5, 7.9, TOTAL, w=0.9, mat="wall")
    # Stage 2 openings/features: five arched central bays + entry, wing
    # windows, four-bay sides, rear loading bays, steps/lamps.
    centre = ((-5.4, -11.6), (4.6, -11.6))
    for t in (0.10, 0.30, 0.70, 0.90):
        s.win(centre, t, 1.35, 1.7, 5.1, "arch")            # Palladian window bays
    s.win(centre, 0.50, 1.5, 1.15, 3.6, "door")             # double entry doors
    s.win(centre, 0.50, 1.5, 3.7, 5.1, "arch")              # fanlight over entry
    for u in (-5.15, -3.15, -1.15, 0.85, 2.85, 4.35):       # six Ionic pilasters, proud
        s.box(u - 0.22, u + 0.22, -11.95, -11.6, 1.15, 5.55, "trim")
        s.box(u - 0.32, u + 0.32, -12.02, -11.6, 5.3, 5.55, "trim")   # capital
        s.box(u - 0.3, u + 0.3, -12.0, -11.6, 1.15, 1.4, "trim")      # base
    wing_w = ((-14.0, -8.3), (-5.4, -8.3)); wing_e = ((4.6, -8.3), (14.3, -8.3))
    s.win(wing_w, 0.5, 1.45, 1.8, 4.7); s.win(wing_e, 0.5, 1.45, 1.8, 4.7)
    for t in (0.2, 0.5, 0.8):                               # basement windows
        s.win(wing_w, t, 0.9, 0.25, 0.95); s.win(wing_e, t, 0.9, 0.25, 0.95)
    east = ((14.3, -8.3), (14.3, 6.4)); west = ((-14.0, 6.4), (-14.0, -8.3))
    for t in (0.16, 0.39, 0.62, 0.85):                      # four-bay side facades
        s.win(east, t, 1.35, 1.8, 4.7); s.win(west, t, 1.35, 1.8, 4.7)
        s.win(east, t, 0.85, 0.25, 0.95); s.win(west, t, 0.85, 0.25, 0.95)
    rear_w = ((-14.0, 6.4), (-6.0, 6.4)); rear_e = ((6.3, 6.4), (14.3, 6.4))
    for t in (0.3, 0.72):
        s.win(rear_w, t, 1.3, 1.8, 4.7); s.win(rear_e, t, 1.3, 1.8, 4.7)
    load = ((6.3, 14.4), (-6.0, 14.4))                      # three loading bays
    for t in (0.22, 0.5, 0.78):
        s.win(load, t, 2.2, 0.35, 3.1, "door")
    s.steps(centre, 0.5, w=3.4, top=1.15, n=5)              # granite entry steps
    for u in (-2.3, 1.5):                                   # lamp standards
        s.column(u, -12.7, 0.9, 3.5, r=0.09, mat="accent")
        s.box(u - 0.22, u + 0.22, -12.92, -12.48, 3.5, 4.0, "accent")
    # Stage 3 materials/refinement: entablature, balustraded parapet,
    # quoins, window panels, broken pediment + urn, loading canopy.
    s.band(-14.0, 14.3, -8.3, 6.4, 5.55, EAVE, mat="trim", off=0.08)
    s.band(-5.4, 4.6, -11.6, -8.3, 5.55, EAVE, mat="trim", off=0.08)
    s.band(-14.0, 14.3, -8.3, 6.4, 0, 1.15, mat="trim", off=0.05)  # limestone basement
    # Balustraded limestone parapet over the centre only (front + returns);
    # solid brick parapet over the wings/all round the main block.
    s.band(-14.0, 14.3, -8.3, 6.4, EAVE, EAVE + 0.42, mat="wall", off=0.08)
    s.band(-14.0, 14.3, -8.3, 6.4, EAVE + 0.42, EAVE + 0.54, mat="trim", off=0.13)
    s.rail(((-5.4, -11.6), (4.6, -11.6)), EAVE, EAVE + 0.62, n=17)  # balustrade
    s.rail(((-5.4, -8.3), (-5.4, -11.6)), EAVE, EAVE + 0.62, n=6)
    s.rail(((4.6, -11.6), (4.6, -8.3)), EAVE, EAVE + 0.62, n=6)
    for u, v in ((-14.0, -8.3), (14.3, -8.3), (-14.0, 6.4), (14.3, 6.4)):
        s.box(u - 0.38, u + 0.38, v - 0.38, v + 0.38, 1.15, 5.55, "trim")  # quoins, proud
    for t in (0.10, 0.30, 0.70, 0.90):                      # recessed panels under sills
        u = -5.4 + t * 10.0
        s.box(u - 0.55, u + 0.55, -11.74, -11.6, 1.2, 1.62, "trim")
    # Broken pediment + urn ABOVE the entry arch, clear of the fanlight.
    s.box(-1.95, -0.85, -12.05, -11.6, 5.22, 5.52, "trim")
    s.box(0.05, 1.15, -12.05, -11.6, 5.22, 5.52, "trim")
    s.column(-0.4, -11.88, 5.22, 5.82, r=0.16, mat="trim")   # urn in pediment gap
    s.box(-0.62, -0.18, -12.1, -11.66, 5.82, 5.98, "trim")   # urn cap
    s.box(-6.3, 6.6, 14.4, 15.3, 3.35, 3.52, "roof")        # loading platform canopy
    s.box(-6.0, 6.3, 14.4, 15.1, 0, 0.35, "trim")            # loading platform
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Parapet/entablature 6.4 m over raised basement, truncated hipped tile roof to 8.15 m set behind parapet (stage 5), chimneys 9.3 m (photo proportion; Overture height 5.51 m); rear vestibule 4.2 m.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True,
                              "heldReason": "pending-rejudge (stage 5 fix round); named match ca2fb6fd, footprint salient+vestibule match nomination; anchor unverified"}))
