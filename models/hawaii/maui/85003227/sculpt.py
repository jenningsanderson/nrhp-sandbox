#!/usr/bin/env python3
"""Makawao Union Church, Baldwin Ave, Paia (85003227). Evidence read/seen:
nomination Section 7 + Photo #1 (looking N at entrance, 1981). 1917 C.W. Dickey
Gothic church, reinforced concrete with lichen lava-rock veneer, essentially
cruciform; massive Norman tower to one side of nave/transept juncture,
crenelated, octagonal crenelated turret, Gothic-arched belfry louvers, Seth
Thomas clock dials on three faces, terra-cotta opening frames/banding/buttress
caps, main entry in tower with corbelled Gothic arch + oak double doors,
stained-glass nave windows with terra-cotta tracery, Tudor slate gable roof,
overhanging eaves, diminutive shed dormers. Match: sole candidate b6dbb482
point-in-footprint but 1431 m2 merged complex (church + 1914 L-shaped frame
community hall + additions); church modelled only, in the NW arm of the
footprint, hall not modelled - flagged held. Local frame u NE along nave,
v NW; tower on SE side (v<0) of crossing, entry facing SE. Sculpt origin =
footprint ring vertex-mean anchor, model offset CV=+13 into NW arm.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'b6dbb482-0030-4118-8e38-b4685ed961e0', 'version': 4, 'outline': [[-156.350799, 20.892305], [-156.350807, 20.892276], [-156.350598, 20.892229], [-156.350589, 20.892265], [-156.350559, 20.892308], [-156.350659, 20.892369], [-156.35072, 20.892383], [-156.350707, 20.89243], [-156.350737, 20.892448], [-156.350703, 20.892496], [-156.350699, 20.892514], [-156.350668, 20.892557], [-156.350795, 20.892635], [-156.35078, 20.892692], [-156.350913, 20.892773], [-156.350927, 20.892776], [-156.351082, 20.892555], [-156.350976, 20.89249], [-156.35099, 20.892437], [-156.350916, 20.892392], [-156.350833, 20.892372], [-156.350843, 20.892332], [-156.350799, 20.892305]]},
]
import math, sys
from pathlib import Path

REF = "85003227"; NAME = "Makawao Union Church"
GERS = "b6dbb482-0030-4118-8e38-b4685ed961e0"
ANG = 50; EAVE = 5.2; TOTAL = 17.5
WALL = [0.37, 0.34, 0.31, 1]; ROOF = [0.34, 0.38, 0.44, 1]  # dark lichen lava rock / slate
ACCENT = [0.14, 0.18, 0.22, 1]; TEXTURE = "stone"
ANCHOR = (-156.3507869130435, 20.89244952173913)
WKB = "01030000000100000017000000060fd3be398b63c0aa0eb9196ee43440a7069acf398b63c075012f336ce4344060014c19388b63c0f48aa71e69e43440cc2a6c06388b63c08d5da27a6be43440310a82c7378b63c08cf50d4c6ee434408a213999388b63c0d7f6764b72e43440b3412619398b63c0a181583673e434404eefe2fd388b63c023f8df4a76e43440e90fcd3c398b63c07061dd7877e434407e737ff5388b63c092cf2b9e7ae43440adf71bed388b63c0de3829cc7be434401ff818ac388b63c0ddd0949d7ee4344036936fb6398b63c0d44334ba83e43440e882fa96398b63c09d66817687e43440b857e6ad3a8b63c076c075c58ce43440128942cb3a8b63c059a7caf78ce43440db8651103c8b63c09ce1067c7ee43440ca3505323b8b63c0cd0182397ae434402367614f3b8b63c088bd50c076e4344095f430b43a8b63c0483657cd73e4344071ab20063a8b63c0baddcb7d72e43440fa60191b3a8b63c09d2cb5de6fe43440060fd3be398b63c0aa0eb9196ee43440"
CU, CV = 0.0, 13.0  # model centre offset in uv from footprint vertex-mean anchor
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
    s.B.c = s.T(0, 0)  # opening offsets outward from model centre, not footprint centroid
    # Stage 1 massing: cruciform nave (u NE) + transept arms, Norman tower
    # SE of crossing. Church only; merged hall (SE arm) not modelled.
    s.walls(-12, 12, -5.5, 5.5, 0, EAVE)                      # nave/chancel
    s.walls(0, 8, -9.5, -5.5, 0, EAVE, sides="SEW")           # SE transept arm
    s.walls(0, 8, 5.5, 9.5, 0, EAVE, sides="NEW")             # NW transept arm
    s.roof_gable(-12, 12, -5.5, 5.5, EAVE, 8.6, axis="u", over=0.55, gable="wall")
    s.roof_gable(0, 8, -9.5, 9.5, EAVE, 8.2, axis="v", over=0.5, gable="wall")
    s.walls(-6.5, 0.5, -12.5, -5.5, 0, 14.6)                  # Norman tower 7x7
    s.box(-7.0, 1.0, -13.0, -5.0, 14.6, 15.1, "wall")         # tower parapet slab
    for i in range(6):                                        # crenellations
        u = -6.4 + i * 1.35
        s.box(u, u + 0.65, -13.0, -12.55, 15.1, 15.75, "wall")
        s.box(u, u + 0.65, -5.45, -5.0, 15.1, 15.75, "wall")
        v = -12.4 + i * 1.35
        s.box(-7.0, -6.55, v, v + 0.65, 15.1, 15.75, "wall")
        s.box(0.55, 1.0, v, v + 0.65, 15.1, 15.75, "wall")
    s.cyl(-6.2, -12.2, 1.3, 12.5, 16.95, "wall", seg=8)       # crenelated octagonal turret, SW corner (no cap)
    s.cyl(-6.2, -12.2, 1.42, 16.95, 17.1, "trim", seg=8)      # turret parapet ring
    for k in range(8):                                         # turret merlons
        a = k * math.pi / 4; cu_, cv_ = -6.2 + 1.24 * math.cos(a), -12.2 + 1.24 * math.sin(a)
        s.box(cu_ - 0.27, cu_ + 0.27, cv_ - 0.27, cv_ + 0.27, 17.1, TOTAL, "wall")
    for cu_, cv_ in ((-6.5, -12.5), (0.5, -12.5), (-6.5, -5.5), (0.5, -5.5)):
        s.box(cu_ - 0.55, cu_ + 0.55, cv_ - 0.55, cv_ + 0.55, 0, 9.5, "wall")  # corner buttresses
        s.box(cu_ - 0.7, cu_ + 0.7, cv_ - 0.7, cv_ + 0.7, 9.5, 10.1, "trim")    # terra-cotta caps
    # Openings/features: tower entry, clock dials, belfry louvers, lancets.
    s.win(((-6.5, -12.5), (0.5, -12.5)), 0.5, 2.5, 0, 3.9, "gothic")   # main entry arch, terra-cotta frame
    s.win(((-6.5, -12.5), (0.5, -12.5)), 0.5, 1.95, 0, 3.45, "door")   # oak double doors
    for seg in (((-6.5, -12.5), (0.5, -12.5)), ((0.5, -12.5), (0.5, -5.5)),
                ((-6.5, -5.5), (-6.5, -12.5))):
        s.win(seg, 0.5, 2.15, 6.25, 8.4, "disc", mat="trim")             # pale skeleton clock dials, 3 faces
        s.win(seg, 0.5, 0.42, 7.12, 7.54, "disc")                       # clock centre
        for t in (0.33, 0.67):
            s.win(seg, t, 1.1, 10.95, 14.0, "gothic")                   # paired belfry louvers
            for h in (11.7, 12.35, 13.0):                               # pale louver slats
                s.B.poly(s.T(*seg[0]), s.T(*seg[1]), t, 0.82, [(-.5, h), (.5, h), (.5, h + 0.1), (-.5, h + 0.1)], "trim", 0.13)
    s.win(((-6.5, -12.5), (0.5, -12.5)), 0.78, 0.55, 4.6, 5.9)         # small tower window (photo)
    for t in (0.28, 0.5, 0.72):                                         # 3 tall lancets, chancel gable
        s.win(((12, -5.5), (12, 5.5)), t, 1.15, 1.1, 6.9, "gothic")
        s.win(((-12, 5.5), (-12, -5.5)), t, 1.0, 1.3, 5.6, "gothic")   # nave W gable lancets
    for v, sgn in ((-5.5, -1), (5.5, 1)):                               # nave side stained glass
        seg = ((-12, v), (0, v)) if sgn < 0 else ((0, v), (-12, v))
        for t in (0.2, 0.5, 0.8):
            s.win(seg, t, 1.35, 1.4, 4.6, "gothic")
    s.win(((0, -9.5), (8, -9.5)), 0.5, 1.6, 1.2, 5.9, "gothic")        # transept gable windows
    s.win(((8, 9.5), (0, 9.5)), 0.5, 1.6, 1.2, 5.9, "gothic")
    for u in (-8.5, -3.5, 9.5):                                         # diminutive shed dormers
        s.box(u - 0.55, u + 0.55, -4.6, -3.7, 6.1, 6.85, "wall")
        s.roof_shed_v(u - 0.65, u + 0.65, -4.75, -3.6, 6.85, 7.25, over=0.08)
        s.win(((u - 0.55, -4.6), (u + 0.55, -4.6)), 0.5, 0.6, 6.25, 6.8)  # dormer vent
    # Materials/refinement: terra-cotta banding, eave trim, entry steps.
    s.band(-6.5, 0.5, -12.5, -5.5, 5.85, 6.2, mat="trim", off=0.09)    # tower band below clock
    s.band(-6.5, 0.5, -12.5, -5.5, 10.55, 10.9, mat="trim", off=0.09)  # tower band below belfry
    s.band(-12, 12, -5.5, 5.5, 4.95, 5.25, mat="trim", off=0.07)       # eave band
    s.band(-12, 12, -5.5, 5.5, 0, 0.5, mat="trim", off=0.06)           # terrace/plinth edge
    s.steps(((-6.5, -12.5), (0.5, -12.5)), 0.5, w=3.2, top=0.55, n=3)  # entry steps
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Nave eave 5.2 m / slate ridge 8.6 m, tower parapet 14.6 m, turret 17.5 m from Photo #1 proportion; Overture height 3.93 m is merged-complex mean, not used.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "HELD (stage-5 fix applied); merged 1431m2 footprint (church+1914 hall), church only modelled in NW arm, hall omitted; anchor unverified"}))
