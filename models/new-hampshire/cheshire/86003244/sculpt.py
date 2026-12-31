#!/usr/bin/env python3
"""Aldworth Manor (86003244), Harrisville, N side Chesham-Harrisville Rd.
Evidence read/viewed: NPS nomination Text (Section 7/physical description) + Photos PDF
(front/south elevation, distant south view, garden house, carriage house viewed).
1908 stucco Italianate manor (house moved from Worcester, MA): T plan, monumental
2-story south crosspiece facing Monadnock, long 3-story north shank, pronounced
overhanging pantile hipped roofs on elaborate wooden brackets, south facade pair of
pavilions (single window in recessed arch below, paired windows with engaged columns
and bracketed window boxes above) framing double-story recessed porch, tetrastyle
paired-column colonnade, first floor glazed c.1968, west entrance loggia of four
Tuscan columns, east glassed porch with balcony above, 1962-63 one-story concrete
block NE wing. Photos: cream stucco, arched recesses, balcony lattice rail, small
roof chimneys, terracotta pantiles.
MATCH: confident. GERS 58f5ae85-fac6-4fdd-84d7-903e0c93b54a v4 score 36.1,
dist 3.9m, area 897.0m2, T-shaped outline matching described plan; next candidate
75.5m rejected (too far/small). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east, v north; south front at v=-20.8. Explicit dimensions, no generator."""
import math, sys
from pathlib import Path
REF="86003244"; NAME="Aldworth Manor"; GERS="58f5ae85-fac6-4fdd-84d7-903e0c93b54a"
ANG=0.0; EAVE=7.4; TOTAL=12.2; W=30.0; D=45.5
WALL=[0.90,0.85,0.74,1]; ROOF=[0.55,0.32,0.22,1]; ACCENT=[0.25,0.28,0.30,1]; TEXTURE="stucco"
ANCHOR=(-72.115332765, 42.94990871)
FOOTPRINTS=[
 {'gersId': '58f5ae85-fac6-4fdd-84d7-903e0c93b54a', 'version': 4, 'outline': [[-72.115528, 42.9498085], [-72.1155226, 42.9498088], [-72.1155148, 42.949709], [-72.1151871, 42.9497227], [-72.115192, 42.9497853], [-72.1152535, 42.9497827], [-72.1152586, 42.9498485], [-72.1152051, 42.9498507], [-72.1152102, 42.9499161], [-72.1152771, 42.9499133], [-72.1152801, 42.9499524], [-72.1151625, 42.9499573], [-72.1151705, 42.9500591], [-72.1153191, 42.9500529], [-72.1153133, 42.9499785], [-72.1153801, 42.9499757], [-72.1153922, 42.9501303], [-72.1154857, 42.9501264], [-72.115468, 42.9498994], [-72.1155348, 42.9498966], [-72.115528, 42.9498085]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000150000006d718dcf640752c03e7b2e5393794540bb3ce7b8640752c0fcb9b255937945400e0d3098640752c0c2db831090794540f3dab6395f0752c06962708390794540b130444e5f0752c05cdc909092794540f84f3750600752c03e67c17a927945404c659b65600752c0ccd3b9a294794540463536855f0752c0964a2eb5947945409a4a9a9a5f0752c0d1b8cbd996794540939e33b3600752c089c44ec2967945404cd8c8bf600752c0dc604d0a9879454070ce88d25e0752c0590c683398794540b2bd16f45e0752c033e25d899b794540aac65c63610752c0287c5b559b794540ce12094b610752c09ab33ee598794540fd063763620752c053bfc1cd98794540aa4df795620752c026b8a2de9d794540f629221e640752c07a88ebbd9d79454003efe4d3630752c0b9beb44d9679454032e312ec640752c072ca3736967945406d718dcf640752c03e7b2e5393794540",-72.115332765,42.94990871)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing, rooted in footprint decomposition (u east, v north)
    s.walls(-14.8,12.4,-20.8,-5.8,0,7.4)          # 2-story south crosspiece
    s.roof_hip(-14.8,12.4,-20.8,-5.8,7.4,9.6,6.0,over=0.7)
    s.walls(-10.4,2.2,-5.8,24.7,0,10.2)           # 3-story north shank
    s.roof_hip(-10.4,2.2,-5.8,24.7,10.2,12.2,5.0,over=0.7)
    s.walls(-15.5,-10.4,-10.4,-0.7,0,7.4)         # west entrance loggia strip
    s.roof_hip(-15.5,-10.4,-10.4,-0.7,7.4,8.9,3.5,over=0.6)
    s.walls(2.2,11.0,-5.8,5.6,0,7.4)              # east garden porch/balcony block
    s.roof_hip(2.2,11.0,-5.8,5.6,7.4,9.3,4.0,over=0.6)
    s.walls(2.2,14.4,5.6,16.9,0,3.6)              # 1962 one-story NE wing
    s.roof_hip(2.2,14.4,5.6,16.9,3.6,4.6,4.5,over=0.4)
    # Stage 2 openings/features: south pavilions + recessed double porch
    S=((-14.8,-20.8),(12.4,-20.8))
    for u in (-11.0,8.6):  # pavilions: arched recess below, paired windows above
        s.win(S,(u+14.8)/27.2,2.2,0.9,3.6,'arch')
        for du in (-0.85,0.85): s.win(S,(u+du+14.8)/27.2,1.15,4.5,6.8)
    for u in (-6.0,-2.0,2.0,5.6):  # glazed porch bays, ground
        s.win(S,(u+14.8)/27.2,2.6,0.5,3.5)
    for u in (-6.8,-6.2,-2.8,-2.2,1.2,1.8,4.8,5.4):  # paired tetrastyle columns
        s.column(u,-20.55,0,7.4,0.17)
    s.rail(((-7.2,-20.55),(6.0,-20.55)),4.1,5.1,n=26)  # upper balcony lattice rail
    s.win(S,( -1.0+14.8)/27.2,1.6,0.2,3.2,'door')
    # West entrance loggia: four Tuscan columns, door, windows
    for v in (-9.2,-6.8,-4.4,-2.0): s.column(-15.35,v,0,7.4,0.19)
    Wf=((-15.5,-10.4),(-15.5,-0.7))
    s.win(Wf,0.5,1.5,0.2,3.2,'door')
    for t in (0.2,0.8):
        s.win(Wf,t,1.2,1.0,3.4,'arch'); s.win(Wf,t,1.2,4.6,6.8)
    # East garden porch/balcony + NE wing windows
    Ef=((11.0,-5.8),(11.0,5.6))
    for t in (0.25,0.5,0.75):
        s.win(Ef,t,1.8,0.6,3.4); s.win(Ef,t,1.2,4.6,6.8)
    for u in (4.5,7.5,10.5,13.0):
        s.win(((2.2,16.9),(14.4,16.9)),(u-2.2)/12.2,1.4,1.0,2.9)
    # North shank: three storeys of regular sash, west/east/north
    for v in (0.0,6.0,12.0,18.0,22.5):
        for h0 in (1.0,4.3,7.6):
            s.win(((-10.4,-5.8),(-10.4,24.7)),(v+5.8)/30.5,1.15,h0,h0+2.1)
    for v in (19.5,22.5):
        for h0 in (1.0,4.3,7.6):
            s.win(((2.2,16.9),(2.2,24.7)),(v-16.9)/7.8,1.15,h0,h0+2.1)
    for u in (-8.0,-4.1,-0.2):
        for h0 in (1.0,4.3,7.6):
            s.win(((2.2,24.7),(-10.4,24.7)),(2.2-u)/12.6,1.15,h0,h0+2.1)
    # Stage 3 materials/refinement: stucco bands, eave brackets, window boxes
    s.band(-14.8,12.4,-20.8,-5.8,3.85,4.15,mat='trim',off=0.09)
    s.band(-14.8,12.4,-20.8,-5.8,6.95,7.4,mat='trim',off=0.12)
    s.band(-10.4,2.2,-5.8,24.7,9.75,10.2,mat='trim',off=0.12)
    s.brackets(((-14.6,-21.25),(12.2,-21.25)),7.35,n=24)
    s.brackets(((-15.95,-10.2),(-15.95,-0.9)),7.35,n=9)
    s.brackets(((11.45,-5.6),(11.45,5.4)),7.35,n=10)
    for u in (-11.0,8.6):  # bracketed window boxes under paired upper windows
        s.box(u-1.7,u+1.7,-21.15,-20.75,4.15,4.45,mat='accent')
        for du in (-1.9,0.0,1.9): s.column(u+du,-20.95,4.4,7.0,0.11)  # engaged columns
    s.box(-7.4,6.2,-21.0,-20.5,3.85,4.15,mat='trim')  # porch balcony slab
    s.steps(((-14.8,-20.8),(12.4,-20.8)),13.8/27.2,w=2.4,top=0.5,n=3)
    s.chimney(-9.0,-13.0,8.6,10.3,0.85); s.chimney(6.0,-13.0,8.6,10.3,0.85)
    s.chimney(-4.0,8.0,11.2,12.9,0.9); s.chimney(-4.0,19.0,11.2,12.9,0.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"South eave 7.4m (2-story), north shank eave 10.2m (3-story), total 12.2m from nomination storeys + photo proportion; Overture ML height 5.65m not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
