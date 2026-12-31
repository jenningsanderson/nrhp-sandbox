#!/usr/bin/env python3
"""St. Joseph Apache Mission Church (04001588), 626 Mission Trail, Mescalero.
Evidence: 1920-39 Late Gothic Revival solid sandstone church, cruciform 131x60ft, eaves 50ft, ridge 80ft, bell tower SW corner cross at 103ft, west facade double doors segmental arch, three 15ft windows above, buttresses, south 22x12ft window sets, barrel-tile roof, parapeted gables with white crosses. Photos 1-2 viewed.
MATCH: reassigned by name: 'Saint Josephs Mission' candidate 173.2m from NRHP point (point offset NE); size 876m2/bbox 47x25 fits 131x60ft cruciform church; no nearer church candidate. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18.3m at 90deg, v depth 40m, front facade at +v, centre offset (-1.2,5.4).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="04001588"; NAME='St. Joseph Apache Mission Church'; GERS="c0b866ec-0592-46f6-9597-9a1dd09b5774"
ANG=90; EAVE=15.2; TOTAL=24.4; W=18.3; D=40; CU=-1.2; CV=5.4
WALL=[0.66, 0.56, 0.44, 1]; ROOF=[0.6, 0.32, 0.2, 1]; ACCENT=[0.12, 0.17, 0.24, 1]; TEXTURE='stone'
ANCHOR=(-105.76758548,33.15495862)
FOOTPRINTS=[
 {'gersId': 'c0b866ec-0592-46f6-9597-9a1dd09b5774', 'version': 2, 'outline': [[-105.767244, 33.1550981], [-105.7677258, 33.1550849], [-105.7677203, 33.1549437], [-105.7677411, 33.1549432], [-105.7677384, 33.1548731], [-105.7676375, 33.1548758], [-105.7676392, 33.1549196], [-105.7672375, 33.1549306], [-105.767244, 33.1550981]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000580394861a715ac0fb952941da934040e8d2646b22715ac03dcd6ed2d99340406b3e535422715ac0511cf631d5934040e21291ab22715ac0695ec42dd593404089f83da022715ac0dcc3b9e1d2934040ba6b09f920715ac08ef85ff8d29340402bc82a0021715ac034c1cb67d4934040f2b0506b1a715ac0281312c4d4934040580394861a715ac0fb952941da934040',-105.76758548,33.15495862)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): cruciform nave+transept massing with crossing gables, three 15ft west windows, belfry openings, single tall Gothic side system (competing small windows removed), stepped buttresses
    s=UVSculptor(PTS,T,_th)
    # cruciform plan: nave + transepts (60ft across), west front at +v
    s.walls(CU-6.2,CU+6.2,V0,V1,0,EAVE)
    s.roof_gable(CU-6.2,CU+6.2,V0,V1,EAVE,TOTAL,axis='v',over=0.35)
    TY=CV-6  # transept centre toward east end
    s.walls(U0,U1,TY-5.2,TY+5.2,0,EAVE-1.2)
    s.roof_gable(U0,U1,TY-5.2,TY+5.2,EAVE-1.2,TOTAL-2.2,axis='u',over=0.35)
    # SW bell tower with belfry openings on two faces + pyramidal tile cap + cross
    s.walls(U0-1.5,U0+3.6,V1-7.5,V1,0,26)
    s.pyramid(U0+1.05,V1-3.75,2.9,4.1,26,29.6)
    s.win(((U0-1.5,V1),(U0+3.6,V1)),0.5,1.7,21.5,25.2,'gothic')
    s.win(((U0-1.5,V1-7.5),(U0-1.5,V1)),0.5,1.7,21.5,25.2,'gothic')
    s.column(U0+1.05,V1-3.75,29.6,31.4,0.09,mat='trim'); s.box(U0+0.35,U0+1.75,V1-3.84,V1-3.66,30.5,30.68,mat='trim')
    # west front: double doors, THREE 15ft windows, flanking art-glass, buttresses
    s.win(F,0.5,2.4,0.12,4.2,'door')
    for t in (0.36,0.5,0.64): s.win(F,t,1.25,6.2,10.8,'arch')
    for t in (0.14,0.86): s.win(F,t,1.1,1.4,5.6,'gothic')
    for u in (CU-5.4,CU+5.4):
        s.box(u-0.95,u+0.95,V1,V1+1.5,0,7.5,mat='wall'); s.box(u-0.75,u+0.75,V1,V1+1.15,7.5,12.2,mat='wall')
    s.box(CU-0.09,CU+0.09,V1+0.1,V1+0.28,19.5,21.9,mat='trim'); s.box(CU-0.7,CU+0.7,V1+0.1,V1+0.28,20.9,21.08,mat='trim')  # white gable cross
    # single tall narrow Gothic system on nave sides (no competing small windows)
    for t in (0.16,0.36,0.56,0.76):
        s.win(((CU-6.2,V0),(CU-6.2,V1)),t,1.7,2.6,9.4,'gothic')
        s.win(((CU+6.2,V1),(CU+6.2,V0)),t,1.7,2.6,9.4,'gothic')
    for seg in (((U0,TY-5.2),(U0,TY+5.2)),((U1,TY+5.2),(U1,TY-5.2))):
        s.win(seg,0.5,2.2,2.8,9.8,'gothic')  # transept end windows
    for v in (V0+6,V0+14,V0+22):  # side buttresses
        s.box(CU-7.7,CU-6.2,v-0.8,v+0.8,0,6.5,mat='wall'); s.box(CU+6.2,CU+7.7,v-0.8,v+0.8,0,6.5,mat='wall'); s.box(CU-7.15,CU-6.2,v-0.65,v+0.65,6.5,11.5,mat='wall'); s.box(CU+6.2,CU+7.15,v-0.65,v+0.65,6.5,11.5,mat='wall')  # stepped buttresses, full depth
    s.win(((CU-6.2,V0),(CU+6.2,V0)),0.5,2.0,3.0,10.5,'gothic')  # east chancel window (was blank)
    s.box(CU-0.09,CU+0.09,V0-0.28,V0-0.1,16.5,18.9,mat='trim'); s.box(CU-0.7,CU+0.7,V0-0.28,V0-0.1,17.7,17.88,mat='trim')  # east gable cross
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 15.2m/total 24.4m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
