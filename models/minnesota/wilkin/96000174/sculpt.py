#!/usr/bin/env python3
"""Johnson, J. A., Blacksmith Shop (96000174), Jct. of Main Ave. W. and 2nd St. W., Rothsay.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-mn12).
Johnson Blacksmith Shop built 1903 (listed dates 1912/1915 in form), 1.5-story gable-roofed woodframe false-front, 24x60ft, concrete foundation, wood-shingle roof, asbestos-shingle siding c.1940 over clapboard, central + large double forge chimneys, 6x10ft shed addition east, south facade 10x8ft three-door entrance + 5x8ft rear doors, 15 boarded 4/4 windows, painted sign under bracketed cornice (photo confirms false front, sign band, boarded windows, side shed).
MATCH: Nearest GERS 2e8fd9fc score28.3 dist11.7m area156m2 bbox10.0x16.6 vs documented 7.3x18.3m (134m2); assumptive <=25m with Main Ave frontage, margin 11.2 over 104m2 neighbour. Identity held.
Chosen GERS 2e8fd9fc-29d3-4634-bfd8-227518141fe6 v1 score 28.3 dist 11.7m area 156.0m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 7.3m at 180deg, v depth 18.3m, front facade at +v, centre offset (0.0,0.0).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="96000174"; NAME='Johnson, J. A., Blacksmith Shop'; GERS="2e8fd9fc-29d3-4634-bfd8-227518141fe6"
ANG=180; EAVE=4.6; TOTAL=7.4; W=7.3; D=18.3; CU=0.0; CV=0.0
WALL=[0.62, 0.58, 0.5, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.18, 0.18, 0.2, 1]; TEXTURE="shingle"
ANCHOR=(-96.28311555,46.47518455)
FOOTPRINTS=[
 {'gersId': '2e8fd9fc-29d3-4634-bfd8-227518141fe6', 'version': 1, 'outline': [[-96.2830505, 46.4752571], [-96.2831739, 46.4752598], [-96.2831806, 46.475112], [-96.2830572, 46.4751093], [-96.2830505, 46.4752571]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007427d87f1d1258c08dd88239d53c47402be56b851f1258c0400d2950d53c474025f785a11f1258c0f5f75278d03c47406e39f29b1d1258c042c3ac61d03c47407427d87f1d1258c08dd88239d53c4740",-96.28311555,46.47518455)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing; Stage 2: openings/features; Stage 3: materials/refinement (folded, final only)

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.3)
    s.box(U0-0.15,U1+0.15,V1-0.35,V1+0.18,0,8.3,mat='wall')  # false front
    s.box(U0-0.3,U1+0.3,V1-0.1,V1+0.32,7.85,8.3,mat='trim')
    s.box(U0+0.6,U1-0.6,V1+0.18,V1+0.3,5.55,6.35,mat='accent')  # painted sign band, lettering not modelled
    s.win(F,0.5,3.05,0.05,2.45,'door')
    s.win(F,0.16,0.95,1.0,2.6); s.win(F,0.84,0.95,1.0,2.6)
    s.win(F,0.28,0.9,4.7,6.7); s.win(F,0.72,0.9,4.7,6.7)
    s.win(Bk,0.5,1.55,0.05,2.45,'door')
    for seg in (Lf,Rt):
        for t in (0.22,0.45,0.68,0.88): s.win(seg,t,0.95,1.5,3.3)
    # east shed addition (u- side facing south = east)
    s.walls(U0-3.0,U0,V0+2,V0+5.2,0,2.7); s.roof_shed_u(U0-3.0,U0,V0+2,V0+5.2,2.45,3.05,over=0.18)
    s.chimney(0,1.5,6.4,8.4,0.75); s.chimney(U0+1.1,-1.0,5.6,8.0,1.15)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.4m from nomination storeys/form + photo proportion; Overture height None noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
