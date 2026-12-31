#!/usr/bin/env python3
"""Wetmore Post Office (08000860), 682 Co. Rd. 395, Wetmore.
Evidence (text+photos): 1885 one-story stuccoed wood-frame false-front post office/residence, 2410 sq ft L-plan, intersecting gable + shed extensions, corrugated metal roof, stone foundation, concrete porch with steps/rails, faux-ashlar scored stucco below windows. Photo 1 viewed: white false front, porch awning.
MATCH: named candidate score55 dist10m; chosen GERS 21f3f185-639c-4a28-9845-8b6b5106100f v3 score55.0 dist10.0m area214.4m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 15.6m at 175.0deg, v depth 17.5m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='08000860'; NAME='Wetmore Post Office'; GERS='21f3f185-639c-4a28-9845-8b6b5106100f'
ANG=175.0; EAVE=3.6; TOTAL=5.2; W=15.6; D=17.5
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.35, 0.35, 0.38, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco'
ANCHOR=(-105.0848515, 38.236692825)
FOOTPRINTS=[{"gersId":'21f3f185-639c-4a28-9845-8b6b5106100f',"version":3,"outline":[[-105.0848788, 38.2367272], [-105.0849494, 38.2367321], [-105.0849613, 38.2366257], [-105.0847838, 38.2366135], [-105.0847802, 38.236646], [-105.0847997, 38.2366473], [-105.0847857, 38.2367724], [-105.0848731, 38.2367784], [-105.0848788, 38.2367272]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000eb877da76e455ac06d09af134d1e434026b49bcf6f455ac0eab4c93c4d1e43403e3b850170455ac051723dc0491e4340c20e08196d455ac06325e659491e43404b96ee096d455ac0575d876a4a1e43407b8db85b6d455ac0e6176f754a1e4340c82a00216d455ac0374cd98e4e1e4340d933958f6e455ac019332ec14e1e4340eb877da76e455ac06d09af134d1e4340',-105.0848515,38.236692825)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,5.2,axis="v",over=0.4)
    s.prism([(-W2,D2-0.35),(W2,D2-0.35),(W2,D2+0.15),(-W2,D2+0.15)],0,5.2,mat="wall",cap="wall")  # false front
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,3.15,"rect")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.88,1.25,0.9,3.15,"rect")
    s.win(Bk,0.12,1.05,0.9,3.15,"rect")
    s.win(Bk,0.88,1.05,0.9,3.15,"rect")
    s.win(Lf,0.18,1.0,0.9,3.15,"rect"); s.win(Rt,0.18,1.0,0.9,3.15,"rect")
    s.win(Lf,0.34,1.0,0.9,3.15,"rect"); s.win(Rt,0.34,1.0,0.9,3.15,"rect")
    s.win(Lf,0.5,1.0,0.9,3.15,"rect"); s.win(Rt,0.5,1.0,0.9,3.15,"rect")
    s.win(Lf,0.66,1.0,0.9,3.15,"rect"); s.win(Rt,0.66,1.0,0.9,3.15,"rect")
    s.win(Lf,0.82,1.0,0.9,3.15,"rect"); s.win(Rt,0.82,1.0,0.9,3.15,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.prism([(-5.6,D2),(5.6,D2),(5.6,D2+1.9),(-5.6,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-5.6,D2),(5.6,D2),(5.6,D2+1.9),(-5.6,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-5.6,D2+1.65,0.48,3.05,0.12)
    s.column(-1.9,D2+1.65,0.48,3.05,0.12)
    s.column(1.9,D2+1.65,0.48,3.05,0.12)
    s.column(5.6,D2+1.65,0.48,3.05,0.12)
    s.prism([(6.0,-0.4),(6.8,-0.4),(6.8,0.4),(6.0,0.4)],3.1,5.8,mat="wall",cap="trim")  # chimney
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
