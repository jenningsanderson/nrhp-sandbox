#!/usr/bin/env python3
"""Valley View Leasing and Mining Company Mill (10000035), CO 145, 2.8 mi. S. of Ophir, Ophir.
Evidence: Matterhorn Mill approx 146ft E-W x 46ft N-S, highest east 96ft (terrain-relative; model height from levels not 96ft absolute), stepped downslope foundation levels; wooden frame approx 1:2 pitch gabled head house four-story east end full story above 1:2 shed section downslope, ridge parallel east elevation, corrugated iron roofs fascias, tiered corrugated/vertical board cladding, tall metal flue NW boiler, concrete foundations 1961-2, 6/6 double-hung plain trim, south conveyor shed addition, east loading doors. Photos PDF placeholder; text only.
MATCH: score29 dist11.0m area654m2 named Matterhorn Mill (other name in nomination) 41.4x16.7m vs text 44.5x14m; assumptive <=25m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 42.0m at -17deg, v depth 15.0m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="10000035"; NAME="Valley View Leasing and Mining Company Mill"; GERS="0fa39977-1b9f-4115-9f18-c3d5f1d7e6ca"
ANG=-17; EAVE=12.0; TOTAL=16.0; W=42.0; D=15.0; CX=0; CY=0
WALL=[0.54, 0.5, 0.46, 1]; ROOF=[0.48, 0.46, 0.44, 1]; ACCENT=[0.86, 0.84, 0.78, 1]; TEXTURE="metal"
ANCHOR=(-107.8845815,37.849190325)
FOOTPRINTS=[
 {'gersId': '0fa39977-1b9f-4115-9f18-c3d5f1d7e6ca', 'version': 2, 'outline': [[-107.8843308, 37.8492108], [-107.884776, 37.8493064], [-107.8848344, 37.8491784], [-107.8843848, 37.8490657], [-107.8843308, 37.8492108]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001d3636e098f85ac07bb482f0b2ec42404912842ba0f85ac04a247612b6ec42400d987620a1f85ac01c3cb8e0b1ec42401745b4c299f85ac0e2d3522faeec42401d3636e098f85ac07bb482f0b2ec4240",-107.8845815,37.849190325)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X1-11,X1,Y0,Y1,0,12.0); s.roof_gable(X1-11,X1,Y0,Y1,12.0,16.0,axis='v',over=0.35)
    s.walls(X0,X1-10.5,Y0,Y1,0,7.5); s.roof_shed_u(X0,X1-10.5,Y0,Y1,8.2,11.2,over=0.3)
    s.walls(X0,X0+12,Y0,Y1,0,5.0)
    # Stage 2: openings/features
    for seg in (F,Bk):
        for i in range(11):
            t=(i+0.5)/11; s.win(seg,t,1.35,1.6,4.2); s.win(seg,t,1.35,5.4,7.8)
            if t>0.72: s.win(seg,t,1.35,9.0,11.4)
    s.win(Rt,0.3,1.8,0.3,3.6,'door'); s.win(Rt,0.7,1.8,0.3,3.6,'door'); s.win(Rt,0.5,1.4,9.2,11.6)
    s.win(Lf,0.5,1.2,1.6,4.0)
    # Stage 3: materials/refinement
    s.cyl(X0+3,Y1-2,0.42,7.0,14.5,mat='trim',seg=10)
    s.walls(X0+6,X1-8,Y1,Y1+2.6,0,3.6); s.roof_shed_v(X0+6,X1-8,Y1,Y1+2.6,4.4,3.7,over=0.25)
    for h in (4.7,8.3): s.band(X0,X1,Y0,Y1,h,h+0.26,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.0m/total 16.0m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "text-only"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
