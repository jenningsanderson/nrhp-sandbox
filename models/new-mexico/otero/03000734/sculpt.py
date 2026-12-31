#!/usr/bin/env python3
"""Alamogordo Woman's Club (03000734), SE corner of 12th St. and Indiana Ave., Alamogordo.
Evidence: 1936 WPA one-story Pueblo Revival, adobe/stucco, rectangular 80x52ft incl. 10ft portal along north front on five round wood posts with corbels/vigas, flat asphalt roof stepped/mixtilinear parapet, tapered corner pilasters, canales, double 10-light doors, exterior chimney south wall. Photos 1-2 viewed.
MATCH: score 39.6 nearest 0.4m, but footprint is an 80m2 fragment of the 80x52ft building; model at nomination dims centred on fragment anchor, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 24.4m at 0deg, v depth 15.8m, front facade at +v, centre offset (0,0).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000734"; NAME="Alamogordo Woman's Club"; GERS="f94da225-2fd6-4353-8e2a-2da0e8f1a262"
ANG=0; EAVE=5.2; TOTAL=6.2; W=24.4; D=15.8; CU=0; CV=0
WALL=[0.93, 0.89, 0.8, 1]; ROOF=[0.66, 0.6, 0.5, 1]; ACCENT=[0.22, 0.14, 0.09, 1]; TEXTURE='stucco'
ANCHOR=(-105.9567039,32.90350745)
FOOTPRINTS=[
 {'gersId': 'f94da225-2fd6-4353-8e2a-2da0e8f1a262', 'version': 4, 'outline': [[-105.9567497, 32.9035507], [-105.9567479, 32.9034629], [-105.9566581, 32.9034642], [-105.9566599, 32.903552], [-105.9567497, 32.9035507]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000004dfd17633b7d5ac09263a18ca773404011418b5b3b7d5ac01d531caca4734040063de5e2397d5ac0ac0d04b7a473404042f971ea397d5ac0211e8997a77340404dfd17633b7d5ac09263a18ca7734040',-105.9567039,32.90350745)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): arched arcade portal wall replacing posts/slab, stepped-mixtilinear parapet with corner piers, light gravel roof (dark band removed), tall french doors/windows behind portal, sparse sides/no rear row
    s=UVSculptor(PTS,T,_th)
    # main block set back; portal is an arched arcade wall (photo), not posts+slab
    s.walls(U0,U1,V0,V1-3.0,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1-2.85,EAVE,TOTAL-0.35,mat='roof')  # flat gravel roof
    s.walls(U0+1.5,U1-1.5,V1-3.0,V1,0,3.9)  # portal volume
    s.box(U0+1.2,U1-1.2,V1-3.2,V1+0.3,3.9,4.25,mat='wall')  # portal roof/parapet
    PF=((U0+1.5,V1),(U1-1.5,V1))
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(PF,t,2.3,0.12,3.35,'arch')  # arcade openings
    for i in range(11): s.box(U0+2.6+i*1.95-0.12,U0+2.6+i*1.95+0.12,V1,V1+0.75,3.55,3.8,mat='accent')  # vigas
    # tall french doors/windows on wall behind portal
    BF=((U0,V1-3.0),(U1,V1-3.0))  # wall BEHIND portal (F is portal face)
    for t in (0.24,0.76): s.win(BF,t,1.9,0.12,3.1,'door')
    for t in (0.08,0.42,0.58,0.92): s.win(BF,t,1.15,0.55,3.15,'rect')
    for t in (0.25,0.55,0.85): s.win(Lf,t,0.95,1.15,2.85,'rect')
    s.win(Rt,0.45,0.95,1.15,2.85,'rect')  # sparse sides, no rear row
    # stepped/mixtilinear parapet: raised centre + corner piers, molded coping
    s.box(CU-7.5,CU+7.5,V1-3.35,V1-2.7,TOTAL-0.35,TOTAL+0.55,mat='wall')
    s.box(CU-4.5,CU+4.5,V1-3.35,V1-2.7,TOTAL+0.55,TOTAL+0.95,mat='wall')
    for u in (U0+0.4,U1-0.4): s.box(u-0.55,u+0.55,V1-3.4,V1-2.6,TOTAL-0.35,TOTAL+0.35,mat='wall')
    s.band(U0,U1,V0,V1-3.0,EAVE+0.55,EAVE+0.8,mat='trim',off=0.07)  # coping line
    for u in (U0+0.35,U1-0.35): s.box(u-0.5,u+0.5,V0-0.1,V0+0.9,0,EAVE,mat='wall')  # tapered corner pilasters (rear)
    s.chimney(CU,V0+0.35,3.2,6.9,0.95,mat='wall')  # exterior south chimney
    s.steps(PF,0.5,w=5.0,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 6.2m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
