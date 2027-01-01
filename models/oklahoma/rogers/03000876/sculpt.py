#!/usr/bin/env python3
"""Verdigris Club Lodge (03000876), 27795 S. Skelly Dr., Catoosa.
Evidence: Two-story+basement Swiss Chalet native-stone lodge, cross roof hipped N/S + gabled E/W projection, wide eaves, south terrazzo porch with balcony on stone piers/timber posts, paired 3-light casements with clerestories, massive west chimney, brown clapboard upper north section. Photos p1/p3 viewed.
Match: score39.1 dist0.9m area254 margin20.5; 19.1x14.8m vs nomination ~75x40ft cross plan, ML footprint plausible. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 18.71m at -5.6deg, v depth 14.51m, front facade at +v, centre offset (-0.58,1.83).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="03000876"; NAME='Verdigris Club Lodge'; GERS="57e00d9c-c157-48c6-b6f4-c04c6f22c248"
ANG=-5.6; EAVE=6.4; TOTAL=9.0; W=18.71; D=14.51; CU=-0.58; CV=1.83
WALL=[0.45, 0.36, 0.28, 1]; ROOF=[0.25, 0.22, 0.2, 1]; ACCENT=[0.3, 0.2, 0.14, 1]; TEXTURE="stone"
ANCHOR=(-95.62910128,36.21210642)
FOOTPRINTS=[{"gersId": "57e00d9c-c157-48c6-b6f4-c04c6f22c248", "version": 4, "outline": [[-95.6290921, 36.2120744], [-95.6290103, 36.2120659], [-95.6289926, 36.2121766], [-95.6291983, 36.2121981], [-95.6292192, 36.2120682], [-95.6290952, 36.2120553], [-95.6290921, 36.2120744]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000001eb820b43e857c0cf280241251b424038d66ab441e857c0648cb4f9241b4240449b2d6a41e857c0fdfc529a281b4240b94cf2c844e857c0fde2ad4e291b4240fa809b2045e857c0c3c2ff0c251b42408484831843e857c0c438c9a0241b424001eb820b43e857c0cf280241251b4240",-95.62910128,36.21210642)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=min(W,D)*0.32,over=0.45)
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:  # front floor 1
        if abs(t-0.5)>0.6/5: s.win(F,t,1.05,0.95,2.65)
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Lf,t,0.95,0.95,2.65); s.win(Rt,t,0.95,0.95,2.65)  # sides floor 1
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Bk,t,0.95,0.95,2.65)  # rear floor 1
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:  # front floor 2
        s.win(F,t,1.05,4.15,5.85)
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Lf,t,0.95,4.15,5.85); s.win(Rt,t,0.95,4.15,5.85)  # sides floor 2
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Bk,t,0.95,4.15,5.85)  # rear floor 2
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.band(U0,U1,V0,V1,5.95,6.3500000000000005,mat="trim",off=0.08)  # cornice/string band
    s.box(CU-8.61,CU+8.61,V1,V1+1.9,0,0.22,mat="trim")  # porch deck
    s.box(CU-8.61,CU+8.61,V1,V1+2.0,2.76,2.94,mat="roof")  # porch roof tier 1
    for i in range(6): s.column(CU-8.61+17.21*(i+0.5)/6,V1+1.75,0.0,2.76,0.11,mat="trim")
    s.rail(((CU-8.61,V1+1.88),(CU+8.61,V1+1.88)),0.05,0.95,n=17)
    s.box(CU-8.61,CU+8.61,V1,V1+2.0,5.7,5.88,mat="roof")  # porch roof tier 2
    for i in range(6): s.column(CU-8.61+17.21*(i+0.5)/6,V1+1.75,2.94,5.7,0.11,mat="trim")
    s.rail(((CU-8.61,V1+1.88),(CU+8.61,V1+1.88)),2.9899999999999998,3.8899999999999997,n=17)
    s.chimney(-5.82,1.83,5.800000000000001,9.75,0.75,mat="wall")
    s.chimney(4.66,1.83,5.800000000000001,9.75,0.75,mat="wall")
    s.steps(F,0.5,w=2.2,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.0m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
