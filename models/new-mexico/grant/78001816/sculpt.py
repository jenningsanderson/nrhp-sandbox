#!/usr/bin/env python3
"""L. C. Ranch Headquarters (78001816), Off U.S. 260, Gila.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Adobe ranch headquarters: original U-shaped flat-roof adobe house with vigas/zaguan, post-1890 fifteen-room Victorian L addition making E plan, entire house pitched roof, portal along 187ft front (south), larger windows/higher ceilings in addition, store/post office across road not modelled. Photos 1-2 viewed (store + house front through trees).
MATCH: Nearest footprint 15.9m, score 24.1, assumptive: large 558m2 footprint fits E-plan house scale; second candidate 191m2 at 16.8m could be an outbuilding - identity provisional. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 42m at 168deg, v depth 15m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001816"; NAME='L. C. Ranch Headquarters'; GERS="428d5312-aafb-4528-9023-7ba4ea4e71d5"
ANG=168; EAVE=3.6; TOTAL=5.0; W=48; D=12.5; CU=0; CV=0
WALL=[0.72, 0.58, 0.44, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.35, 0.25, 0.18, 1]; TEXTURE='stucco'
ANCHOR=(-108.58132874, 32.96438943)
FOOTPRINTS=[
 {'gersId': '428d5312-aafb-4528-9023-7ba4ea4e71d5', 'version': 4, 'outline': [[-108.5813399, 32.9644221], [-108.5815442, 32.9644582], [-108.581577, 32.9643279], [-108.5811697, 32.964256], [-108.5811415, 32.964368], [-108.5812597, 32.9643889], [-108.581251, 32.9644234], [-108.5813358, 32.9644383], [-108.5813399, 32.9644221]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000099744ac34255bc01385f12e727b40406c0b2a0538255bc0f5adc55d737b4040c5c6bc8e38255bc0688fbc186f7b404046bb65e231255bc0637c98bd6c7b40404c361e6c31255bc08ba71e69707b4040e67ee25b33255bc00e107118717b40401bf1643733255bc0a23fd939727b40409e3f129b34255bc042c1d6b6727b4040099744ac34255bc01385f12e727b4040',-108.58132874,32.96438943)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
W2=W/2; D2=D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.walls(-W2,-W2+7,-D2-6,-D2,0,EAVE); s.walls(-3.5,3.5,-D2-6,-D2,0,EAVE); s.walls(W2-7,W2,-D2-6,-D2,0,EAVE)  # E-plan rear prongs
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.35)
    for a,b in ((-W2,-W2+7),(-3.5,3.5),(W2-7,W2)): s.roof_gable(a,b,-D2-6,-D2,EAVE,TOTAL-0.5,axis='v',over=0.3)  # pitched roofs over all three E-plan rear prongs (were roofless)
    # Stage 2: openings/features
    for t in (0.07,0.18,0.29,0.40): s.win(F,t,1.3,0.85,2.8,'rect')  # original adobe (west), enlarged
    for t in (0.60,0.71,0.82,0.93): s.win(F,t,1.75,0.65,3.05,'rect')  # larger Victorian-addition windows (east)
    s.win(F,0.125,1.15,0.12,2.7,'door'); s.win(F,0.875,1.3,0.12,2.85,'door')  # front doors under portal
    for t in (0.25, 0.75): s.win(Lf,t,0.95,1.00,2.50,'rect'); s.win(Rt,t,0.95,1.00,2.50,'rect'); s.win(Bk,t,0.95,1.00,2.50,'rect')
    s.win(F,0.5,1.6,0.15,2.85,'door')
    # Stage 3: materials/refinement
    # Stage 6: front widened toward documented 187 ft portal, roof lowered,
    # sloped portal, legible zaguan with piers and recessed passage.
    s.roof_shed_v(-W2,W2,D2-0.2,D2+2.7,3.55,3.08,over=0.2)  # sloped portal roof
    for i in range(13): s.column(-W2+1.6+i*3.73,D2+2.45,0,3.08,0.15,mat='accent')
    s.box(-2.3,-1.75,D2-0.15,D2+0.55,0,3.4,mat='wall'); s.box(1.75,2.3,D2-0.15,D2+0.55,0,3.4,mat='wall')  # zaguan piers
    s.box(-2.3,2.3,D2-0.15,D2+0.55,3.05,3.45,mat='wall')  # zaguan arch head
    s.box(-1.7,1.7,D2-0.55,D2-0.3,0,3.0,mat='accent')  # recessed dark passage
    s.win(((-1.75,D2+0.55),(1.75,D2+0.55)),0.5,3.3,0.05,3.15,'arch')  # zaguan arch, full height
    for u in range(-22,23,3): s.box(u-0.12,u+0.12,D2-0.2,D2+0.85,3.32,3.54,mat='accent')  # viga ends over portal
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.6m from nomination form, photo proportion and footprint scale; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
