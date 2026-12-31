#!/usr/bin/env python3
"""Clear Creek Church (75000362), 3.5 mi. SE of Camp Verde, Camp Verde.
Evidence: Clear Creek Church: tall one-story random-ashlar limestone church/school, steep front-gable shingle roof, central front door with tall window above and small gable window, five tall narrow side windows, stone foundation. Photos front+side viewed.
MATCH: Only plausible candidate 107.3m2 at 20.3m (next 350m+), size/orientation fit church plan; identity_held assumptive. GERS 369ba232-e965-47e0-b878-4753acba68dd v1 score 19.7 dist 20.3m area 107.3m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=8.8m at 0deg, v depth 12.9m, front facade at +v, modelled rect centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="75000362"; NAME='Clear Creek Church'; GERS="369ba232-e965-47e0-b878-4753acba68dd"
ANG=0; EAVE=4.4; TOTAL=7.4; W=8.8; D=12.9; CU=0; CV=0
WALL=[0.82, 0.76, 0.64, 1]; ROOF=[0.48, 0.42, 0.36, 1]; ACCENT=[0.2, 0.2, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-111.82904723,34.52503010)
FOOTPRINTS=[{'gersId': '369ba232-e965-47e0-b878-4753acba68dd', 'version': 1, 'outline': [[-111.829003, 34.5250885], [-111.8290951, 34.5250865], [-111.8290915, 34.5249717], [-111.8289993, 34.5249737], [-111.829003, 34.5250885]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004c5299620ef55bc0bb8097193643414087f1e4e40ff55bc01a89d008364341401079cbd50ff55bc0ab69cd45324341400b7a14530ef55bc04b619456324341404c5299620ef55bc0bb80971936434140",-111.82904723,34.52503010)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(u0,u1,v0,v1,0,EAVE); s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='v',over=0.45)
    # Stage 2 openings/features on modelled walls
    s.win(F,0.5,1.25,0.15,2.9,'door'); s.win(F,0.5,1.1,3.3,5.6)
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(Lf,t,0.95,1.4,3.6); s.win(Rt,t,0.95,1.4,3.6)
    s.win(Bk,0.5,1.1,1.6,3.6)
    # Stage 3 materials/refinement
    s.win(F,0.5,0.65,6.0,6.8)  # small gable window
    s.band(u0,u1,v0,v1,0,0.6,mat='trim',off=0.08)
    s.steps(F,0.5,w=2.0,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 7.4m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
