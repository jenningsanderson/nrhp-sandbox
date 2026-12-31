#!/usr/bin/env python3
"""Pinal Ranger Station (93000526), S of Globe, Tonto NF, Globe.
Evidence: Spanish-type Forest Service dwelling, hollow ceramic tile stucco walls, rectangular plan living room/front porch projecting left, flat parapeted main roof rolled asphalt, low-pitch Spanish-tile porch roof fully enclosed, center panel entry, recessed simulated-arched focal windows. Main dwelling only of 3 contributing. Photos viewed.
MATCH: Nearest substantial candidate dist 10.9m area 131.7m2; assumptive, barn/garage is separate 210m2 candidate. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.3m at 178.4deg, v depth 9.9m, front facade at +v.
Stage-5 fix applied (see README). No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="93000526"; NAME="Pinal Ranger Station"; GERS="c97a8116-79f7-4a66-89aa-22fe87f4ab39"
ANG=178.4; EAVE=3.6; TOTAL=4.4; W=13.3; D=9.9
WALL=[0.86, 0.8, 0.7, 1]; ROOF=[0.62, 0.36, 0.26, 1]; ACCENT=[0.35, 0.28, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-110.77083365,33.37769125)
FOOTPRINTS=[{'gersId':'c97a8116-79f7-4a66-89aa-22fe87f4ab39','version':4,'outline':[[-110.7707606, 33.3777343], [-110.7709037, 33.3777377], [-110.7709067, 33.3776482], [-110.7707636, 33.3776448], [-110.7707606, 33.3777343]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e782442454b15bc0ea89f89859b0404063f7787c56b15bc0aefb7db559b040401b310e8956b15bc05732b6c656b040409fbcd93054b15bc092c030aa56b04040e782442454b15bc0ea89f89859b04040",-110.77083365,33.37769125)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: enclosed tile porch left, flat parapeted main roof, no chimney/parapet step
    s.walls(-W2,W2,-D2,3.1,0,EAVE)
    s.box(-W2,W2,-D2,3.1,EAVE-0.12,EAVE+0.18,mat='accent')  # rolled-asphalt flat roof
    s.band(-W2,W2,-D2,3.1,EAVE-0.28,EAVE+0.42,mat='wall',off=0.07)  # plain parapet
    # enclosed porch projecting left/front, low-pitch Spanish-tile roof
    s.walls(-W2,-1.6,3.1,D2,0,3.0)
    s.roof_shed_v(-W2,-1.6,3.0,D2+0.15,3.55,3.05,over=0.18)  # tile roof (roof colour)
    Fp=((-W2,D2),(-1.6,D2))
    for t in (0.28,0.72):
        s.win(Fp,t,1.25,0.85,2.65,'arch')  # enclosed porch windows
    s.win(((-W2,3.1),(-W2,D2)),0.5,1.0,0.85,2.65,'arch')
    Fm=((-1.6,3.1),(W2,3.1))
    s.win(Fm,0.28,1.15,0.12,2.65,'door')  # centre panel entry, single
    s.win(Fm,0.72,1.25,0.9,3.05,'arch')   # recessed simulated-arch focal window
    for t in (0.3,0.65):
        s.win(Rt,t,1.05,0.95,3.0,'arch')
        s.win(Lf,t,1.05,0.95,3.0,'arch')
    s.steps(Fm,0.28,w=1.7,top=0.32,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.4m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
