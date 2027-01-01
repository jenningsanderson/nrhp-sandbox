#!/usr/bin/env python3
"""Red Lake County Courthouse (83000941), 124 Langevin, Red Lake Falls.
Evidence: NPS nomination Section 7 + Photos PDF viewed (front, facing west).
1910 Beaux Arts patterned brick, buff stone trim, central entrance pavilion +
four corner pavilions with drums/spherical finials, hipped roof, flat
balustraded central platform (dome removed), semicircular dormers,
dentillated cornice, pedimented front pavilion with paired pilasters, large
arched window over arched entry, symmetrical double-hung windows, main level
arched transoms, darker brick ground level/corner pavilions.
MATCH: exact-name candidate 97.9m NE of NRHP point, score 25.0, 528.3m2,
19.6x26.7m rectangle, height 9.1m; nearest St Joseph's School (37.1m,
1025m2) and county agency/social-services buildings explicitly rejected by
name/size convergence. Anchor = footprint ring vertex-mean.
Frame: u along west front (74.6deg), v out the front; W=26.7 D=19.6.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83000941"; NAME="Red Lake County Courthouse"; GERS="7d3a1172-3dc6-439e-907a-2e8e91b2c56e"
ANG=74.6; EAVE=9.0; TOTAL=12.6; W=26.7; D=19.6; CU=0.0; CV=0.0
WALL=[0.47, 0.29, 0.23, 1]; ROOF=[0.55, 0.58, 0.55, 1]; ACCENT=[0.16, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-96.27427, 47.88490735)
FOOTPRINTS=[
 {'gersId': '7d3a1172-3dc6-439e-907a-2e8e91b2c56e', 'version': 2, 'outline': [[-96.2740958, 47.8850007], [-96.2743491, 47.8850472], [-96.2744442, 47.884814], [-96.2741909, 47.8847675], [-96.2740958, 47.8850007]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000243e1cc98a1158c0f3b7f3b347f14740f80b87ef8e1158c04cb5053a49f14740ece4677e901158c07f85cc9541f147401717fd578c1158c02788ba0f40f14740243e1cc98a1158c0f3b7f3b347f14740",-96.27427,47.88490735)
_T0,_th=uv_transform(ANG)
T=lambda u,v:_T0(u+CU,v+CV)  # model centre offset from anchor (merged footprints)
W2=W/2; D2=D/2
# segments about model centre; F=+v face, Bk=-v, Lf=-u, Rt=+u
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2))
Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.walls(-W2,W2,-D2,D2,0,1.5,mat='accent')  # darker ground level band base
    s.roof_hip(-W2,W2,-D2,D2,EAVE,11.3,inset=6.5,over=0.45)
    s.box(-3.6,3.6,D2-0.2,D2+0.75,0,9.7,mat='wall')  # central entrance pavilion
    for u in (-W2+1.7,W2-1.7):
        s.box(u-1.7,u+1.7,D2-0.2,D2+0.45,0,9.4,mat='wall')  # front corner pavilions
        s.box(u-1.7,u+1.7,-D2-0.45,-D2+0.2,0,9.4,mat='wall')  # rear corner pavilions
    s.box(-4.6,4.6,-3.4,3.4,11.05,11.55,mat='trim')  # flat central platform (dome removed)
    # Stage 2: openings/features
    for t in (0.09,0.19,0.29,0.71,0.81,0.91):
        s.win(F,t,1.15,2.3,5.1,'arch'); s.win(F,t,1.15,5.9,8.3)
        s.win(F,t,0.95,0.35,1.25)
    s.win(F,0.5,2.5,0.15,3.6,'arch')  # arched entrance (on pavilion face approx)
    s.win(F,0.5,2.3,4.7,8.2,'arch')   # large arched window
    for seg in (Lf,Rt):
        for t in (0.18,0.5,0.82):
            s.win(seg,t,1.1,2.3,5.1,'arch'); s.win(seg,t,1.1,5.9,8.3)
    for t in (0.12,0.3,0.5,0.7,0.88):
        s.win(Bk,t,1.1,2.3,5.1,'arch'); s.win(Bk,t,1.1,5.9,8.3)
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,8.55,9.0,mat='trim',off=0.14)  # dentillated cornice
    s.band(-W2,W2,-D2,D2,1.5,1.75,mat='trim',off=0.08)
    s.box(-4.3,4.3,D2+0.55,D2+0.95,9.55,10.55,mat='trim')  # pediment block
    s.pyramid(0,D2+0.72,4.3,0.25,10.5,11.25,mat='trim')
    for u in (-2.9,-1.9,1.9,2.9):
        s.column(u,D2+0.85,1.7,8.6,0.24)  # paired pilasters
    s.box(-3.2,3.2,D2+0.76,D2+0.86,8.75,9.3,mat='accent')  # inscription band, lettering not modelled
    for u in (-W2+1.7,W2-1.7):
        for v in (D2-0.6,-D2+0.6):
            s.cyl(u,v,1.25,9.35,10.9,mat='wall',seg=10)  # corner drums
            s.cone(u,v,0.55,10.9,11.9,mat='trim',seg=10)  # spherical finial approx
    for u in (-7.5,7.5):
        s.win(((u-1.0,D2-1.2),(u+1.0,D2-1.2)),0.5,1.7,9.35,10.35,'arch')  # semicircular dormers, front
        s.win(((u+1.0,-D2+1.2),(u-1.0,-D2+1.2)),0.5,1.7,9.35,10.35,'arch')
    for x in (-4.6,4.6):
        s.rail(((x,-3.4),(x,3.4)),11.55,12.35,n=9)  # platform balustrade
    s.steps(F,0.5,w=3.2,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m (Overture height 9.1m corroborates), platform/finials to 12.6m from photo proportion.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
