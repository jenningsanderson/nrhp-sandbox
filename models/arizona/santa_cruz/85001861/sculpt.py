#!/usr/bin/env python3
"""Hotel Blanca (85001861), 701 Morley, Nogales.
Evidence: NPS nomination Text (Section 7/form) read + Photos PDF viewed, cache-az2-1. 1917 2-story cast-concrete stucco Hotel Blanca, flat corrugated-steel roof, pressed-metal cornice, 1/1 + French wood windows, corner storefront bay, wrought-iron balcony railings, offset entries each facade; photo: 5 arched upper bays, 3 balconies, display windows below. Documented (l)150x(w)40ft: 12.2m front (5 bays in photo) x 45.7m length; footprint 29x12.1m/350m2 is partial, so stage-5 models full documented length extending rearward (SE) from the footprint front end, flagged held.
MATCH: GERS d9806455-96f3-49df-921b-a41ef6186f98 v2 score 90.0 dist 0.0m area 350.4m2 margin 53.9; ['point-in-footprint', 'dist 0.0m']. Anchor=footprint ring vertex-mean, never NRHP point [-110.93425730199999, 31.34050421300003].
Frame: u front width 12.2m at 37.4deg, v length 45.7m, front +v (NW end), centre offset (0,-8.35) so front aligns footprint NW end. No generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="85001861"; NAME='Hotel Blanca'; GERS="d9806455-96f3-49df-921b-a41ef6186f98"
ANG=37.4; EAVE=7.0; TOTAL=7.4; W=12.2; D=45.7; CU=0; CV=-8.35
WALL=[0.58, 0.46, 0.38, 1]; ROOF=[0.45, 0.45, 0.47, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-110.93423665,31.34042825)
FOOTPRINTS=[{'gersId': 'd9806455-96f3-49df-921b-a41ef6186f98', 'version': 2, 'outline': [[-110.9341949, 31.3402912], [-110.9340933, 31.340357], [-110.9342784, 31.3405653], [-110.93438, 31.3404995], [-110.9341949, 31.3402912]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c2e567d9c9bb5bc0d91df7521d573f406aba432fc8bb5bc0f5f6e7a221573f40fd56a137cbbb5bc006a799492f573f405682c5e1ccbb5bc0eacda8f92a573f40c2e567d9c9bb5bc0d91df7521d573f40",-110.93423665,31.34042825)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE-0.18,EAVE,mat='roof'); s.band(U0,U1,V0,V1,EAVE-0.55,EAVE+0.25,mat='wall',off=0.08)
    # openings on modelled walls (segments F/Bk/Lf/Rt are modelled rect, not footprint bbox)
    # stage-5: 5 arched bays on the 40ft front; long side walls carry the 150ft rhythm
    for t in (.1,.3,.5,.7,.9): s.win(F,t,0.95,4.0,6.2,'arch')
    s.win(F,.12,1.0,0.2,2.8,'door'); s.win(F,.62,1.4,0.2,3.0,'door')
    for t in (.37,.87): s.win(F,t,1.9,0.6,3.0)
    for t in (.08,.2,.32,.44,.56,.68,.8,.92):
        s.win(Lf,t,0.9,4.0,6.0,'arch'); s.win(Rt,t,0.9,4.0,6.0,'arch')
    for t in (.14,.34,.54,.74,.9):
        s.win(Lf,t,1.0,0.4,2.9,'arch'); s.win(Rt,t,1.0,0.8,2.8)
    for t in (.25,.5,.75): s.win(Bk,t,0.9,4.0,6.0); s.win(Bk,t,0.9,0.8,2.8)
    # features/materials refinement
    s.band(U0,U1,V0,V1,6.55,7.05,mat='trim',off=0.12)
    for t in (.1,.5,.9):
     u=U0+W*t; s.box(u-0.75,u+0.75,V1,V1+0.75,3.75,3.9,mat='trim'); s.rail(((u-0.75,V1+0.72),(u+0.75,V1+0.72)),3.9,4.75,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 7.4m from nomination form/photo proportion"+(" and Overture height" if False else "")+"; inference flagged in README.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
