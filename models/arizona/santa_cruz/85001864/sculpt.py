#!/usr/bin/env python3
"""Miller, Hugo, House (85001864), 750 Petrero, Nogales.
Evidence: NPS nomination Text (Section 7/form) read + Photos PDF viewed, cache-az2-1. Craftsman bungalow 45x30ft, concrete brick, cobblestone foundation/piers, gable asphalt-shingle roof, gable ventilator dormer, exposed rafters, 1/1 double-hung + bay window north, central entry porch cobblestone piers; photo: front dormer, stone porch piers/wall (wall not modelled). Stories OCR unclear, photo 1 story.
MATCH: GERS e04e630f-ea25-4163-8f6e-e38545a0bf99 v1 score 36.8 dist 3.2m area 142.9m2 margin 3.6; ['dist 3.2m']. Anchor=footprint ring vertex-mean, never NRHP point [-110.93546484399997, 31.342534929000067].
Frame: u front width 13.2m at -42.5deg, v depth 9.5m, front +v, centre offset (0,0). No generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="85001864"; NAME='Miller, Hugo, House'; GERS="e04e630f-ea25-4163-8f6e-e38545a0bf99"
ANG=-42.5; EAVE=3.4; TOTAL=5.6; W=13.2; D=9.5; CU=0; CV=0
WALL=[0.62, 0.55, 0.48, 1]; ROOF=[0.5, 0.48, 0.46, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-110.93557100,31.34256782)
FOOTPRINTS=[{'gersId': 'e04e630f-ea25-4163-8f6e-e38545a0bf99', 'version': 1, 'outline': [[-110.935661, 31.3425736], [-110.9355565, 31.3424914], [-110.935481, 31.342562], [-110.9355855, 31.3426443], [-110.935661, 31.3425736]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000021c9acdee1bb5bc0167948e7b2573f40dbc35e28e0bb5bc048293284ad573f40e141b3ebdebb5bc034daaa24b2573f40284701a2e0bb5bc02ba96e89b7573f4021c9acdee1bb5bc0167948e7b2573f40",-110.93557100,31.34256782)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.55)
    # openings on modelled walls (segments F/Bk/Lf/Rt are modelled rect, not footprint bbox)
    s.win(F,.5,1.1,0.2,2.6,'door')
    for t in (.22,.78): s.win(F,t,1.2,1.0,2.7)
    s.win(Rt,.68,1.0,1.0,2.7)
    for t in (.3,.65): s.win(Lf,t,1.0,1.0,2.7); s.win(Bk,t,0.9,1.0,2.6)
    # features/materials refinement
    s.dormer(0,V1-1.1,'N',3.9,w=2.2,h=1.3,depth=1.6)
    s.box(U0+1,U1-1,V1,V1+1.7,2.85,3.05,mat='roof')
    # stage-5: cobblestone foundation band + stacked-stone porch piers/cheek walls
    s.band(U0,U1,V0,V1,0,0.55,mat='accent',off=0.13)
    for u in (U0+1.3,U1-1.3):
        for i in range(7):
            wdt=0.42 if i%2==0 else 0.36; off=0.05 if i%2 else -0.03
            s.box(u-wdt+off,u+wdt+off,V1+1.22,V1+1.98,i*0.41,(i+1)*0.41,mat='accent' if i%2==0 else 'trim')
    for u in (-1.15,1.15):
        for i in range(3):
            s.box(u-0.28,u+0.28,V1+0.5,V1+1.9,i*0.32,(i+1)*0.32,mat='accent' if i%2==0 else 'trim')
    s.brackets(F,3.32,n=12)
    # documented bay window on side elevation with its own shed roof
    s.walls(U1-0.05,U1+0.95,0.1,3.3,0.35,2.95)
    s.roof_shed_u(U1-0.15,U1+1.15,0.0,3.4,3.35,2.95,over=0.08)
    s.win(((U1+0.95,3.3),(U1+0.95,0.1)),.5,1.7,0.95,2.65)
    s.win(((U1,3.3),(U1+0.95,3.3)),.5,0.62,0.95,2.65)
    s.win(((U1+0.95,0.1),(U1,0.1)),.5,0.62,0.95,2.65)
    s.band(U1-0.05,U1+0.95,0.1,3.3,0,0.4,mat='accent',off=0.1)
    s.chimney(U1-1.6,0,4.6,6.2,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.6m from nomination form/photo proportion"+(" and Overture height" if False else "")+"; inference flagged in README.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
