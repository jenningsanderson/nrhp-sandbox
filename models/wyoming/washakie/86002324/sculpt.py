#!/usr/bin/env python3
"""Ten Sleep Mercantile / Ten Sleep Hardware, Second and Pine Sts,
Ten Sleep (86002324). Evidence: Section 7 + addendum, Photos 1 (front,
view N) and 3 (west side) viewed. 1905 two-storey balloon-frame stucco/
clapboard store, tall narrow deep rectangle, stepped recessed double-door
entrance with sidelights, fixed display windows + kickplates + clerestory
transom, corrugated shed awning, 3 upper facade windows, bracketed cornice,
stepped side parapets following single-pitch roof rising to front, east
hooded stair, west 3 upper windows, rear 2 windows + door, chimney mid-west
flat asphalt roof. Match: top candidate 58c3e6ba (141.5 m2 L, wider than
deep, at NRHP point) REJECTED; reassigned to name-matched 8304e790
('Ten Sleep Mercantile', 206.4 m2, 9.8 x 21.0 m narrow-deep) whose centroid
44.034260,-107.449668 matches published location 44.034255,-107.449671
exactly; NRHP point is ~147 m NW in error. Front faces south (-v).
u=east, v=north. No arguments; writes candidate.gltf. No generator."""
FOOTPRINTS=[
 {'gersId': '8304e790-9da4-4f27-a09e-10f1d8df09ed', 'version': 2, 'outline': [[-107.449607, 44.034355], [-107.449729, 44.034355], [-107.449729, 44.0341651], [-107.449607, 44.0341651], [-107.449607, 44.034355]]},
]
import math, sys
from pathlib import Path

REF = "86002324"; NAME = "Ten Sleep Mercantile"
GERS = "8304e790-9da4-4f27-a09e-10f1d8df09ed"
ANG = 0; EAVE = 7.2; TOTAL = 8.7
WALL = [0.88, 0.84, 0.76, 1]; ROOF = [0.42, 0.4, 0.38, 1]
ACCENT = [0.2, 0.19, 0.17, 1]; TEXTURE = "clapboard"
ANCHOR = (-107.4496558, 44.03427904)
WKB = "010300000001000000050000005f43705cc6dc5ac01fbaa0be6504464005c4245cc8dc5ac01fbaa0be6504464005c4245cc8dc5ac01195a1855f0446405f43705cc6dc5ac01195a1855f0446405f43705cc6dc5ac01fbaa0be65044640"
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
    # shed_v_step large: single continuous roof/awning quads (stage-5 fix:
    # segmented awning gablets were panel-step artefacts).
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4, shed_v_step=30.0)
    s.B.c = s.T(-1.0, -2.1)
    # Massing: narrow-deep 9.8 x 21.0 m block, front parapet S, shed roof to rear.
    s.walls(-5.9, 3.9, -12.6, 8.4, 0, EAVE)
    s.seg((-5.9, -12.6), (3.9, -12.6), EAVE, TOTAL, "wall")       # tall front facade/parapet
    for i in range(5):                                            # stepped side parapets + caps
        v0 = -12.6 + i * 4.2; h = TOTAL - i * 0.32
        s.box(-6.05, -5.75, v0, v0 + 4.2, EAVE, h, "wall")
        s.box(3.75, 4.05, v0, v0 + 4.2, EAVE, h, "wall")
        s.box(-6.12, -5.68, v0, v0 + 4.2, h - 0.12, h + 0.04, "trim")
        s.box(3.68, 4.12, v0, v0 + 4.2, h - 0.12, h + 0.04, "trim")
    s.roof_shed_v(-5.9, 3.9, -12.6, 8.4, 8.35, 7.05, over=0.15)   # single-pitch asphalt roof
    # Single continuous corrugated shed awning over storefront + tie rods.
    s.roof_shed_v(-5.9, 3.9, -14.15, -12.6, 3.8, 4.32, over=0.08)
    for u in (-5.2, -2.6, 0.0, 2.6, 3.4):
        s.box(u - 0.03, u + 0.03, -14.12, -14.06, 3.82, 4.3, "trim")  # awning hangers at front edge
    # Storefront: stepped recessed double door with sidelights.
    s.box(-2.35, 0.35, -12.95, -12.6, 0, 3.25, "accent")          # dark recess reveal
    s.win(((-5.9, -12.95), (3.9, -12.95)), 0.5, 1.7, 0.18, 3.05, "door")  # double door in recess
    for t in (0.385, 0.615):
        s.win(((-5.9, -12.95), (3.9, -12.95)), t, 0.42, 0.5, 2.9)  # sidelights
    s.box(-2.5, 0.5, -13.35, -12.9, 0, 0.18, "trim")              # entrance step 1
    s.box(-2.35, 0.35, -13.15, -12.9, 0, 0.34, "trim")            # entrance step 2
    for t in (0.16, 0.84):                                        # fixed display windows
        s.win(((-5.9, -12.6), (3.9, -12.6)), t, 2.7, 0.78, 3.02)
        # ornamented kickplate: pale panel + recessed dark rectangle (proud boxes, no z-fight)
        cu = -5.9 + 9.8 * t
        s.box(cu - 1.35, cu + 1.35, -12.7, -12.6, 0.1, 0.72, "trim")
        s.box(cu - 1.05, cu + 1.05, -12.76, -12.7, 0.24, 0.58, "accent")
    # Clerestory transom: distinct divided band above display windows/door.
    for t in (0.12, 0.27, 0.42, 0.58, 0.73, 0.88):
        s.win(((-5.9, -12.6), (3.9, -12.6)), t, 1.25, 3.28, 3.82)
    s.seg((-5.9, -12.6), (3.9, -12.6), 3.9, 4.05, "trim", off=0.06)  # transom head band
    # Upper windows: modest double-hung sash (shortened stage 5), regular bays.
    for t in (0.22, 0.5, 0.78):
        s.win(((-5.9, -12.6), (3.9, -12.6)), t, 0.95, 5.3, 6.95)   # facade x3
    for t in (0.2, 0.5, 0.8):
        s.win(((-5.9, -12.6), (-5.9, 8.4)), t, 0.95, 5.3, 6.9)     # west upper x3
    s.win(((-5.9, -12.6), (-5.9, 8.4)), 0.9, 0.85, 2.2, 3.4)        # west small lower rear
    for t in (0.3, 0.65):
        s.win(((3.9, -12.6), (3.9, 8.4)), t, 0.95, 5.3, 6.9)        # east upper band x2
        s.win(((3.9, 8.4), (-5.9, 8.4)), t, 1.0, 4.8, 6.45)         # rear x2
    s.win(((3.9, 8.4), (-5.9, 8.4)), 0.82, 1.05, 0.15, 2.5, "door")  # rear door
    s.win(((3.9, -12.6), (3.9, 8.4)), 0.92, 1.0, 0.15, 2.45, "door")  # east rear ground door
    # East hooded stair (stage-5 rebuild): continuous enclosed stair along
    # east elevation, ground door at south foot, sloped hood roof rising
    # north to a second-storey landing/door. Solid enclosed volume, no
    # floating head or detached steps.
    s.box(3.9, 5.05, 0.8, 6.9, 0, 1.0, "wall")                    # enclosed stair base
    # sloped east cheek wall (triangle prism side) + west side against building
    for u in (5.05, 3.95):
        s.B.g.triangle("wall", P(s.T(u, 0.8), 1.0), P(s.T(u, 6.9), 1.0), P(s.T(u, 6.9), 5.5))
        s.B.g.triangle("wall", P(s.T(u, 0.8), 1.0), P(s.T(u, 6.9), 5.5), P(s.T(u, 0.8), 2.35))
    s.box(3.9, 5.05, 5.9, 6.9, 1.0, 5.5, "wall")                  # landing head volume
    # hood roof: single sloped quad over the flight + flat cap over landing
    s.B.roof_quad("roof", (s.T(3.8, 0.65), 2.5), (s.T(5.2, 0.65), 2.5),
                  (s.T(5.2, 6.05), 5.72), (s.T(3.8, 6.05), 5.72))
    s.box(3.8, 5.2, 5.85, 7.05, 5.5, 5.72, "roof")
    s.win(((5.05, 0.8), (5.05, 6.9)), 0.1, 0.95, 0.15, 2.1, "door")   # stair foot door (east)
    s.win(((3.9, 5.9), (3.9, 6.9)), 0.5, 0.95, 3.55, 5.35, "door")  # 2nd-storey door into building at landing
    s.win(((5.05, 0.8), (5.05, 6.9)), 0.93, 0.7, 4.1, 5.1)  # landing window in east cheek
    for t in (0.38, 0.62):                                        # small stair windows in cheek
        s.win(((5.05, 0.8), (5.05, 6.9)), t, 0.6, 2.2 + t * 2.2, 3.1 + t * 2.2)
    # Bracketed cornice/frieze (strengthened), watertable, dark west base, chimney.
    s.band(-5.9, 3.9, -12.6, -12.4, 8.02, 8.52, mat="trim", off=0.2)
    s.seg((-5.9, -12.6), (3.9, -12.6), 7.82, 8.02, "trim", off=0.1)   # frieze band
    for i in range(9):                                            # cornice brackets
        u = -5.35 + i * 1.09
        s.box(u - 0.11, u + 0.11, -12.92, -12.6, 7.55, 8.05, "trim")
    s.band(-5.9, 3.9, -12.6, 8.4, 0.55, 0.8, mat="trim", off=0.07)    # wooden watertable
    s.seg((-5.9, -12.6), (-5.9, 8.4), 0, 2.1, "accent", off=0.05)     # dark west lower band (Photo 3)
    s.seg((-5.9, -12.6), (-5.9, 8.4), 2.1, 2.28, "trim", off=0.07)    # cap strip over dark band
    s.chimney(-4.6, -1.0, 7.3, 8.9, w=0.75, mat="accent")             # mid-west roof chimney
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Storefront 4.0 m, upper storey to parapet 8.7 m at front stepping to 7.2 m rear, from Photos 1/3 proportion.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=3, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "pending-rejudge after stage-5 fix round; reassigned to exact-name 8304e790 by name+published-coordinate+narrow-deep size convergence, anchor unverified"}))
