#!/usr/bin/env python3
"""El Monte Hotel (90000870), 925 First Ave., Monte Vista.
Evidence (text+photos): 1930 three-story Spanish/Pueblo stucco-brick hotel central block flanked wings U-plan upper floors, symmetrical facade 20-pane casements storefront windows, vigas, tiled roof elements curvilinear gable 3 arched openings, marquee log ends. Photo 1 viewed: 3-story stucco hotel storefronts.
MATCH: point-in score90; chosen GERS 7d2aa6f8-e8c8-4527-a5e0-85a4652a6576 v4 score90.0 dist0.0m area1845.3m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 71.7m at 1.2deg, v depth 32.4m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='90000870'; NAME='El Monte Hotel'; GERS='7d2aa6f8-e8c8-4527-a5e0-85a4652a6576'
ANG=1.2; EAVE=10.5; TOTAL=11.6; W=71.7; D=32.4
WALL=[0.78, 0.68, 0.55, 1]; ROOF=[0.62, 0.36, 0.28, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco/brick'
ANCHOR=(-106.14613392777778, 37.5807901)
FOOTPRINTS=[{"gersId":'7d2aa6f8-e8c8-4527-a5e0-85a4652a6576',"version":4,"outline":[[-106.1463636, 37.5809009], [-106.1466129, 37.5808969], [-106.1466058, 37.5806207], [-106.145949, 37.5806313], [-106.1459518, 37.5807417], [-106.1459062, 37.5807425], [-106.1459036, 37.5806405], [-106.1457937, 37.5806423], [-106.1457972, 37.5807804], [-106.1458884, 37.5807789], [-106.1458902, 37.5808523], [-106.1461208, 37.5808486], [-106.1461227, 37.5809218], [-106.1462621, 37.5809196], [-106.1462601, 37.58084], [-106.146311, 37.5808392], [-106.1463103, 37.5808125], [-106.1463613, 37.5808117], [-106.1463636, 37.5809009]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000013000000cad46e055e895ac0c6dbeff55aca4240fdaa121b62895ac084ec61d45aca4240da194bfd61895ac0b8f072c751ca42409278793a57895ac059445e2052ca4240b6f2374657895ac0337678be55ca42402752f58656895ac0da722ec555ca424098970d7c56895ac0d61d8b6d52ca42409f5d19af54895ac04d96a47c52ca42404c76c7bd54895ac033141c0357ca424069b74c3c56895ac07ada86f656ca4240a473d94356895ac03727405e59ca4240fc500e0b5a895ac0b576363f59ca4240026d06135a895ac0484442a55bca42403c09b65b5c895ac07ecdcd925bca42406c8d52535c895ac0b51a12f758ca4240e202d0285d895ac00e1e5cf058ca42405964e0255d895ac0d34d621058ca42409a39c9fb5d895ac02c51ac0958ca4240cad46e055e895ac0c6dbeff55aca4240',-106.14613392777778,37.5807901)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat="roof",cap="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.05,0.9,3.05,"arch")
    s.win(F,0.215,1.05,0.9,3.05,"arch")
    s.win(F,0.31,1.05,0.9,3.05,"arch")
    s.win(F,0.405,1.05,0.9,3.05,"arch")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.595,1.05,0.9,3.05,"arch")
    s.win(F,0.69,1.05,0.9,3.05,"arch")
    s.win(F,0.785,1.05,0.9,3.05,"arch")
    s.win(F,0.88,1.05,0.9,3.05,"arch")
    s.win(Bk,0.12,1.05,0.9,3.05,"arch")
    s.win(Bk,0.229,1.05,0.9,3.05,"arch")
    s.win(Bk,0.337,1.05,0.9,3.05,"arch")
    s.win(Bk,0.446,1.05,0.9,3.05,"arch")
    s.win(Bk,0.554,1.05,0.9,3.05,"arch")
    s.win(Bk,0.663,1.05,0.9,3.05,"arch")
    s.win(Bk,0.771,1.05,0.9,3.05,"arch")
    s.win(Bk,0.88,1.05,0.9,3.05,"arch")
    s.win(Lf,0.18,1.0,0.9,3.05,"arch"); s.win(Rt,0.18,1.0,0.9,3.05,"arch")
    s.win(Lf,0.308,1.0,0.9,3.05,"arch"); s.win(Rt,0.308,1.0,0.9,3.05,"arch")
    s.win(Lf,0.436,1.0,0.9,3.05,"arch"); s.win(Rt,0.436,1.0,0.9,3.05,"arch")
    s.win(Lf,0.564,1.0,0.9,3.05,"arch"); s.win(Rt,0.564,1.0,0.9,3.05,"arch")
    s.win(Lf,0.692,1.0,0.9,3.05,"arch"); s.win(Rt,0.692,1.0,0.9,3.05,"arch")
    s.win(Lf,0.82,1.0,0.9,3.05,"arch"); s.win(Rt,0.82,1.0,0.9,3.05,"arch")
    s.win(F,0.12,1.05,4.5,6.55,"arch")
    s.win(F,0.215,1.05,4.5,6.55,"arch")
    s.win(F,0.31,1.05,4.5,6.55,"arch")
    s.win(F,0.405,1.05,4.5,6.55,"arch")
    s.win(F,0.5,1.05,4.5,6.55,"arch")
    s.win(F,0.595,1.05,4.5,6.55,"arch")
    s.win(F,0.69,1.05,4.5,6.55,"arch")
    s.win(F,0.785,1.05,4.5,6.55,"arch")
    s.win(F,0.88,1.05,4.5,6.55,"arch")
    s.win(Bk,0.12,1.05,4.5,6.55,"arch")
    s.win(Bk,0.229,1.05,4.5,6.55,"arch")
    s.win(Bk,0.337,1.05,4.5,6.55,"arch")
    s.win(Bk,0.446,1.05,4.5,6.55,"arch")
    s.win(Bk,0.554,1.05,4.5,6.55,"arch")
    s.win(Bk,0.663,1.05,4.5,6.55,"arch")
    s.win(Bk,0.771,1.05,4.5,6.55,"arch")
    s.win(Bk,0.88,1.05,4.5,6.55,"arch")
    s.win(Lf,0.18,1.0,4.5,6.55,"arch"); s.win(Rt,0.18,1.0,4.5,6.55,"arch")
    s.win(Lf,0.308,1.0,4.5,6.55,"arch"); s.win(Rt,0.308,1.0,4.5,6.55,"arch")
    s.win(Lf,0.436,1.0,4.5,6.55,"arch"); s.win(Rt,0.436,1.0,4.5,6.55,"arch")
    s.win(Lf,0.564,1.0,4.5,6.55,"arch"); s.win(Rt,0.564,1.0,4.5,6.55,"arch")
    s.win(Lf,0.692,1.0,4.5,6.55,"arch"); s.win(Rt,0.692,1.0,4.5,6.55,"arch")
    s.win(Lf,0.82,1.0,4.5,6.55,"arch"); s.win(Rt,0.82,1.0,4.5,6.55,"arch")
    s.win(F,0.12,1.05,8.0,10.05,"arch")
    s.win(F,0.215,1.05,8.0,10.05,"arch")
    s.win(F,0.31,1.05,8.0,10.05,"arch")
    s.win(F,0.405,1.05,8.0,10.05,"arch")
    s.win(F,0.5,1.05,8.0,10.05,"arch")
    s.win(F,0.595,1.05,8.0,10.05,"arch")
    s.win(F,0.69,1.05,8.0,10.05,"arch")
    s.win(F,0.785,1.05,8.0,10.05,"arch")
    s.win(F,0.88,1.05,8.0,10.05,"arch")
    s.win(Bk,0.12,1.05,8.0,10.05,"arch")
    s.win(Bk,0.229,1.05,8.0,10.05,"arch")
    s.win(Bk,0.337,1.05,8.0,10.05,"arch")
    s.win(Bk,0.446,1.05,8.0,10.05,"arch")
    s.win(Bk,0.554,1.05,8.0,10.05,"arch")
    s.win(Bk,0.663,1.05,8.0,10.05,"arch")
    s.win(Bk,0.771,1.05,8.0,10.05,"arch")
    s.win(Bk,0.88,1.05,8.0,10.05,"arch")
    s.win(Lf,0.18,1.0,8.0,10.05,"arch"); s.win(Rt,0.18,1.0,8.0,10.05,"arch")
    s.win(Lf,0.308,1.0,8.0,10.05,"arch"); s.win(Rt,0.308,1.0,8.0,10.05,"arch")
    s.win(Lf,0.436,1.0,8.0,10.05,"arch"); s.win(Rt,0.436,1.0,8.0,10.05,"arch")
    s.win(Lf,0.564,1.0,8.0,10.05,"arch"); s.win(Rt,0.564,1.0,8.0,10.05,"arch")
    s.win(Lf,0.692,1.0,8.0,10.05,"arch"); s.win(Rt,0.692,1.0,8.0,10.05,"arch")
    s.win(Lf,0.82,1.0,8.0,10.05,"arch"); s.win(Rt,0.82,1.0,8.0,10.05,"arch")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.32,3.55,mat="trim",off=0.06)
    s.band(-W2,W2,-D2,D2,6.82,7.05,mat="trim",off=0.06)
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-7.0,D2+1.65,0.48,3.05,0.12)
    s.column(-3.5,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(3.5,D2+1.65,0.48,3.05,0.12)
    s.column(7.0,D2+1.65,0.48,3.05,0.12)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 11.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
