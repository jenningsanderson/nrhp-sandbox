#!/usr/bin/env python3
"""Foreman, W.T., House (03000512), 814 W. Oak Ave., Duncan.
Evidence read/viewed: NPS nomination Text Section 7/description + Photos PDF (cache-ok3-2). 1918 two-story blond brick Prairie School, low-pitched hipped asphalt roof, widely overhanging boxed eaves, dark brown brick stringcourse/dentils and foundation, one-story brick wrap-around porch full north front + quarter east with flat roof, solid brick porch walls, large brick porch supports with rectangular cut-outs, west brick interior chimney + shorter south chimney. Photo viewed: blond brick, flat porch roof, banded windows.
MATCH: Score 55.0 dist 1.7 m area 237 m2, name-sim 'The Foreman Prairie House', margin 43; identity confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -4.2deg, u -8.4..8.4 m, v -7.0..7.0 m; F=+v Bk=-v Lf=-u Rt=+u.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="03000512"; NAME="Foreman, W.T., House"; GERS="4c282114-4829-4fed-968b-1d313aa7683b"
ANG=-4.15; EAVE=6.3; TOTAL=8.3; W=16.8; D=14.1
U0=-8.40; U1=8.40; V0=-7.05; V1=7.04
WALL=[0.78, 0.66, 0.5, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.42, 0.3, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-97.95786440,34.50384998)
FOOTPRINTS=[
 {'gersId': '4c282114-4829-4fed-968b-1d313aa7683b', 'version': 1, 'outline': [[-97.9577675, 34.503908], [-97.9579501, 34.503919], [-97.9579613, 34.5037919], [-97.9577787, 34.503781], [-97.9577675, 34.503908]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fd6a0e104c7d58c0ad18ae0e80404140ccacef0d4f7d58c0a16af46a804041405a95e93c4f7d58c0af3ec3407c4041408c53083f4c7d58c04fac53e57b404140fd6a0e104c7d58c0ad18ae0e80404140",-97.95786440,34.50384998)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    # Stage 5 fix: openings on the main wall planes (front was floating on the
    # porch edge, back/sides off-plane); wrap porch assembled with solid brick
    # low walls, flat roof resting on large cut-out supports, banded windows.
    s=UVSculptor(PTS,T,_th)
    C,D=V0+2.3,V1-2.3
    F1=((U0,D),(U1,D)); B1=((U1,C),(U0,C)); Lf1=((U0,D),(U0,C)); Rt1=((U1,C),(U1,D))
    s.walls(U0,U1,C,D,0,6.3)
    s.roof_hip(U0,U1,C,D,6.3,8.3,3.8,over=0.8)
    for c in (0.2,0.5,0.8):                                   # banded window groups
        for d in (-0.045,0,0.045):
            s.win(F1,c+d,0.62,3.85,5.95); s.win(B1,c+d,0.62,3.85,5.95)
            if c!=0.5: s.win(F1,c+d,0.62,1.25,3.25)
            s.win(B1,c+d,0.62,1.25,3.25)
    s.win(F1,0.5,1.35,0.35,2.95,'door')
    for t in (0.25,0.5,0.75):
        s.win(Lf1,t,1.1,1.25,3.25); s.win(Lf1,t,1.1,3.85,5.95)
        s.win(Rt1,t,1.1,1.25,3.25); s.win(Rt1,t,1.1,3.85,5.95)
    # wrap-around porch: north full width + east quarter, solid brick walls
    s.box(U0,U1,D,V1,0,0.95,mat='wall')                       # porch base/front wall
    s.box(U1-2.0,U1,C+2.3,D,0,0.95,mat='wall')                # east return base
    s.box(U0-0.15,U1+0.15,D-0.1,V1+0.15,3.35,3.62,mat='roof')  # flat porch roof N
    s.box(U1-2.1,U1+0.15,C+2.2,D+0.1,3.35,3.62,mat='roof')    # flat porch roof E
    for u in (U0+1.3,0.0,U1-1.3):                             # large supports, cut-outs
        s.box(u-0.62,u-0.3,V1-0.95,V1-0.2,0.95,3.35,mat='wall')
        s.box(u+0.3,u+0.62,V1-0.95,V1-0.2,0.95,3.35,mat='wall')
        s.box(u-0.62,u+0.62,V1-0.95,V1-0.2,2.85,3.35,mat='wall')
    s.box(U1-0.95,U1-0.2,C+2.6,C+3.2,0.95,3.35,mat='wall')    # east support
    s.band(U0,U1,C,D,3.55,3.85,mat='accent',off=0.08)         # dark stringcourse
    s.band(U0,U1,C,D,5.95,6.3,mat='trim',off=0.09)            # boxed eave/dentils
    s.brackets(F1,5.95,n=12); s.brackets(B1,5.95,n=12)
    s.band(U0,U1,C,D,0,0.6,mat='accent',off=0.07)             # dark foundation
    s.chimney(U0+3.4,0.6,7.0,9.15,0.95,mat='wall')
    s.chimney(1.5,C+0.7,6.6,8.35,0.8,mat='wall')
    s.steps(F1,0.5,w=2.6,top=0.95,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.3m/total 8.3m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
