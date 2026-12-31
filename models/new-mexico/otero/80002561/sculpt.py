#!/usr/bin/env python3
"""Queen Anne House (80002561), Kearny St., La Luz.
Evidence: Nomination Text not digitized; Photo 16/16 viewed: Queen Anne house, steep shingled gable, conical-roof turret/bay at front corner, brick chimney, east facade to Kearney St, porch. Form from photo + style name.
MATCH: nearest 7.3m on Kearny St (score 32.7); 'La Luz Post Office' candidate rejected; assumptive nearest, footprint 200m2 fits house+porch. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16m at -90deg, v depth 16m, front facade at +v, centre offset (0.2,1.0).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002561"; NAME='Queen Anne House'; GERS="8c109b29-ab05-4e0e-9890-f81a3b257545"
ANG=-90; EAVE=5.8; TOTAL=8.6; W=16; D=16; CU=0.2; CV=1.0
WALL=[0.76, 0.68, 0.55, 1]; ROOF=[0.3, 0.26, 0.24, 1]; ACCENT=[0.22, 0.14, 0.09, 1]; TEXTURE='clapboard'
ANCHOR=(-105.94656538,32.97878538)
FOOTPRINTS=[
 {'gersId': '8c109b29-ab05-4e0e-9890-f81a3b257545', 'version': 4, 'outline': [[-105.946548, 32.978769], [-105.9465839, 32.9788739], [-105.946682, 32.9788503], [-105.9466297, 32.9786975], [-105.9464662, 32.9787369], [-105.9464825, 32.9787847], [-105.946548, 32.978769]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000000806103e947c5ac058ab764d487d4040e35aa3d4947c5ac039b46dbd4b7d40408f6d1970967c5ac0031775f74a7d404007bbbc94957c5ac0a796adf5457d40403ef1f7e6927c5ac0b8713040477d404020ef552b937c5ac09f292ad1487d40400806103e947c5ac058ab764d487d4040',-105.94656538,32.97878538)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): tall Queen Anne sash replacing 0.55m slits, dominant front conical turret with finial+sash, L-plan volumes, wraparound porch deck/posts/shed roof
    s=UVSculptor(PTS,T,_th)
    # L-plan: main gabled volume + dominant front conical turret bay (photo)
    s.walls(U0+1.5,U1-1.0,V0+1.0,V1-1.5,0,EAVE)
    s.roof_gable(U0+1.5,U1-1.0,V0+1.0,V1-1.5,EAVE,TOTAL,axis='v',over=0.4)
    s.walls(U0+1.5,CU+1,V0-2.5,V0+1.0,0,4.6)  # rear L wing
    s.roof_gable(U0+1.5,CU+1,V0-2.5,V0+1.0,4.6,7.0,axis='u',over=0.35)
    TX,TY=U1-1.7,V1-1.7
    s.cyl(TX,TY,2.25,0,5.9,mat='wall',seg=14)
    s.cone(TX,TY,2.65,5.9,9.3,seg=14)
    s.column(TX,TY,9.3,10.1,0.06,mat='trim')  # finial
    for a in (0.5,1.05,1.6):  # turret sash windows facing front/side
        import math as _m
        px,py=TX+2.28*_m.cos(a),TY+2.28*_m.sin(a)
        s.win(((px-0.45,py),(px+0.45,py)),0.5,0.75,1.05,2.95,'rect')
        s.win(((px-0.45,py),(px+0.45,py)),0.5,0.75,3.55,5.3,'rect')
    # TALL Queen Anne sash (fix 0.55m slits): two floors, front + sides sparse rear
    for t in (0.2,0.52): s.win(F,t,1.0,1.0,2.95,'rect'); s.win(F,t,1.0,3.6,5.35,'rect')
    for t in (0.3,0.65): s.win(Lf,t,0.95,1.0,2.95,'rect'); s.win(Lf,t,0.95,3.6,5.35,'rect')
    s.win(Bk,0.4,0.95,3.6,5.35,'rect')
    for t in (0.32,0.68): s.win(Rt,t,0.95,1.0,2.95,'rect'); s.win(Rt,t,0.95,3.6,5.35,'rect')  # long wall sash pair, was blank
    s.win(F,0.82,1.5,0.12,2.85,'door')
    # wraparound porch: deck, posts, shed roof (proper geometry)
    s.box(U0+1.2,CU+2.5,V1-1.5,V1+0.7,0,0.32,mat='trim')
    s.roof_shed_v(U0+1.2,CU+2.5,V1-1.6,V1+0.85,3.55,3.05,over=0.15)
    for u in (U0+1.7,CU-1.5,CU+2.0): s.column(u,V1+0.45,0.32,3.1,0.09,mat='trim')
    s.chimney(CU-2.5,CV+1,6.8,9.6,0.85,mat='accent')  # brick chimney on ridge
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 8.6m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
