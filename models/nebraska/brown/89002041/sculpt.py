#!/usr/bin/env python3
"""Miller Hotel (89002041), 197 W. Third St., Long Pine.
Evidence: 1895 two-story frame Queen Anne dwelling (~30x30 ft) converted 1914 with two-story gable-roofed ten-room wing to south (36x26 ft); north facade open first-floor porch with low-hipped roof and three wooden posts, eight-sided two-story tower with multi-sided roof at NW corner, low-hipped main roof, attic dormers east/west, one-story shed addition SW. Photos 1-2 viewed (north/east, west/south). White clapboard.
MATCH: Chosen score 34.1, dist 5.9 m, area 179.6 m2; nomination plan ~83.6+87.0=170.6 m2 converges, rejecting 122.5 m2 neighbour (score 27.2) as too small for house+wing. Margin only 6.9 so identity flagged in held_reason, but size/shape (21.4 m N-S L) fit house+wing.
Frame: u east / v north (footprint axes, ANG=0), bbox 9.1x21.5 m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89002041"; NAME="Miller Hotel"; GERS="3d32d4cd-f424-42b2-86dd-adce1dd0c198"
ANG=0.0; EAVE=6.4; TOTAL=9.8; W=9.12; D=21.46
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.25, 0.28, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-99.70191440,42.53401837)
FOOTPRINTS=[
 {'gersId': '3d32d4cd-f424-42b2-86dd-adce1dd0c198', 'version': 4, 'outline': [[-99.7018946, 42.5340948], [-99.7019804, 42.5340935], [-99.701975, 42.5339007], [-99.7018692, 42.5339023], [-99.7018736, 42.5340596], [-99.7018936, 42.5340593], [-99.7018946, 42.5340948]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000004c0f54d7ebec58c0597be9375d444540b61b333fedec58c0cac0012d5d44454004e78c28edec58c0dfe7aedb564445407604cb6cebec58c02de11ae956444540407b3f7febec58c0b30ea2105c444540645122d3ebec58c0f5cf1d0e5c4445404c0f54d7ebec58c0597be9375d444540",-99.70191440,42.53401837)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-5.4,3.7,-0.7,8.4,0,EAVE)  # original ~30ft square house, north
    s.roof_hip(-5.4,3.7,-0.7,8.4,EAVE,8.6,2.6,over=0.35)
    s.walls(-5.0,3.7,-13.0,-0.7,0,6.1)  # 1914 wing south, 36x26ft
    s.roof_gable(-5.0,3.7,-13.0,-0.7,6.1,8.3,axis='v',over=0.3)
    s.cyl(-4.3,7.3,1.55,0,7.4,mat='wall',seg=8)  # octagonal NW tower
    s.cone(-4.3,7.3,1.85,7.4,TOTAL,mat='roof',seg=8)
    # Stage 2: openings/features
    F=((-2.6,8.4),(3.7,8.4)); E=((3.7,8.4),(3.7,-13.0)); Wf=((-5.0,-13.0),(-5.0,5.8)); Bk=((3.7,-13.0),(-5.0,-13.0))
    for t in (0.25,0.55,0.85):
        s.win(F,t,0.95,1.0,2.9); s.win(F,t,0.95,3.9,5.9)
    s.win(F,0.08,1.1,0.2,2.8,'door')
    for t in (0.12,0.30,0.48,0.66,0.84):
        s.win(E,t,0.9,1.0,2.9); s.win(E,t,0.9,3.9,5.8)
        s.win(Wf,t,0.9,1.0,2.9); s.win(Wf,t,0.9,3.9,5.8)
    s.win(Bk,0.35,0.9,3.9,5.8); s.win(Bk,0.65,0.9,1.0,2.9); s.win(Bk,0.5,1.0,0.2,2.7,'door')
    for z in (1.6,4.6): s.win(((-5.9,6.2),(-3.4,8.9)),0.5,0.8,z,z+1.7)  # tower windows NW face approx
    # Stage 3: materials/refinement
    s.box(-2.8,3.9,8.4,10.0,3.05,3.3,mat='roof')  # low-hipped porch roof (slab approx)
    for u in (-2.4,0.5,3.4): s.column(u,9.75,0,3.05,0.09)
    s.box(-2.8,3.9,8.4,10.0,0,0.28,mat='trim')
    s.dormer(3.7,3.8,'E',6.55,w=1.1,h=1.3,depth=1.4)  # east attic dormer
    s.dormer(-5.4,3.8,'W',6.55,w=1.1,h=1.3,depth=1.4)  # west attic dormer
    s.band(-5.4,3.7,-0.7,8.4,6.15,6.4,mat='trim',off=0.06)
    s.chimney(1.8,-4.0,7.4,9.0,0.6)
    s.steps(F,0.08,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.8m from nomination form, stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
