#!/usr/bin/env python3
"""Pickering House (100003596), 116 S. Main St., Wolfeboro.
Evidence: text+embedded photos/figures (Photos PDF not digitized). ca1813 Federal tavern/house complex, 4 components in one footprint: main 2.5-story 5x3-bay clapboard block south, high granite foundation, gable roof two interior brick end chimneys, 1870s 1-story Italianate porch wrapping S/E/W with square chamfered columns/scroll brackets, center double door, 5 regularly spaced 2/2 sash above porch; ca1843 2-story rear ell north flush east; ca1870 2.5-story NE ell parallel to main with intersecting-gable pediment + double-arch Italianate window south slope, enclosed former porch band of 5 windows; ca1813 3x5-bay gable-front bank barn NE, standing-seam metal roof, large sliding double doors + 48-lite transom south, closed pediment 3 windows + fanlight, 6/6 sash, 2017 lean-tos E/W. Embedded historic photos/figures viewed.
MATCH confident: a522e581-1725-4f16-af8c-4375eb9fbe40 v2 score 90.0 dist 0.0m area 584.7m2 name=None evidence=['point-in-footprint', 'dist 0.0m']. Overture 2026-12-16.0. Anchor = primary footprint ring vertex-mean, never NRHP point [-71.20910126999996, 43.58459160900003].
Frame: u at 0deg from east, v 90deg CCW; explicit dimensions in build(), no generator."""
import math, sys
from pathlib import Path
REF="100003596"; NAME="Pickering House"; GERS="a522e581-1725-4f16-af8c-4375eb9fbe40"
ANG=0; EAVE=6.8; TOTAL=9.4
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.34, 0.34, 0.36, 1]; ACCENT=[0.2, 0.24, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-71.20894780714285, 43.584718942857144)
FOOTPRINTS=[{'gersId': 'a522e581-1725-4f16-af8c-4375eb9fbe40', 'version': 2, 'outline': [[-71.2090973, 43.5846643], [-71.2091458, 43.5846713], [-71.2091555, 43.5845711], [-71.2089686, 43.5845553], [-71.2089613, 43.5847065], [-71.2088472, 43.584703], [-71.2088472, 43.5847241], [-71.2087016, 43.5847171], [-71.2086846, 43.5848577], [-71.2088303, 43.5848683], [-71.2088424, 43.5848032], [-71.2090439, 43.5848032], [-71.2090536, 43.5847118], [-71.20909, 43.5847083], [-71.2090973, 43.5846643]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000a44ba4d961cd51c0c2d19f47d6ca454021c610a562cd51c074345882d6ca4540d311c0cd62cd51c0e757ce39d3ca454005b9d5bd5fcd51c00b1a44b5d2ca45404c68379f5fcd51c01ba19fa9d7ca45401d77a5c05dcd51c0c16f438cd7ca45401d77a5c05dcd51c06e57433dd8ca4540dda7f45d5bcd51c0bbf48a02d8ca4540720ba7165bcd51c02a28fb9ddcca45407d3ac3795dcd51c0ca7be6f6dcca4540298183ac5dcd51c04f4ccdd4daca4540697baaf960cd51c04f4ccdd4daca45401cc7592261cd51c0eb4a15d6d7ca4540ecfa05bb61cd51c09219b9b8d7ca4540a44ba4d961cd51c0c2d19f47d6ca4540",-71.20894780714285,43.584718942857144)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-16.2,-1.8,-17.6,-6.0,0,6.8)  # main block, south facade v=-17.6
    s.roof_gable(-16.2,-1.8,-17.6,-6.0,6.8,9.4,axis='u',over=0.35)
    s.walls(-8.2,-1.8,-6.0,1.0,0,6.2)  # ca1843 rear ell
    s.roof_gable(-8.2,-1.8,-6.0,1.0,6.2,8.6,axis='v',over=0.3)
    s.walls(-8.2,8.7,1.0,9.2,0,6.8)  # ca1870 NE ell (stage5: overlaps barn wall, no gap)
    s.roof_gable(-8.2,8.7,1.0,9.2,6.8,9.2,axis='u',over=0.35)
    s.walls(8.6,20.6,-0.2,15.8,0,6.6)  # barn, gable front south
    s.roof_gable(8.6,20.6,-0.2,15.8,6.6,10.2,axis='v',over=0.35)

    F=((-16.2,-17.6),(-1.8,-17.6))
    for t in (0.12,0.31,0.5,0.69,0.88): s.win(F,t,0.95,4.1,6.2)
    for t in (0.12,0.31,0.69,0.88): s.win(F,t,0.95,1.3,3.4)
    s.win(F,0.5,1.5,0.9,3.5,'door')
    for seg in (((-16.2,-6.0),(-16.2,-17.6)),((-1.8,-17.6),(-1.8,-6.0))):
        for t in (0.2,0.5,0.8):
            s.win(seg,t,0.9,1.3,3.4); s.win(seg,t,0.9,4.1,6.2)
        s.win(seg,0.5,0.75,7.3,8.6)
    ES=((-8.2,1.0),(8.4,1.0))  # NE ell south
    for t in (0.14,0.3,0.46,0.62,0.8): s.win(ES,t,0.95,1.2,3.2)
    for t in (0.18,0.4,0.62,0.84): s.win(ES,t,0.95,4.1,6.2)
    EN=((8.4,9.2),(-8.2,9.2))
    for t in (0.15,0.35,0.55,0.75,0.9): s.win(EN,t,0.95,1.3,3.4); s.win(EN,t,0.95,4.1,6.2)
    BF=((8.6,-0.2),(20.6,-0.2))  # barn south gable front
    s.win(BF,0.5,3.6,0.6,4.4,'door')  # sliding double doors
    s.win(BF,0.5,3.2,4.6,5.6)  # 48-lite transom band
    for t in (0.14,0.86):
        s.win(BF,t,0.95,1.2,3.2); s.win(BF,t,0.95,4.0,5.9)
    for t in (0.36,0.5,0.64): s.win(BF,t,0.8,7.0,8.6)
    s.win(BF,0.5,0.9,8.8,9.7,'arch')  # pediment fanlight
    for seg in (((20.6,-0.2),(20.6,15.8)),((8.6,15.8),(8.6,-0.2))):
        for t in (0.18,0.42,0.66,0.88):
            s.win(seg,t,0.9,1.4,3.4); s.win(seg,t,0.9,4.2,6.0)

    # stage5: open wraparound porch - sloped shed roofs on regular square columns
    # with scroll brackets on S/W/E, no solid slabs (deck only at floor level)
    s.box(-17.9,-0.1,-19.3,-17.6,0.55,0.9,mat='trim')  # porch deck S
    s.roof_shed_v(-16.9,-1.1,-19.3,-17.6,3.55,3.95,over=0.1)
    s.roof_shed_u(-17.9,-16.2,-17.6,-6.0,3.55,3.95,over=0.1)  # porch roof W
    s.roof_shed_u(-1.8,-0.1,-17.6,1.0,3.95,3.55,over=0.1)  # porch roof E along main+ell
    for u in (-16.5,-14.0,-11.5,-9.0,-6.5,-4.0,-1.5): s.column(u,-19.0,0.9,3.55,0.11)
    for v in (-16.5,-13.5,-10.5,-7.5): s.column(-17.6,v,0.9,3.55,0.11)
    for v in (-16.5,-13.5,-10.5,-7.5,-4.5,-1.5,0.7): s.column(-0.4,v,0.9,3.55,0.11)
    s.brackets(((-16.9,-19.25),(-1.1,-19.25)),3.55,n=14)
    s.brackets(((-17.75,-17.6),(-17.75,-6.0)),3.55,n=10)
    s.brackets(((-0.25,-17.6),(-0.25,1.0)),3.55,n=16)
    s.rail(((-16.5,-19.0),(-10.5,-19.0)),0.9,1.75,n=10); s.rail(((-7.5,-19.0),(-1.5,-19.0)),0.9,1.75,n=10)
    s.steps(((-16.2,-19.3),(-1.8,-19.3)),0.5,w=2.2,top=0.9,n=3)
    # stage5: NE ell true intersecting cross-gable (not a dormer) + double-arch window
    s.roof_gable(-2.2,2.4,1.0,6.2,6.8,9.05,axis='v',over=0.3)
    for t in (0.36,0.64): s.win(((-2.2,0.95),(2.4,0.95)),t,0.8,7.0,8.55,'arch')
    s.chimney(-15.2,-11.8,8.0,10.2,0.9,mat='accent'); s.chimney(-2.8,-11.8,8.0,10.2,0.9,mat='accent')
    s.walls(20.6,21.8,1.0,14.5,0,3.0)  # barn east lean-to (footprint edge)
    s.roof_shed_u(20.6,21.8,1.0,14.5,3.4,2.9,over=0.15)
    s.walls(7.4,8.6,9.4,14.5,0,3.0)  # barn west lean-to, north segment only (NE ell blocks the rest)
    s.roof_shed_u(7.4,8.6,9.4,14.5,2.9,3.4,over=0.15)
    s.band(-16.2,-1.8,-17.6,-6.0,0,0.9,mat='accent',off=0.06)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.4m main (barn ridge 10.2m) from 2.5-story form + photos.",photo_credit="NRHP nomination (see README evidence)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
