#!/usr/bin/env python3
"""United States Post Office--Norman (00001573), 207 E. Gray St., Norman.
Evidence: Norman US Post Office 1932: one-story blond brick limestone foundation/ornament, terra-cotta cornice, hipped front (tile originally, asphalt now) + flat rear, Palladian arched windows fanlights, bronze double door green marble columns, terra-cotta eagle over entry, chimney/roof vents. Photos viewed.
MATCH: Score 90.0 point-in margin 86.7, 726m2, current name NPS Professional Development Center. Identity confidence high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 33.7m at 27.7deg, v depth 24.1m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00001573"; NAME='United States Post Office--Norman'; GERS="7c9e1109-ac73-46f6-ad1a-4d412d859c6a"
ANG=27.75; EAVE=5.6; TOTAL=7.8; W=33.71; D=24.10
WALL=[0.78, 0.66, 0.5, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.35, 0.45, 0.4, 1]; TEXTURE="brick"
ANCHOR=(-97.44235426,35.22285621)
FOOTPRINTS=[{'gersId': '7c9e1109-ac73-46f6-ad1a-4d412d859c6a', 'version': 2, 'outline': [[-97.4422883, 35.2230073], [-97.4425467, 35.2228955], [-97.4424846, 35.2227998], [-97.4425168, 35.2227859], [-97.4424541, 35.2226892], [-97.4421267, 35.2228309], [-97.44219, 35.2229285], [-97.4422269, 35.2229126], [-97.4422883, 35.2230073]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d2f995734e5c58c07722d2808b9c4140f9dc64af525c58c07976f9d6879c4140f47eedaa515c58c015472fb4849c41408ffbfb31525c58c04541953f849c4140cb5e002b515c58c011966714819c41400f4cc9cd4b5c58c0e50412b9859c4140912749d74c5c58c0556ccceb889c4140553a0e724d5c58c0e46e6b66889c4140d2f995734e5c58c07722d2808b9c4140",-97.44235426,35.22285621)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,7.71,over=0.4)
    # Stage 2: openings/features
    for t in (0.1, 0.3, 0.5, 0.7, 0.9):
        if abs(t-0.5)>0.08 or 1.4>3.5: s.win(F,t,1.15,1.4,4.4,'arch')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9):
        s.win(Lf,t,1.0,1.4,4.4,'arch'); s.win(Rt,t,1.0,1.4,4.4,'arch')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Bk,t,1.0,1.4,4.4,'arch')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,5.15,5.6,mat='trim',off=0.16)
    s.box(-0.7,0.7,D2,D2+0.35,4.7,5.5,mat='accent')
    s.chimney(W2*0.55,-D2*0.4,6.2,8.4,0.8)
    for u in (-1.6,1.6): s.column(u,D2+0.55,0.3,3.9,0.22)
    s.steps(F,0.5,w=3.4,top=0.5,n=3)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 7.8m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
