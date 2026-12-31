#!/usr/bin/env python3
"""Honoka'a United Methodist Church (100001413). Evidence: Single-story 1927 church, stated 26x78 ft, corrugated-metal hipped roof, open eaves/exposed rafter tails, post-and-pier with vertical-slat apron, shiplap siding, Gothic + round-arched openings, square flat-roof bell tower with paired round-arch ventilators and cross near Hilo end of makai side, enclosed lanai/veranda arcade of 4 round arches on makai side, nave 23x26 ft with 3 Gothic windows/side, 30x32 ft hall, 16x23 ft library with lava-rock fireplace/chimney. Photos in Text PDF viewed (front, tower, veranda, sides, aerial, plan). Photos PDF placeholder.
Local frame u at -20 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "100001413"; NAME = "Honoka'a United Methodist Church"
GERS = "94de2938-d777-4ba6-8e1a-19416429786f"
FOOTPRINTS=[
 {'gersId': '94de2938-d777-4ba6-8e1a-19416429786f', 'version': 2, 'outline': [[-155.4665526, 20.0783547], [-155.4665884, 20.0783667], [-155.4666391, 20.0782336], [-155.4664578, 20.0781727], [-155.4664502, 20.0781929], [-155.4663953, 20.0781745], [-155.4663662, 20.0782509], [-155.4664286, 20.0782718], [-155.4664147, 20.0783083], [-155.46649, 20.0783336], [-155.4664829, 20.0783523], [-155.4665455, 20.0783733], [-155.4665526, 20.0783547]]},
]
ANG = -20; EAVE = 3.9; TOTAL = 7.9
WALL = [0.72, 0.82, 0.72, 1]; ROOF = [0.78, 0.8, 0.78, 1]
ACCENT = [0.18, 0.3, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-155.466484275, 20.078282108333333)
WKB = "0103000000010000000d000000a4dbb7ffed6e63c0e6fcb90d0f1434402dd6cb4aee6e63c06f980dd70f1434401e311fb5ee6e63c0c772011e07143440da7ee838ed6e63c0a5f0452003143440ce46f828ed6e63c087472c73041434404210d6b5ec6e63c093e1783e03143440b71ecf78ec6e63c0f06140400814344069ddabfbec6e63c0f532e59e09143440f55b85deec6e63c05f8143030c14344027bd6f7ced6e63c08e2dbaab0d14344095f48b6ded6e63c0fe1076e50e1434401213d4f0ed6e63c02d61c84510143440a4dbb7ffed6e63c0e6fcb90d0f143440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform, P,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Massing / roof

    # ONE hipped roof system (stage-5 judge fix): the stepped Overture
    # outline traces the nomination plan/aerial and the stated rooms
    # (30x32 ft hall alone) contradict the 26x78 ft summary rectangle,
    # so the outline is kept and the roofs merged -- common eave 3.7 m,
    # common ridge height 5.8 m on a common ridge line v=-2.75, the
    # nave/chancel hip continuing the hall hip (chancel is "under an
    # extension of the main roof"). See README stage-5 note.
    s.walls(-13.4,6.7,-10.6,5.1,0,3.7)           # hall/library block (Waipio)
    s.roof_hip(-13.4,6.7,-10.6,5.1,3.7,5.8,inset=5.0,over=0.55)
    s.walls(5.9,12.8,-8.0,0.9,0,3.7)             # nave/chancel block (Hilo)
    # Nave hip with ridge along u on the hall ridge line (custom quads;
    # roof_hip would turn its ridge across v, recreating two roofs).
    _e,_r,_vm=3.7,5.8,-2.75
    s.B.roof_quad("roof",(s.T(5.35,-8.55),_e),(s.T(13.35,-8.55),_e),
                  (s.T(11.3,_vm),_r),(s.T(8.0,_vm),_r))
    s.B.roof_quad("roof",(s.T(13.35,1.45),_e),(s.T(5.35,1.45),_e),
                  (s.T(8.0,_vm),_r),(s.T(11.3,_vm),_r))
    s.B.g.triangle("roof",P(s.T(13.35,-8.55),_e),P(s.T(13.35,1.45),_e),
                   P(s.T(11.3,_vm),_r))
    s.B.g.triangle("roof",P(s.T(5.35,1.45),_e),P(s.T(5.35,-8.55),_e),
                   P(s.T(8.0,_vm),_r))
    s.walls(-9.5,-2.5,5.1,7.3,0,3.0)             # enclosed veranda/lanai, makai
    s.roof_shed_v(-9.5,-2.5,5.1,7.55,3.55,3.0,over=0.12)
    # Tower shrunk to photo/vestibule proportions (7x10 ft vestibule):
    # 2.1x3.05 m to 7.0 m, cross within the 7.9 m total (below).
    s.box(-2.4,-0.3,3.2,6.25,0,7.0,"wall")       # square bell tower over vestibule
    s.box(-2.58,-0.12,3.02,6.43,7.0,7.2,"trim")  # flat tower cap

    # Openings / features

    veranda=((-9.5,7.3),(-2.5,7.3)); naveN=((5.9,0.9),(12.8,0.9)); naveS=((12.8,-8.0),(5.9,-8.0))
    hallN=((-13.4,5.1),(6.7,5.1)); hallS=((6.7,-10.6),(-13.4,-10.6))
    # Veranda arcade: Waipio-most bay (t=0.14) is the OPEN entry bay per
    # text (five steps, not jalousie-filled); other three jalousie arches.
    s.win(veranda,0.14,1.35,0.7,2.75,"arch",mat="wall")
    for t in (0.38,0.62,0.86):
        s.win(veranda,t,1.35,0.7,2.75,"arch")    # jalousie-filled bays
    s.steps(veranda,0.14,w=1.5,top=0.75,n=5)     # five steps to open bay
    # Double doorway in mauka wall of the open bay, into the library.
    s.win(((-9.5,5.1),(-2.5,5.1)),0.14,1.4,0.75,2.9,"door")
    for u in (7.6,9.6,11.6):
        s.win(naveN,(u-5.9)/6.9,1.05,1.0,3.25,"gothic")
        s.win(naveS,(12.8-u)/6.9,1.05,1.0,3.25,"gothic")
    s.win(hallN,0.78,1.05,1.0,3.1,"gothic")      # hall makai Gothic window
    for i in range(5):                            # mauka clerestory hoppers
        s.win(hallS,0.18+i*0.13,0.95,2.35,3.15)
    # Library: 6/6 windows flanking the fireplace on the Waipio end wall
    # (chimney centred v=-2.5, windows v=-4.3/-0.7).
    libEnd=((-13.4,-10.6),(-13.4,5.1))
    s.win(libEnd,0.401,0.95,1.1,2.9); s.win(libEnd,0.631,0.95,1.1,2.9)
    # Chancel/conservatory at the Hilo end: Gothic chancel window centred
    # on the end wall, conservatory sliding window + five-panel door on
    # the same wall, and a conservatory sliding window on the mauka wall.
    hiloEnd=((12.8,-8.0),(12.8,0.9))
    s.win(hiloEnd,0.5,1.0,1.0,3.25,"gothic")
    s.win(hiloEnd,0.73,1.2,1.2,2.4)
    s.win(hiloEnd,0.27,0.95,0.75,2.85,"door")
    s.steps(hiloEnd,0.27,w=1.2,top=0.75,n=4)
    s.win(naveS,(12.8-6.4)/6.9,1.0,1.2,2.4)       # conservatory, mauka wall
    # Front entry: Gothic double door in the vestibule UNDER the tower,
    # aligned with its five steps (was displaced ~7 m onto the hall wall).
    towerF=((-2.4,6.25),(-0.3,6.25))
    s.win(towerF,0.5,1.5,0.75,3.0,"gothic")
    s.win(towerF,0.34,0.5,5.5,6.7,"arch"); s.win(towerF,0.66,0.5,5.5,6.7,"arch")
    s.win(((-0.3,6.25),(-0.3,3.2)),0.5,0.5,5.5,6.7,"arch")
    s.win(((-2.4,3.2),(-2.4,6.25)),0.5,0.5,5.5,6.7,"arch")
    s.steps(towerF,0.5,w=1.8,top=0.75,n=5)

    # Materials / refinement

    # Vertical-slat apron in dark green (accent), not tan trim; slat gaps
    # are below library resolution, colour/height carry the reading.
    s.band(-13.4,6.7,-10.6,5.1,0,0.8,mat="accent",off=0.06)
    s.band(5.9,12.8,-8.0,0.9,0,0.8,mat="accent",off=0.06)
    s.band(-9.5,-2.5,5.1,7.3,0,0.8,mat="accent",off=0.06)
    s.band(-2.4,-0.3,3.2,6.25,6.7,7.0,mat="trim",off=0.08)
    s.box(-1.39,-1.31,6.25,6.38,0.75,2.9,"trim")  # double-door centre stile
    # Exposed rafter tails under the open eaves, both long elevations.
    s.brackets(hallN,3.7,n=18); s.brackets(hallS,3.7,n=18)
    s.brackets(naveN,3.7,n=7); s.brackets(naveS,3.7,n=7)
    # Cross shrunk to photo proportion, within the 7.9 m total height.
    s.box(-1.42,-1.28,4.65,4.79,7.2,7.9,"trim")  # cross, vertical
    s.box(-1.68,-1.02,4.67,4.77,7.62,7.74,"trim")# cross, horizontal
    # Lava-rock library chimney centred on Waipio end wall, truncated
    # with capstone per text, dark stone tone.
    s.chimney(-13.55,-2.5,0,4.5,w=1.0,mat="accent")

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.9 m / total 7.9 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
