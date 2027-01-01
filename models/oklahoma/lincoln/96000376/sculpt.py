#!/usr/bin/env python3
"""Spring Dell School (96000376), 5 mi. S, .5 W of Jct. of US 66 and OK 18, Meeker.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). WPA Spring Dell School rectangular one-story asphalt gable native stone painted red, weatherboard white gables, red brick slope chimney west, ribbon windows infilled, gabled entrance brackets exposed rafters, paired south windows vent (photo distant).
MATCH: score 90.0 dist 0.0m; GERS 06c38811-47e1-4664-9afe-589d5acc8469 v4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -6.11..6.11 v -5.95..5.95, front W.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96000376"; NAME="Spring Dell School"; GERS="06c38811-47e1-4664-9afe-589d5acc8469"
ANG=0.00; EAVE=3.8; TOTAL=6.3
U0=-6.11; U1=6.11; V0=-5.95; V1=5.95
WALL=[0.62, 0.36, 0.3, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="stone"
ANCHOR=(-96.89216175,35.62560310)
FOOTPRINTS=[{'gersId': '06c38811-47e1-4664-9afe-589d5acc8469', 'version': 4, 'outline': [[-96.8920942, 35.6255524], [-96.8920979, 35.6256569], [-96.8922293, 35.6256538], [-96.8922256, 35.6255493], [-96.8920942, 35.6255524]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e27c4512183958c097f7dd1912d041402355ca21183958c025027a8615d041401c02ec481a3958c01fcf786c15d04140db2967391a3958c092c4dcff11d04140e27c4512183958c097f7dd1912d04140",-96.89216175,35.62560310)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=W,E,S,N
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.42)
    s.win(Lf,0.250,1.05,1.15,3.10)
    s.win(Lf,0.750,1.05,1.15,3.10)
    s.win(Rt,0.250,1.05,1.15,3.10)
    s.win(Rt,0.750,1.05,1.15,3.10)
    s.win(Bk,0.250,1.05,1.15,3.10)
    s.win(Bk,0.750,1.05,1.15,3.10)
    for i in range(5):
     t=0.16+i*0.17; s.win(F,t,1.2,1.3,3.25)
    s.win(F,0.5,1.15,0.2,2.85,'door')
    s.box(U0-1.7,U0+0.2,-1.5,1.5,2.95,3.18,mat='roof')
    s.chimney(U0+0.35,3.4,0,6.9,0.95,mat='accent')
    for t in (0.38,0.62): s.win(S,t,1.15,1.25,3.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.3m from nomination form, photo proportion and footprint height 3.6924712657928467.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
