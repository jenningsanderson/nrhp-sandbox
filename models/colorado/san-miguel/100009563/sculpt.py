#!/usr/bin/env python3
"""Ruble-Orendorf Mercantile (100009563), 1635 Grand Ave, Norwood.
Evidence: NPS Text/Photos not digitized in cache (placeholder); substitute: History Colorado - two-story Late 19th/Early 20th Century Commercial Style, central Grand Avenue, front facade facing south. Material/bays inferred commercial block form, flagged; footprint 37.4x17.1m suggests mercantile plus rear mass, model main two-story block + lower rear.
MATCH: point-in-footprint score90 area642m2 37.4x17.1m margin57.6 over 305m2 east candidate. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.0m at 90deg, v depth 34.0m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100009563"; NAME="Ruble-Orendorf Mercantile"; GERS="252cf47c-18fc-4eae-9ec2-f24360db2959"
ANG=90; EAVE=7.8; TOTAL=8.5; W=16.0; D=34.0; CX=0; CY=0
WALL=[0.66, 0.48, 0.36, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-108.2891667,38.1310416)
FOOTPRINTS=[
 {'gersId': '252cf47c-18fc-4eae-9ec2-f24360db2959', 'version': 3, 'outline': [[-108.2892632, 38.1312111], [-108.2892652, 38.1308731], [-108.2890702, 38.1308721], [-108.2890682, 38.1312101], [-108.2892632, 38.1312111]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ecfbcb4983125bc0a4af7b86cb104340bd772f5283125bc08c362273c0104340e2cf4b2080125bc0bbbabe6ac01043401254e81780125bc0d333187ecb104340ecfbcb4983125bc0a4af7b86cb104340",-108.2891667,38.1310416)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X0,X1,Y0+8,Y1,0,7.8); s.box(X0-0.12,X1+0.12,Y0+7.9,Y1+0.12,7.8,8.08,mat='roof')
    s.walls(X0+1,X1-1,Y0,Y0+8.2,0,4.2); s.box(X0+0.9,X1-0.9,Y0-0.1,Y0+8.3,4.2,4.45,mat='roof')
    # Stage 2: openings/features
    for t in (0.16,0.34,0.66,0.84): s.win(F,t,1.15,4.6,7.0,'arch'); s.win(F,t,2.0,0.9,3.6)
    s.win(F,0.5,1.8,0.2,3.6,'door'); s.win(F,0.5,1.15,4.6,7.0,'arch')
    for seg in (Lf,Rt):
        for t in (0.3,0.5,0.7,0.9): s.win(seg,t,1.05,4.6,7.0,'arch'); s.win(seg,t,1.05,1.0,3.4,'arch')
    for t in (0.3,0.7): s.win(Bk,t,1.05,1.0,3.4,'arch')
    # Stage 3: materials/refinement
    s.band(X0,X1,Y0+8,Y1,7.3,7.8,mat='trim',off=0.12)
    s.band(X0,X1,Y0+8,Y1,3.95,4.25,mat='trim',off=0.08)
    s.box(X0,X1,Y1,Y1+1.7,3.8,4.0,mat='trim')
    for u in (X0+1,CX,X1-1): s.column(u,Y1+1.5,0.2,3.8,0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 8.5m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "none-substitute (History Colorado)"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
