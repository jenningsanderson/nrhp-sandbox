#!/usr/bin/env python3
"""Mount View (Brooks-Yonkee House), 610 S Jefferson St, Sheridan (97001534).
Evidence: nomination Section 7 (pp.7-13) and Nov 1996 Photos viewed.
Stage-5 fix round (HELD stage 3, mean 2.6, pending re-judge).
1911-12 Prairie School 2.5-storey light-tan brick house, approx 46 ft
square, reddish rock-faced ashlar foundation ~3 ft, red asphalt low
hipped roof with extended boxed eaves (off-white soffit, forest-green
molding, paired brackets at corners only), small iron finial, four
corbelled paneled brick chimneys with sandstone caps at their
documented positions (south exterior east of the French doors, west
exterior near the south end, north exterior east of the porte
cochere, north side-slope west of centre), stepped-brick stringer
below the cornice, ballroom windows below the cornice on every side,
raised brick surrounds/keystones/sandstone sills (trim), a porch on
each side: east two-storey hipped porch 11.5x19 ft (open portico,
Tuscan stone pillars, brick half-walls with stone caps, five
sandstone steps, enclosed sleeping porch with paired screened
windows over forest-green panels), south enclosed sun porch 14x19 ft
(five south / three west windows, French doors onto its roof), west
enclosed entry porch 11x23 ft, north flat-roofed porte cochere
14x17 ft on square brick piers with ashlar bases and forest-green
arched panels on three sides, triple stacked windows above it.
Carriage house (30x70 ft, 1.5 storey, tan brick, ashlar foundation,
red hipped roof, central cupola, hipped dormers, chimney near south
end) and storage/chicken house (19.5x11 ft, one storey, hipped roof,
north of the carriage house / NW of the house) are now modelled at
documented dimensions centred in their candidate outlines
2b6fd843 (u -34.3..-22.3, v 0.6..22.9) and 930e3daa
(u -22.7..-16.6, v 26.2..31.1) respectively; both outlines are
somewhat oversize versus the documented plans. Match: e301be6e
named 'Mount View', 2.9 m from NRHP point; its 505 m2 outline
remains oversize vs documented body+porches (~290 m2),
footprintProblem too-big retained; the documented plan is centred
on the unverified anchor and is not claimed as a footprint fit.
u=east, v=north, facade east. No arguments; candidate.gltf stage 5."""
FOOTPRINTS=[
 {'gersId': 'e301be6e-67c2-4e03-81d2-3c093e21fb65', 'version': 2, 'outline': [[-106.961866, 44.791597], [-106.9621879, 44.7916046], [-106.9621933, 44.7914257], [-106.961866, 44.7914218], [-106.961866, 44.791597]]},
 {'gersId': '2b6fd843-2232-4c71-b038-45b28033243c', 'version': 3, 'outline': [[-106.962316, 44.791518], [-106.9623101, 44.7917178], [-106.9624469, 44.7917198], [-106.96245, 44.791614], [-106.9624592, 44.7916141], [-106.962462, 44.7915202], [-106.962316, 44.791518]]},
 {'gersId': '930e3daa-02ce-4f47-a9b9-7a4ee1b2b265', 'version': 3, 'outline': [[-106.9623161, 44.7917914], [-106.9623139, 44.7917496], [-106.9622389, 44.7917517], [-106.9622412, 44.7917935], [-106.9623161, 44.7917914]]},
]
import math, sys
from pathlib import Path

REF = "97001534"; NAME = "Mount View"
GERS = "e301be6e-67c2-4e03-81d2-3c093e21fb65"
ANG = 0; EAVE = 8.6; TOTAL = 9.9
WALL = [0.72, 0.58, 0.42, 1]; ROOF = [0.48, 0.24, 0.17, 1]
ACCENT = [0.13, 0.3, 0.2, 1]; TEXTURE = "brick"  # accent=forest-green panels/molding
ANCHOR = (-106.9620283, 44.791512275)
WKB = "01030000000100000005000000994869368fbd5ac04d4eed0c53654640d8c68e7c94bd5ac07c2eae4c536546408afb349394bd5ac0615bf56f4d654640994869368fbd5ac0b52b3e4f4d654640994869368fbd5ac0b52b3e4f4d654640994869368fbd5ac04d4eed0c53654640"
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
    s.B.c = s.T(0, 0)
    # Main house: 46 ft square, low Prairie hip, extended boxed eaves.
    s.walls(-7.0, 7.0, -7.0, 7.0, 0, EAVE)
    s.band(-7.0, 7.0, -7.0, 7.0, 8.36, 8.58, mat="trim", off=1.0)  # boxed eave fascia, off-white
    s.band(-7.0, 7.0, -7.0, 7.0, 8.14, 8.36, mat="accent", off=0.92)  # green molding
    s.roof_hip(-7.0, 7.0, -7.0, 7.0, EAVE, TOTAL, inset=5.4, over=1.1)
    for (u, v) in ((-7.55, -7.55), (7.55, -7.55), (-7.55, 7.55), (7.55, 7.55)):
        for d in (-0.28, 0.28):                                   # paired brackets, corners only
            s.box(u + d - 0.09, u + d + 0.09, v - 0.09, v + 0.09, 7.75, 8.36, "trim")
            s.box(u - 0.09, u + 0.09, v + d - 0.09, v + d + 0.09, 7.75, 8.36, "trim")
    s.cone(0.0, 0.0, 0.09, TOTAL, TOTAL + 0.65, mat="accent", seg=8)  # iron finial, photo scale
    # Four paneled brick chimneys at documented positions, stone caps.
    def chimney(u, v, h1, w=0.9):
        s.box(u - w / 2, u + w / 2, v - w / 2, v + w / 2, 0, h1, "wall")
        s.box(u - w / 2 - 0.07, u + w / 2 + 0.07, v - w / 2 - 0.07, v + w / 2 + 0.07,
              h1 - 0.85, h1 - 0.55, "roof")                       # corbelled/paneled band
        s.box(u - w / 2 - 0.11, u + w / 2 + 0.11, v - w / 2 - 0.11, v + w / 2 + 0.11,
              h1 - 0.16, h1, "trim")                              # sandstone cap
    chimney(3.6, -7.35, 10.55)                                    # south, east of French doors
    chimney(-7.35, -4.6, 10.55)                                   # west, near south end
    chimney(4.1, 7.35, 10.55)                                     # north, east of porte cochere
    chimney(-1.6, 3.4, 10.75)                                     # north side-slope, west of centre
    # East two-storey porch: open portico below, sleeping porch above.
    s.walls(7.0, 10.5, -2.9, 2.9, 3.9, 7.6)                       # sleeping porch
    s.roof_hip(7.0, 10.5, -2.9, 2.9, 7.6, 8.55, inset=1.7, over=0.55)
    s.box(7.0, 10.5, -2.9, 2.9, 0, 0.85, "trim")                  # portico deck
    s.box(7.0, 10.5, -2.9, 2.9, 3.62, 3.9, "trim")                # portico ceiling slab
    for v in (-2.62, 2.62):                                       # square brick corner piers
        s.box(10.02, 10.5, v - 0.26, v + 0.26, 0.85, 3.62, "wall")
        s.box(7.0, 10.5, v - 0.16, v + 0.16, 0.85, 1.8, "wall")   # brick half-walls, side returns
        s.box(7.0, 10.55, v - 0.21, v + 0.21, 1.8, 1.94, "trim")  # stone caps
    for v in (-1.55, 1.55):                                       # Tuscan stone pillars
        s.column(10.18, v, 0.85, 3.62, r=0.23, mat="trim")
        s.box(9.9, 10.46, v - 0.28, v + 0.28, 0.85, 1.05, "trim")
        s.box(9.9, 10.46, v - 0.28, v + 0.28, 3.35, 3.62, "trim")
    SP = ((10.5, -2.9), (10.5, 2.9))                              # paired screened windows
    for t in (0.17, 0.39, 0.61, 0.83):
        s.win(SP, t, 0.95, 5.05, 7.3, mat="roof")
    s.seg((10.5, -2.9), (10.5, 2.9), 3.9, 5.05, "accent", off=0.04)  # green panels below
    for seg in (((7.0, 2.9), (10.5, 2.9)), ((10.5, -2.9), (7.0, -2.9))):
        s.win(seg, 0.5, 1.6, 5.05, 7.3, mat="roof")
        s.seg(seg[0], seg[1], 3.9, 5.05, "accent", off=0.04)
    # South sun porch / west entry porch / north porte cochere.
    s.walls(-2.9, 2.9, -11.3, -7.0, 0, 3.6)
    s.roof_hip(-2.9, 2.9, -11.3, -7.0, 3.6, 4.55, inset=2.0, over=0.5)
    for (u, v) in ((-2.65, -11.05), (2.65, -11.05)):              # brick corner piers
        s.box(u - 0.26, u + 0.26, v - 0.26, v + 0.26, 0, 3.6, "wall")
    s.walls(-10.35, -7.0, -0.5, 6.5, 0, 3.5)
    s.roof_hip(-10.35, -7.0, -0.5, 6.5, 3.5, 4.45, inset=1.6, over=0.5)
    s.box(-2.6, 2.6, 7.0, 11.3, 3.55, 3.95, "roof")               # porte flat roof
    s.box(-2.75, 2.75, 6.9, 11.45, 3.35, 3.58, "trim")            # boxed cornice
    for (u, v) in ((-2.35, 10.9), (2.35, 10.9)):                  # brick piers, ashlar bases
        s.box(u - 0.26, u + 0.26, v - 0.26, v + 0.26, 0, 3.55, "wall")
        s.box(u - 0.34, u + 0.34, v - 0.34, v + 0.34, 0, 0.9, "roof")
    for seg in (((-2.6, 11.3), (2.6, 11.3)), ((2.6, 7.0), (2.6, 11.3)),
                ((-2.6, 11.3), (-2.6, 7.0))):                     # green arched panels, 3 sides
        s.seg(seg[0], seg[1], 2.55, 3.35, "accent", off=0.03)
        s.win(seg, 0.5, 1.7, 2.5, 3.4, "arch", mat="accent")
    # Openings, per-elevation patterns from Section 7.
    def keystone(seg, t, h):                                      # sandstone keystone/sill emphasis
        a, b = seg; u = a[0] + (b[0] - a[0]) * t; v = a[1] + (b[1] - a[1]) * t
        s.box(u - 0.13, u + 0.13, v - 0.13, v + 0.13, h, h + 0.3, "trim")
    E = ((7.0, -7.0), (7.0, 7.0))                                 # east facade symmetrical
    for t in (0.16, 0.84):
        s.win(E, t, 1.05, 0.25, 1.05, mat="roof")                 # basement
        s.win(E, t, 1.05, 1.7, 3.6, mat="roof"); keystone(E, t, 3.62)
        s.win(E, t, 1.05, 4.7, 6.5, mat="roof"); keystone(E, t, 6.52)
        s.win(E, t, 0.95, 7.55, 8.25, mat="roof")                 # ballroom, in line
    s.win(E, 0.5, 1.25, 0.85, 3.15, "door", mat="accent")         # main entrance
    for t in (0.435, 0.565):                                      # sidelights + transom
        s.win(E, t, 0.42, 1.0, 2.9, mat="roof")
    s.win(E, 0.5, 1.7, 3.2, 3.55, mat="roof")
    S = ((-7.0, -7.0), (7.0, -7.0))                               # south house windows
    s.win(S, 0.86, 1.0, 1.7, 3.6, mat="roof"); keystone(S, 0.86, 3.62)   # east of sun porch
    s.win(S, 0.86, 1.0, 4.7, 6.5, mat="roof")
    for t in (0.09, 0.155, 0.22):                                 # west triple groupings, both floors
        s.win(S, t, 0.78, 1.7, 3.6, mat="roof")
        s.win(S, t, 0.78, 4.7, 6.5, mat="roof")
    keystone(S, 0.155, 3.62); keystone(S, 0.155, 6.52)
    s.win(S, 0.44, 1.0, 4.7, 6.5, mat="roof")                     # centred above sun porch
    s.win(S, 0.60, 1.35, 4.45, 6.55, "door", mat="accent")        # French doors to porch roof
    for t in (0.16, 0.5, 0.84):                                   # south ballroom row
        s.win(S, t, 0.9, 7.55, 8.25, mat="roof")
    for i in range(5):                                            # sun porch 5 south windows
        s.win(((-2.9, -11.3), (2.9, -11.3)), 0.12 + i * 0.19, 0.85, 1.15, 3.25, mat="roof")
    s.seg((-2.9, -11.36), (2.9, -11.36), 0.45, 1.1, "trim", off=0.03)  # recessed panels below
    for i in range(3):                                            # sun porch 3 west windows
        s.win(((-2.9, -7.0), (-2.9, -11.3)), 0.2 + i * 0.3, 0.85, 1.15, 3.25, mat="roof")
    s.win(((2.9, -11.3), (2.9, -7.0)), 0.5, 1.0, 0.85, 3.0, "door", mat="accent")
    for t in (0.28, 0.72):                                        # flanking windows, east side
        s.win(((2.9, -11.3), (2.9, -7.0)), t, 0.7, 1.4, 2.9, mat="roof")
    W = ((-7.0, 7.0), (-7.0, -7.0))                               # west rear
    for t, w in ((0.14, 1.0), (0.36, 0.65), (0.58, 1.15), (0.82, 1.0)):  # 2nd, N to S
        s.win(W, t, w, 4.7, 6.5, mat="roof")
    for t in (0.62, 0.82):                                        # 1st dining windows
        s.win(W, t, 1.0, 1.7, 3.6, mat="roof"); keystone(W, t, 3.62)
    s.win(W, 0.94, 0.85, 1.7, 3.6, mat="roof")                    # south of entry porch
    for t, w in ((0.25, 0.8), (0.5, 1.0), (0.75, 0.8)):           # ballroom 4-5-4 lights
        s.win(W, t, w, 7.55, 8.25, mat="roof")
    s.win(((-10.35, 6.5), (-10.35, -0.5)), 0.5, 1.1, 0.4, 2.9, "door", mat="accent")
    for t in (0.25, 0.75):
        s.win(((-10.35, 6.5), (-10.35, -0.5)), t, 1.1, 1.3, 2.9, mat="roof")
    s.win(((-10.35, -0.5), (-7.0, -0.5)), 0.5, 1.1, 1.3, 2.9, mat="roof")  # casements N/S sides
    s.win(((-7.0, 6.5), (-10.35, 6.5)), 0.5, 1.1, 1.3, 2.9, mat="roof")
    N = ((7.0, 7.0), (-7.0, 7.0))                                 # north
    for t in (0.78, 0.9):                                         # west of porte, 1st + smaller 2nd
        s.win(N, t, 1.0, 1.7, 3.6, mat="roof"); keystone(N, t, 3.62)
        s.win(N, t, 0.85, 4.7, 6.3, mat="roof")
    for t, w in ((0.08, 1.0), (0.2, 0.65), (0.3, 1.0)):           # other 2nd, E to W
        s.win(N, t, w, 4.7, 6.5, mat="roof")
    s.win(N, 0.1, 1.0, 1.7, 3.6, mat="roof")
    for t in (0.44, 0.5, 0.56):                                   # triple stacked above porte
        s.win(N, t, 0.58, 4.55, 6.05, mat="roof")
        s.win(N, t, 0.58, 6.3, 7.8, mat="roof")
    s.win(N, 0.5, 1.1, 0.4, 2.9, "door", mat="accent")            # side entrance
    for t in (0.42, 0.58):
        s.win(N, t, 0.55, 1.7, 3.4, mat="roof")
    s.win(N, 0.16, 0.75, 7.55, 8.25, mat="roof")                  # ballroom 3-light east
    s.win(N, 0.84, 0.95, 7.55, 8.25, mat="roof")                  # ballroom 4-light west
    # Reddish ashlar foundation, stepped-brick stringer, steps.
    s.band(-7.0, 7.0, -7.0, 7.0, 0, 0.9, mat="roof", off=0.09)
    s.band(-2.9, 2.9, -11.3, -7.0, 0, 0.9, mat="roof", off=0.08)
    for i, off in enumerate((0.05, 0.09, 0.13)):                  # three-course stepped stringer
        s.band(-7.0, 7.0, -7.0, 7.0, 7.18 + i * 0.13, 7.31 + i * 0.13, mat="wall", off=off)
    s.steps(((10.5, -2.9), (10.5, 2.9)), 0.5, w=2.4, top=0.85, n=5)  # five sandstone steps
    # --- Carriage house, documented 30x70 ft centred in 2b6fd843 ---
    cu, cv = -28.3, 11.75
    s.walls(cu - 4.57, cu + 4.57, cv - 10.67, cv + 10.67, 0, 4.6)
    s.band(cu - 4.57, cu + 4.57, cv - 10.67, cv + 10.67, 0, 0.85, mat="roof", off=0.08)
    s.roof_hip(cu - 4.57, cu + 4.57, cv - 10.67, cv + 10.67, 4.6, 7.3, inset=4.3, over=0.65)
    s.walls(cu - 1.1, cu + 1.1, cv - 1.1, cv + 1.1, 6.9, 8.5)     # central cupola
    s.pyramid(cu, cv, 1.45, 1.45, 8.5, 9.5, mat="roof")
    s.cone(cu, cv, 0.05, 9.5, 10.2, mat="accent", seg=6)          # lightning rod
    for seg in (((cu + 1.1, cv - 1.1), (cu + 1.1, cv + 1.1)), ((cu - 1.1, cv + 1.1), (cu - 1.1, cv - 1.1)),
                ((cu - 1.1, cv - 1.1), (cu + 1.1, cv - 1.1)), ((cu + 1.1, cv + 1.1), (cu - 1.1, cv + 1.1))):
        s.win(seg, 0.5, 1.1, 7.15, 8.3, mat="roof")
    s.dormer(cu + 3.9, cv, "E", 4.7, w=1.7, h=1.5, depth=1.5)     # facade dormer over main entrance
    s.dormer(cu - 1.1, cv - 9.9, "S", 4.7, w=1.4, h=1.4, depth=1.4)  # joined south dormers
    s.dormer(cu + 1.1, cv - 9.9, "S", 4.7, w=1.4, h=1.4, depth=1.4)
    s.dormer(cu - 3.9, cv - 1.5, "W", 4.7, w=1.8, h=1.5, depth=1.5)  # west dormers
    s.dormer(cu - 3.9, cv - 7.5, "W", 4.7, w=1.2, h=1.3, depth=1.3)
    s.dormer(cu, cv + 9.9, "N", 4.7, w=1.9, h=1.5, depth=1.5)     # north dormer
    chimney(cu + 1.8, cv - 8.2, 8.1, w=0.8)                       # side-slope chimney near south end
    CE = ((cu + 4.57, cv - 10.67), (cu + 4.57, cv + 10.67))       # east facade
    s.win(CE, 0.5, 2.6, 0.1, 3.1, "door", mat="accent")           # twin-leaf main entrance
    s.win(CE, 0.16, 0.95, 0.9, 2.9, mat="roof")                   # south window
    s.win(CE, 0.68, 1.1, 0.1, 2.7, "door", mat="accent")          # north entry opening
    s.box(cu + 4.57, cu + 4.72, cv + 6.9, cv + 9.7, 0.05, 2.9, "roof")  # modern garage door, north end
    for t in (0.32, 0.68):                                        # south entrances
        s.win(((cu - 4.57, cv - 10.67), (cu + 4.57, cv - 10.67)), t, 1.05, 0.1, 2.6, "door", mat="accent")
    CW = ((cu - 4.57, cv + 10.67), (cu - 4.57, cv - 10.67))       # west rear
    for t in (0.16, 0.3, 0.44):
        s.win(CW, t, 1.0, 1.5, 3.1, mat="roof")
    s.seg((cu - 4.65, cv + 1.3), (cu - 4.65, cv - 1.3), 0.4, 3.0, "accent", off=0.03)  # bricked carriage entry
    s.win(CW, 0.88, 0.9, 1.3, 2.9, mat="roof")
    s.seg((cu - 1.3, cv + 10.75), (cu + 1.3, cv + 10.75), 0.4, 3.0, "accent", off=0.03)  # bricked north entry
    # --- Storage/chicken house, documented 19.5x11 ft in 930e3daa ---
    su, sv = -19.65, 28.65
    s.walls(su - 2.97, su + 2.97, sv - 1.68, sv + 1.68, 0, 2.6)
    s.band(su - 2.97, su + 2.97, sv - 1.68, sv + 1.68, 0, 0.6, mat="roof", off=0.07)
    s.roof_hip(su - 2.97, su + 2.97, sv - 1.68, sv + 1.68, 2.6, 3.8, inset=1.9, over=0.45)
    SS = ((su - 2.97, sv - 1.68), (su + 2.97, sv - 1.68))         # south facade
    s.win(SS, 0.5, 1.0, 0.1, 2.2, "door", mat="accent")
    for t in (0.18, 0.82):
        s.win(SS, t, 0.8, 1.1, 2.1, mat="roof")
    for t in (0.18, 0.82):                                        # north windows, no E/W openings
        s.win(((su + 2.97, sv + 1.68), (su - 2.97, sv + 1.68)), t, 0.85, 1.1, 2.1, "arch", mat="roof")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Tan brick 2.5-storey, foundation 0.9 m, eave 8.6 m, low hipped ridge 9.9 m, chimneys 10.55-10.75 m, from 46 ft square plan and Nov 1996 photo proportion; carriage/storage houses modelled; stage-5 fix, HELD pending re-judge.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "HELD stage3 mean 2.6; stage5 pending-rejudge: carriage/storage modelled on candidates 2b6fd843/930e3daa at documented dims, main outline e301be6e oversize too-big retained, anchor unverified"}))
