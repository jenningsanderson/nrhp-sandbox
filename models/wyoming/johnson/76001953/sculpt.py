#!/usr/bin/env python3
"""St. Luke's Episcopal Church, 178 S. Main, Buffalo (76001953).
Evidence: Section 7/8 + Photo 1 (east front). 1889 red-brick Gothic
Revival, hall added south side pre-WWI, flat pointed arches, exposed
chamfered framework around narthex, bull's-eye window, steeple askew to
main axis surmounted by Celtic cross, dormers lighting nave, stained
glass. Photo: steep diamond-shingle roof, white pointed-arch narthex
porch, open belfry, side dormers, brick chimney west.
Match: top candidate 42092edf named exactly, point-in-footprint,
score 115; footprintProblem: 1026.8 m2 merged outline (church + hall +
later parish buildings north/south/west); historic nave modelled in NE
portion in 15-degree frame (front u=12.7), hall south of nave, rest
unmodelled, split estimated, anchor unverified.
u NE to front, v NW. Origin = footprint ring vertex-mean.
No arguments; writes candidate.gltf beside itself. No generator."""
FOOTPRINTS=[
 {'gersId': '42092edf-7a07-4a4d-bacc-ad27717554f8', 'version': 1, 'outline': [[-106.698013, 44.3445033], [-106.6980536, 44.3446094], [-106.6983585, 44.344544], [-106.6982305, 44.3441966], [-106.6981004, 44.3442199], [-106.6981187, 44.3442707], [-106.697891, 44.3443202], [-106.6979683, 44.3445106], [-106.698013, 44.3445033]]},
]
import math, sys
from pathlib import Path
REF = "76001953"; NAME = "St. Luke's Episcopal Church"
GERS = "42092edf-7a07-4a4d-bacc-ad27717554f8"
ANG = 15; EAVE = 3.9; TOTAL = 15.2
WALL = [0.57, 0.3, 0.23, 1]; ROOF = [0.26, 0.25, 0.27, 1]; ACCENT = [0.3, 0.39, 0.52, 1]; TEXTURE = "brick"
ANCHOR = (-106.69809175, 44.3443968375)
WKB = "01030000000100000009000000b4cbb73eacac5ac09a6e23af182c4640b9b601e9acac5ac075722b291c2c46408d98d9e7b1ac5ac03a048e041a2c464076a4faceafac5ac07b325aa20e2c4640c5d44cadadac5ac0f290ce650f2c4640774e0efaadac5ac04bbcf20f112c46400e4b033faaac5ac0142d2faf122c464043893b83abac5ac00b1060ec182c4640b4cbb73eacac5ac09a6e23af182c4640"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder, [True, 2.4])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(0, 0)

    # Stage 1 massing.
    s.walls(-6.0, 12.7, 0.5, 9.6, 0, 3.9)                # brick nave (split estimated)
    s.roof_gable(-6.0, 12.7, 0.5, 9.6, 3.9, 8.8, axis="u", over=0.4, gable="roof")  # steep diamond-shingle roof + shingled gables (photo)
    s.walls(-6.0, 8.0, -9.0, 0.5, 0, 3.4)                # south parish hall (pre-WWI)
    s.roof_gable(-6.0, 8.0, -9.0, 0.5, 3.4, 5.6, axis="u", over=0.3)
    s.walls(10.9, 13.1, 3.0, 7.1, 0, 3.6, mat="trim")    # WHITE narthex porch, front (photo)
    s.roof_gable(10.9, 13.1, 3.0, 7.1, 3.6, 5.5, axis="u", over=0.25, gable="trim")
    # Steeple on the front ridge, slightly askew (centre v=5.35 vs ridge
    # v=5.05): shingled skirt flaring into the roof, OPEN belfry, steep
    # narrow spire, large Celtic cross (Photo 1 / Section 8).
    s.pyramid(10.3, 5.35, 1.6, 1.6, 8.1, 9.3, mat="roof")   # flared shingled skirt
    s.box(9.65, 10.95, 4.7, 6.0, 9.3, 10.9, "roof")       # dark belfry void
    for cu in (9.55, 11.05):
        for cv in (4.6, 6.1):
            s.column(cu, cv, 9.3, 10.9, r=0.1, mat="trim")   # belfry corner posts
    s.cone(10.3, 5.35, 0.42, 9.6, 10.35, mat="trim", seg=12)  # bell
    s.cone(10.85, 5.35, 0.3, 9.75, 10.4, mat="trim", seg=12)  # second bell
    s.box(9.4, 11.2, 4.45, 6.25, 10.9, 11.12, "trim")       # belfry cornice
    s.pyramid(10.3, 5.35, 1.08, 1.08, 11.12, 13.9, mat="roof")  # steep narrow spire
    # Stage 2 openings/features.
    front = ((12.7, 9.6), (12.7, 0.5))
    s.win(front, 0.5, 1.55, 5.7, 7.25, "disc", mat="trim")       # bull's-eye, white ring in shingled gable
    porch = ((13.1, 7.1), (13.1, 3.0))
    s.win(porch, 0.5, 2.0, 0.1, 3.35, "gothic", mat="accent")  # wide pointed-arch narthex doorway
    for sgn in (-1, 1):  # exposed chamfered framework: diagonal braces flanking door
        tc = 0.5 + sgn * 0.36
        s.B.poly(s.T(*porch[0]), s.T(*porch[1]), tc, 1.15,
                 [(-.42, 0.45), (-.3, 0.45), (.42, 2.55), (.3, 2.55)], "roof", 0.09)
    south = ((12.7, 0.5), (-6.0, 0.5)); north = ((-6.0, 9.6), (12.7, 9.6))
    for t in (0.30, 0.52, 0.74, 0.92):
        s.win(south, t, 1.05, 1.15, 3.35, "gothic")      # flat pointed-arch nave windows
    for t in (0.22, 0.45, 0.68, 0.88):
        s.win(north, t, 1.05, 1.15, 3.35, "gothic")
    hall_s = ((8.0, -9.0), (-6.0, -9.0))
    for t in (0.2, 0.42, 0.64, 0.86):
        s.win(hall_s, t, 1.1, 1.0, 2.9, "arch")
    for du in (2.0, -2.6):  # WHITE-framed pointed dormers, south slope (photo)
        s.walls(du - 0.55, du + 0.55, 0.55, 2.2, 3.85, 5.45, mat="roof", sides="EW")
        s.seg((du - 0.55, 0.55), (du + 0.55, 0.55), 3.85, 5.45, mat="trim")  # white dormer front
        s.roof_gable(du - 0.55, du + 0.55, 0.55, 2.2, 5.45, 6.05, axis="v", over=0.12, gable="trim")
        s.win(((du - 0.55, 0.55), (du + 0.55, 0.55)), 0.5, 0.66, 4.1, 5.3, "gothic")
    # Stage 3 materials/refinement.
    s.box(10.22, 10.38, 5.27, 5.43, 13.9, 15.2, "trim")  # Celtic cross, vertical
    s.box(10.22, 10.38, 4.88, 5.82, 14.62, 14.78, "trim")  # Celtic cross, arm
    for dv, dh, wv, wh in [(0, 0.34, 0.5, 0.1), (0, -0.34, 0.5, 0.1),
                           (-0.3, 0, 0.1, 0.58), (0.3, 0, 0.1, 0.58)]:
        s.box(10.24, 10.36, 5.35 + dv - wv / 2, 5.35 + dv + wv / 2,
              14.7 + dh - wh / 2, 14.4 + dh + wh / 2, "trim")  # Celtic ring
    s.B.disc(s.T(*front[0]), s.T(*front[1]), 0.5, 1.15, 6.475, "accent", 0.11, ring=False)  # bull's-eye glazing
    s.box(12.72, 12.86, 4.98, 5.12, 4.55, 5.25, "trim")   # small white cross below bull's-eye (photo)
    s.box(12.72, 12.86, 4.82, 5.28, 4.95, 5.07, "trim")
    s.band(-6.0, 12.7, 0.5, 9.6, 0, 0.55, mat="trim", off=0.06)  # stone plinth
    for v in (0.5, 9.6):                                 # front buttresses
        s.box(12.25, 13.0, v - 0.35, v + 0.35, 0, 3.2, "wall")
    s.chimney(-5.2, 8.2, 4.2, 9.6, w=0.85, mat="wall")   # west brick chimney (photo)
    s.column(-5.2, 8.2, 9.6, 10.05, r=0.17, mat="trim")  # chimney pot
    s.steps(porch, 0.5, w=2.3, top=0.3, n=2)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Red-brick Gothic Revival nave eave 3.9 m, steep roof ridge 8.8 m, askew steeple + Celtic cross to 15.2 m (photo proportion).')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "pending-rejudge",
                              "heldReason": "stage-5 fix round pending independent re-judge; merged-footprint parish masses unmodelled, nave/hall split estimated (see README)"}))
