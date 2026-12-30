#!/usr/bin/env python3
"""St. Paul's Episcopal Church (80004057), 10th and Sage Sts, Evanston.
Evidence: nomination Section 7 + Photos (front, west side, rectory)
viewed. Carpenter Gothic 1884-85, wood frame, beveled drop siding,
shingled gabled roof, lancet stained-glass windows, tracery bargeboards,
bell tower atop intersecting gables of side narthex with octagonal
witches cap and rectangular louver windows at its base, quatrefoil
cutouts in narthex gables, apse with hipped/angled corners, one large
central lancet + two smaller flanking, opposite end three lancets below
large quatrefoil window, bracketed bargeboards, stick-style cutouts.
Match: REASSIGNED -- top candidate c16d5b1c (point-in, 210.8 m2, SE
cluster with rectory) rejected; named candidate 5596cdbd (Overture name
exact, 174 m2, 38.8 m NW) accepted on name + external exact-location
convergence (949 Sage St listing at 41.266069,-110.967665, on this
footprint). Local u NE (apse +u, front gable -u), v NW (narthex/tower
+v side). Origin = footprint ring vertex-mean."""
FOOTPRINTS=[
 {'gersId': '5596cdbd-8f4e-417f-ae5a-f397b5785ab0', 'version': 1, 'outline': [[-110.9676862, 41.2660295], [-110.9677801, 41.266092], [-110.9679195, 41.2659751], [-110.967823, 41.2659226], [-110.9676862, 41.2660295]]},
]
import math, sys
from pathlib import Path
REF="80004057"; NAME="St. Paul's Episcopal Church"
GERS="5596cdbd-8f4e-417f-ae5a-f397b5785ab0"
ANG=48.0; EAVE=4.6; TOTAL=15.25
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.54, 0.52, 0.49, 1]; ACCENT=[0.25, 0.35, 0.45, 1]; TEXTURE="clapboard"
ANCHOR=(-110.967779,41.26600974)
WKB="0103000000010000000500000098721992eebd5bc0b82231410da244400ecef11bf0bd5bc016dd7a4d0fa24440486aa164f2bd5bc07106da780ba244404354e1cff0bd5bc0372273c009a2444098721992eebd5bc0b82231410da24440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(-2.0, 1.0)

    # Stage 5 (judge fixes 1-3): slender raised tower with a distinct
    # rectangular-louver stage and lighter shingled spire (ROOF greyer),
    # explicit angled apse, enlarged quatrefoil grouping, tracery
    # bargeboards + cutout brackets, narthex quatrefoil cutouts.
    # Reassigned-GERS confirmation (fix 4) is the coordinator's, skipped.
    s.walls(-10.7, 4.3, -3.7, 3.4, 0, 4.6)
    s.roof_gable(-10.7, 4.3, -3.7, 3.4, 4.6, 7.8, axis="u", over=0.35)
    s.prism([(4.3, -3.7), (6.8, -2.2), (6.8, 1.9), (4.3, 3.4)], 0, 4.3,
            mat="wall", cap="roof")                          # angled apse
    s.pyramid(5.2, -0.15, 1.7, 3.4, 4.3, 6.3)
    s.walls(-10.7, -5.2, 3.4, 6.2, 0, 3.8)
    s.roof_gable(-10.7, -5.2, 3.4, 6.2, 3.8, 6.1, axis="v", over=0.3)
    s.cyl(-7.9, 4.8, 1.22, 5.0, 8.35, mat="wall", seg=8)    # slender tower
    s.cyl(-7.9, 4.8, 1.34, 7.15, 7.38, mat="trim", seg=8)   # louver-stage sill ring
    s.cyl(-7.9, 4.8, 1.38, 8.3, 8.55, mat="trim", seg=8)    # spire eave ring
    s.cone(-7.9, 4.8, 1.42, 8.5, 14.5, seg=8)               # witches cap
    s.box(-7.97, -7.83, 4.73, 4.87, 14.5, 15.25, "trim")    # cross finial post
    s.box(-7.97, -7.83, 4.55, 5.05, 14.88, 15.02, "trim")   # cross bar

    # Openings: front three lancets + large quatrefoil grouping (central
    # disc + four lobes, Photo 5), side lancets, apse lancets (large
    # central, two smaller flanking), tower louvers, narthex door.
    for v in (-2.3, -0.15, 2.0):
        s.win(((-10.7, v - 0.55), (-10.7, v + 0.55)), 0.5, 0.95, 1.5, 4.35, "gothic")
    s.win(((-10.7, -0.95), (-10.7, 0.65)), 0.5, 1.55, 4.95, 6.5, "disc")
    for dv, dh in ((-0.92, 0.0), (0.92, 0.0), (0.0, 0.92), (0.0, -0.92)):
        s.win(((-10.7, -0.15 + dv - 0.4), (-10.7, -0.15 + dv + 0.4)), 0.5, 0.8,
              5.72 + dh - 0.4, 5.72 + dh + 0.4, "disc")
    for u in (-7.5, -3.8, -0.1, 3.2):
        s.win(((u - 0.55, -3.7), (u + 0.55, -3.7)), 0.5, 0.95, 1.5, 4.0, "gothic")
    for u in (-2.5, 1.2, 3.6):
        s.win(((u + 0.55, 3.4), (u - 0.55, 3.4)), 0.5, 0.95, 1.5, 4.0, "gothic")
    s.win(((6.8, -1.3), (6.8, 1.0)), 0.5, 1.35, 1.2, 4.15, "gothic")
    s.win(((5.45, -3.3), (6.8, -2.2)), 0.5, 0.85, 1.5, 3.8, "gothic")
    s.win(((6.8, 1.9), (5.45, 3.0)), 0.5, 0.85, 1.5, 3.8, "gothic")
    s.win(((-8.6, 6.2), (-7.2, 6.2)), 0.5, 1.15, 0.2, 2.7, "door")
    s.win(((-10.7, 4.1), (-10.7, 5.5)), 0.5, 0.9, 1.6, 3.4, "gothic")
    for (a, b) in (((-8.95, 4.8), (-7.9, 5.85)), ((-6.85, 5.85), (-7.9, 4.8)),
                   ((-8.95, 4.8), (-7.9, 3.75)), ((-6.85, 3.75), (-7.9, 4.8))):
        s.win((a, b), 0.5, 0.62, 7.45, 8.25)                # rectangular louvers

    # Refinement: foundation/eaves bands, tracery bargeboards along the
    # front and narthex gable slopes with cutout brackets at the eaves,
    # quatrefoil cutouts in both narthex gables, corner boards.
    s.band(-10.7, 4.3, -3.7, 3.4, 0, 0.55, mat="trim", off=0.07)
    s.band(-10.7, 4.3, -3.7, 3.4, 4.35, 4.6, mat="trim", off=0.09)
    def barge(u_face, v0, v1, eave, ridge):
        vm = (v0 + v1) / 2
        for va, vb in ((v0, vm), (v1, vm)):
            s.B.g.quad("trim", P(s.T(u_face, va), eave - 0.32),
                       P(s.T(u_face, vb), ridge - 0.32),
                       P(s.T(u_face, vb), ridge), P(s.T(u_face, va), eave))
            s.box(u_face - 0.09, u_face + 0.09, va - 0.09, va + 0.09,
                  eave - 0.75, eave - 0.05, "trim")          # cutout bracket
    barge(-11.02, -3.95, 3.65, 4.62, 7.82)                  # front gable
    s.win(((-8.65, 6.2), (-7.15, 6.2)), 0.5, 1.05, 4.3, 5.35, "disc")
    s.win(((-10.7, 4.05), (-10.7, 5.55)), 0.5, 0.95, 4.25, 5.2, "disc")
    s.box(-10.85, -10.55, -0.32, -0.08, 7.55, 8.35, "trim")  # gable cross post
    s.box(-10.85, -10.55, -0.55, 0.15, 7.95, 8.12, "trim")   # gable cross bar
    for (u, v) in ((-10.7, -3.7), (4.3, -3.7), (-10.7, 6.2), (-5.2, 6.2),
                   (6.8, -2.2), (6.8, 1.9)):
        s.box(u - 0.13, u + 0.13, v - 0.13, v + 0.13, 0, 4.3, "trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Nave eave 4.6 m, ridge 7.8 m, slender octagonal tower/louver stage to 8.5 m, witches-cap spire + cross to 15.25 m (photo proportions).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"pending-rejudge",
                 "heldReason":"stage-3 judge HELD; stage-5 fix round pending rejudge; anchor unverified (see README/JUDGE)"}))
