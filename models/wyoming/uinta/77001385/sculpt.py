#!/usr/bin/env python3
"""Uinta County Courthouse (77001385), Courthouse Square, Evanston.
Evidence: nomination Section 7 + Photos 1-2 viewed. Three stages: 1873
jail 16x36.4 ft inside, 1874 courthouse 54x40.4 ft High Victorian
Italianate (stilted segmental arches, low-pitched roof, overscaled
cornice/brackets), 1910 two-story brick addition 32.6x60.4 ft at front
(west) end, Georgian Revival: strict symmetry, classical pedimented
portico with Ionic columns/entablature, corbelled brick quoins with
egg-and-dart caps, semicircular fanlight over entrance, hipped roof
covered with ceramic tiles, sandstone columns/capitals/sills.
Match: top candidate a45dc557 point-in + exact name, score 115, BUT
footprint 3546 m2 merges the whole courthouse-square complex (public
safety building, firehouse etc. around the square). Courthouse modelled
only, in the NW sub-rectangle of the outline (u -11.2..10.1, v 11.8..27.6,
21.3x15.8 m, vs documented ~22.2 m total length); rest flagged.
Local u NE, v NW; front (west) end = -u, south face = v-low side.
Origin = merged footprint ring vertex-mean (anchor unverified)."""
FOOTPRINTS=[
 {'gersId': 'a45dc557-0b45-4594-a0ed-57a796c40667', 'version': 2, 'outline': [[-110.9648404, 41.2664811], [-110.9649691, 41.2665658], [-110.9651408, 41.2664287], [-110.9650013, 41.2663319], [-110.9650603, 41.2662916], [-110.9652078, 41.2662997], [-110.9652776, 41.2662513], [-110.9648913, 41.2659791], [-110.9647894, 41.2660799], [-110.9647009, 41.2660315], [-110.9646231, 41.2661021], [-110.9645399, 41.2660436], [-110.9642449, 41.2663017], [-110.9644434, 41.2664206], [-110.9643871, 41.266469], [-110.9647438, 41.2666847], [-110.9648243, 41.2666303], [-110.9648162, 41.2665073], [-110.9648404, 41.2664811]]},
]
import math, sys
from pathlib import Path
REF="77001385"; NAME="Uinta County Courthouse"
GERS="a45dc557-0b45-4594-a0ed-57a796c40667"
ANG=48.0; EAVE=8.2; TOTAL=9.9
WALL=[0.52, 0.32, 0.24, 1]; ROOF=[0.34, 0.32, 0.33, 1]; ACCENT=[0.15, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-110.9648074736842,41.26633584210526)
WKB="0103000000010000001300000003f7f2f1bfbd5bc045c07c0d1ca24440a389c10dc2bd5bc0b59d00d41ea244404202ebddc4bd5bc09f9bec551aa244403d06d094c2bd5bc0d630e82917a24440c0ca468cc3bd5bc08a99d8d715a2444006b6eff6c5bd5bc0a137cb1b16a24440ede3b21bc7bd5bc03d02c98514a244407a6c70c7c0bd5bc0b3f5679a0ba24440c2210a1cbfbd5bc0bd4ffae70ea24440fefad7a8bdbd5bc0581af8510da24440d5dd8662bcbd5bc0ce7234a20fa24440fa8b8f05bbbd5bc0b2a778b70da244406db53d30b6bd5bc0422f922c16a24440f475cf70b9bd5bc087fdf9111aa24440cbcbab84b8bd5bc0ec32fca71ba244403381c75cbebd5bc0fa6b68b922a24440b6b86baebfbd5bc0b44f11f120a24440aa69728cbfbd5bc098d244e91ca2444003f7f2f1bfbd5bc045c07c0d1ca24440"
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
    s.B.c = s.T(-0.5, 19.7)

    # Stage 5 (judge fixes 1-4): 1910 Georgian Revival addition gets flat-
    # lintel rectangular windows, lower/differentiated ceramic-tile hip
    # (ROOF now grey-brown, distinct from brick), solid pedimented Ionic
    # portico (2 columns + pilasters, Photo 1); 1874 original keeps stilted
    # segmental arches, lower eave/roof, overscaled bracketed cornice.
    # Merged-footprint placement unchanged (judge fix 4b skipped: needs a
    # rematch/coordinator decision, not geometry).
    s.walls(-11.2, -1.3, 11.8, 27.6, 0, 8.2)
    s.roof_hip(-11.2, -1.3, 11.8, 27.6, 8.2, 9.9, inset=5.6, over=0.35)
    s.walls(-1.3, 10.1, 12.9, 26.5, 0, 7.2)
    s.roof_hip(-1.3, 10.1, 12.9, 26.5, 7.2, 8.55, inset=6.0, over=0.4)
    # Portico: platform, 2 Ionic columns, pilasters, entablature, solid
    # triangular pediment attached to the facade, wide steps.
    s.box(-13.1, -11.0, 16.2, 23.2, 0, 0.7, "trim")
    for v in (17.1, 22.3):
        s.column(-12.65, v, 0.7, 6.9, r=0.37)
    for v in (16.45, 22.95):
        s.box(-11.45, -11.05, v - 0.28, v + 0.28, 0.7, 6.9, "trim")  # pilasters
    s.box(-13.2, -10.9, 16.1, 23.3, 6.9, 7.7, "trim")       # entablature
    s.B.g.triangle("trim", P(s.T(-13.2, 16.1), 7.7), P(s.T(-13.2, 23.3), 7.7),
                   P(s.T(-13.2, 19.7), 9.05))               # pediment face
    s.B.g.triangle("trim", P(s.T(-10.9, 23.3), 7.7), P(s.T(-10.9, 16.1), 7.7),
                   P(s.T(-10.9, 19.7), 9.05))
    s.B.roof_quad("roof", (s.T(-13.2, 16.1), 7.7), (s.T(-10.9, 16.1), 7.7),
                  (s.T(-10.9, 19.7), 9.05), (s.T(-13.2, 19.7), 9.05))
    s.B.roof_quad("roof", (s.T(-10.9, 23.3), 7.7), (s.T(-13.2, 23.3), 7.7),
                  (s.T(-13.2, 19.7), 9.05), (s.T(-10.9, 19.7), 9.05))
    s.steps(((-13.1, 17.9), (-13.1, 21.5)), 0.5, w=3.6, top=0.7, n=4)

    # Openings: strict front symmetry, fanlight door centre; rectangular
    # flat-lintel windows on the 1910 addition, arches only on 1874 block.
    s.win(((-11.2, 18.35), (-11.2, 21.05)), 0.5, 1.7, 0.7, 3.9, "arch")  # fanlight door
    for v in (14.6, 24.8):
        s.win(((-11.2, v - 0.85), (-11.2, v + 0.85)), 0.5, 1.3, 1.35, 3.85)
        s.win(((-11.2, v - 0.85), (-11.2, v + 0.85)), 0.5, 1.3, 4.75, 7.25)
    s.win(((-11.2, 18.85), (-11.2, 20.55)), 0.5, 1.3, 4.75, 7.25)
    for u in (-8.5, -4.5):                                   # 1910 sides: rectangular
        for vv in (11.8, 27.6):
            s.win(((u - 0.85, vv), (u + 0.85, vv)), 0.5, 1.3, 1.35, 3.85)
            s.win(((u - 0.85, vv), (u + 0.85, vv)), 0.5, 1.3, 4.75, 7.25)
    for u in (1.5, 5.0, 8.5):                                # 1874 sides: arched
        for vv in (12.9, 26.5):
            s.win(((u - 0.85, vv), (u + 0.85, vv)), 0.5, 1.3, 1.25, 3.7, "arch")
            s.win(((u - 0.85, vv), (u + 0.85, vv)), 0.5, 1.3, 4.35, 6.8, "arch")
    for v in (16.5, 19.7, 22.9):                             # 1874 rear: arched
        s.win(((10.1, v - 0.85), (10.1, v + 0.85)), 0.5, 1.3, 1.25, 3.7, "arch")
        s.win(((10.1, v - 0.85), (10.1, v + 0.85)), 0.5, 1.3, 4.35, 6.8, "arch")

    # Refinement: cornice/belt/water-table, sandstone sills, integrated
    # quoin strips with egg-and-dart caps, brackets on original cornice.
    s.band(-11.2, -1.3, 11.8, 27.6, 7.75, 8.2, mat="trim", off=0.14)
    s.band(-1.3, 10.1, 12.9, 26.5, 6.75, 7.2, mat="trim", off=0.18)
    s.band(-11.2, 10.1, 11.8, 27.6, 0, 0.65, mat="trim", off=0.07)
    s.band(-11.2, -1.3, 11.8, 27.6, 4.2, 4.45, mat="trim", off=0.08)
    for v in (14.6, 24.8):
        s.seg((-11.2, v - 0.95), (-11.2, v + 0.95), 1.18, 1.33, mat="trim", off=0.1)
        s.seg((-11.2, v - 0.95), (-11.2, v + 0.95), 4.58, 4.73, mat="trim", off=0.1)
    for v in (11.8, 27.6):                                   # integrated quoins
        s.box(-11.42, -10.98, v - 0.24, v + 0.24, 0.65, 7.75, "trim")
        s.box(-11.5, -10.9, v - 0.34, v + 0.34, 7.45, 7.78, "trim")  # cap
        for h in (2.3, 4.0, 5.7):
            s.box(-11.48, -10.92, v - 0.3, v + 0.3, h, h + 0.32, "trim")
    s.brackets(((-1.0, 12.72), (9.8, 12.72)), 6.75, n=14)
    s.brackets(((9.8, 26.68), (-1.0, 26.68)), 6.75, n=14)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "1910 addition eave 8.2 m, tile hip ridge 9.9 m, portico pediment 9.05 m; original block eave 7.2 m (photo proportions, two stories).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"pending-rejudge",
                 "heldReason":"stage-3 judge HELD; stage-5 fix round pending rejudge; anchor unverified (see README/JUDGE)"}))
