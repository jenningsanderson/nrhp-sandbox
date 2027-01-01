#!/usr/bin/env python3
"""Spring House-Moynahan House (100006292), 53 South Pine St., Alma, Colorado.
Evidence: NO digitized evidence: Text PDF placeholder, Photos PDF placeholder. Form inferred only: main house footprint candidate 192m2/19.2x13.5m height 4.3m, Alma mining-town house assumed two-story gable frame — NOT documented. Small 20m2 candidate is spring house.
MATCH: explicit: spring-house candidate0 20m2 score34 rejected as ancillary; main house candidate1 score33 dist7m chosen size convergence flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 46.6deg, W=19.2m D=13.5m centred CU=0.04 CV=-0.07 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100006292"; NAME='Spring House-Moynahan House'; GERS="42ae2d20-6b94-4923-8b61-8ac36b7b2606"
ANG=46.6; EAVE=6.2; TOTAL=9.0; W=19.2; D=13.5; CU=0.04; CV=-0.07
WALL=[0.8, 0.72, 0.6, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood'
ANCHOR=(-106.06205836666668,39.282223316666666)
FOOTPRINTS=[
 {'gersId': '42ae2d20-6b94-4923-8b61-8ac36b7b2606', 'version': 2, 'outline': [[-106.0620384, 39.2823274], [-106.0621907, 39.282202], [-106.0621355, 39.2821618], [-106.0620602, 39.2822237], [-106.0620012, 39.2821808], [-106.0619242, 39.2822442], [-106.0620384, 39.2823274]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000028C6E86FF8835AC0E2E1E24D23A4434062A7B3EEFA835AC0D26EF4311FA44340EB1A2D07FA835AC01A97BBE01DA44340875858CBF8835AC0FCD3FCE71FA443400494E1D3F7835AC091C71D801EA443402F75EB90F6835AC02B3EF49320A4434028C6E86FF8835AC0E2E1E24D23A44340",-106.06205836666668,39.282223316666666)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=4; SB=3
    for i,(h0,h1) in enumerate([(0.9, 2.55), (4.1, 5.65)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'candidate height 4.3m below assumed eave; inferred.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
