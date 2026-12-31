#!/usr/bin/env python3
"""Sullivan, G. H., Lodging House (86001168), 218 E. Oak, Kingman.
Evidence: 1911 G.H. Sullivan Lodging House, Neo-Colonial Revival, 2.5 stories 50x30ft, native tufa stone, low-pitch hip asphalt roof boxed broad overhangs, stone lintels/sills, 1/1 double-hung discrete windows, 2-story original porch with 2nd-story enclosed balustrade full width, hip-roof dormer on front slope, main facade random ashlar stone (inventory pp.1-2, photo SW). Text not digitized.
MATCH: score90 point-in-footprint area158.5 rect14.8x10.7. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.8m at 87.5deg, v depth 10.7m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001168"; NAME='Sullivan, G. H., Lodging House'; GERS="f4eb3623-2d67-4ec2-b87c-8a39276159b5"
ANG=87.46; EAVE=6.6; TOTAL=9.0; W=14.8; D=10.7; CU=0.0; CV=0.0
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="stone"
ANCHOR=(-114.05526520,35.19061572)
FOOTPRINTS=[
 {'gersId': 'f4eb3623-2d67-4ec2-b87c-8a39276159b5', 'version': 4, 'outline': [[-114.0553152, 35.190564], [-114.0551974, 35.1905598], [-114.0551902, 35.1906933], [-114.055308, 35.1906975], [-114.0553152, 35.190564]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000030bec3488a835cc0c1e5b16664984140c0f4ac5a88835cc05677764364984140d2037a3c88835cc07d8857a36898414042cd902a8a835cc0e8f692c66898414030bec3488a835cc0c1e5b16664984140",-114.05526520,35.19061572)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (hip roof, 2 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=min(W,D)*0.32,over=0.45)
    # Stage 2: openings/features on modelled walls (front bays [0.18, 0.38, 0.62, 0.82], door t=0.5, 3 side bays/floor)
    s.win(F,0.18,0.95,0.95,2.60,'rect')
    s.win(F,0.38,0.95,0.95,2.60,'rect')
    s.win(F,0.62,0.95,0.95,2.60,'rect')
    s.win(F,0.82,0.95,0.95,2.60,'rect')
    s.win(Lf,0.25,0.9,0.95,2.60,'rect')
    s.win(Lf,0.50,0.9,0.95,2.60,'rect')
    s.win(Lf,0.75,0.9,0.95,2.60,'rect')
    s.win(Rt,0.25,0.9,0.95,2.60,'rect')
    s.win(Rt,0.50,0.9,0.95,2.60,'rect')
    s.win(Rt,0.75,0.9,0.95,2.60,'rect')
    s.win(Bk,0.3,0.9,0.95,2.60,'rect'); s.win(Bk,0.7,0.9,0.95,2.60,'rect')
    s.win(F,0.18,0.95,4.25,5.90,'rect')
    s.win(F,0.38,0.95,4.25,5.90,'rect')
    s.win(F,0.62,0.95,4.25,5.90,'rect')
    s.win(F,0.82,0.95,4.25,5.90,'rect')
    s.win(Lf,0.25,0.9,4.25,5.90,'rect')
    s.win(Lf,0.50,0.9,4.25,5.90,'rect')
    s.win(Lf,0.75,0.9,4.25,5.90,'rect')
    s.win(Rt,0.25,0.9,4.25,5.90,'rect')
    s.win(Rt,0.50,0.9,4.25,5.90,'rect')
    s.win(Rt,0.75,0.9,4.25,5.90,'rect')
    s.win(Bk,0.3,0.9,4.25,5.90,'rect'); s.win(Bk,0.7,0.9,4.25,5.90,'rect')
    s.win(F,0.5,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-7.40,7.40,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-7.15,V1+1.75,0.28,3.3,0.13)
    s.column(-7.15,V1+1.75,3.55,6.3999999999999995,0.12)
    s.column(-4.77,V1+1.75,0.28,3.3,0.13)
    s.column(-4.77,V1+1.75,3.55,6.3999999999999995,0.12)
    s.column(-2.38,V1+1.75,0.28,3.3,0.13)
    s.column(-2.38,V1+1.75,3.55,6.3999999999999995,0.12)
    s.column(0.00,V1+1.75,0.28,3.3,0.13)
    s.column(0.00,V1+1.75,3.55,6.3999999999999995,0.12)
    s.column(2.38,V1+1.75,0.28,3.3,0.13)
    s.column(2.38,V1+1.75,3.55,6.3999999999999995,0.12)
    s.column(4.77,V1+1.75,0.28,3.3,0.13)
    s.column(4.77,V1+1.75,3.55,6.3999999999999995,0.12)
    s.column(7.15,V1+1.75,0.28,3.3,0.13)
    s.column(7.15,V1+1.75,3.55,6.3999999999999995,0.12)
    s.box(-7.65,7.65,V1-0.2,V1+2.25,3.3,3.58,mat='roof')  # porch roof
    s.box(-7.40,7.40,V1,V1+2.0,3.58,3.8,mat='trim')  # upper porch floor
    s.rail(((-7.40,V1+1.9),(7.40,V1+1.9)),3.8,4.65,n=13)  # enclosed balustrade rail
    s.roof_hip(-7.40,7.40,V1-0.2,V1+2.2,6.3999999999999995,7.3,inset=1.6,over=0.25)
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    s.dormer(CU,V1-1.4,'N',7.0,w=1.6,h=1.4)
    s.chimney(CU-5,CV,7.6,9.2,0.7)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): full-width 2-story porch deepened with square posts and solid enclosed balustrade; front hip dormer rebuilt with window
    s.box(U0,U1,V1+1.9,V1+2.9,0,0.32,mat='trim')  # 2-story porch deepened to full width/depth
    s.box(U0,U1,V1+1.9,V1+2.9,3.58,3.85,mat='trim')
    for _u in (-7.15,-4.77,-2.38,0.0,2.38,4.77,7.15):
        s.box(_u-0.2,_u+0.2,V1+2.5,V1+2.9,0.32,3.58,mat='trim'); s.box(_u-0.18,_u+0.18,V1+2.52,V1+2.88,3.85,6.4,mat='trim')
    s.box(U0,U1,V1+2.62,V1+2.9,3.85,4.78,mat='wall')  # enclosed 2nd-story balustrade, solid
    s.roof_hip(U0,U1,V1-0.2,V1+3.1,6.4,7.45,inset=1.7,over=0.25)
    s.box(CU-1.05,CU+1.05,V1-1.7,V1-0.15,6.85,8.25,mat='wall')  # front hip dormer rebuilt
    s.pyramid(CU,V1-0.92,1.3,1.0,8.25,9.15); s.win(((CU-1.05,V1-0.14),(CU+1.05,V1-0.14)),0.5,1.1,7.05,8.05,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.0m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
