#!/usr/bin/env python3
"""Peeples Valley School (07000991), 18205 US 89, Peeples Valley.
Evidence: 1927 one-story woodframe school+teacherage, weatherboard/clapboard, gabled composition-shingle roofs: taller classroom block with large multi-light window band and lower attached teacherage wing, gable vent, flagpole in front. Photos 1-2 viewed.
MATCH: Nearest 204m2 at 19.7m, only plausible candidate (next 293m+); size fits school+teacherage, identity_held assumptive (no road evidence in match). GERS d1e84457-d3d6-40ad-aa61-9bdf10f3b021 v1 score 20.3 dist 19.7m area 204.3m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=19.8m at -90deg, v depth 10.3m, front facade at +v, modelled rect centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07000991"; NAME='Peeples Valley School'; GERS="d1e84457-d3d6-40ad-aa61-9bdf10f3b021"
ANG=-90; EAVE=3.3; TOTAL=5.4; W=19.8; D=10.3; CU=0; CV=0
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.2, 0.24, 0.26, 1]; TEXTURE="siding"
ANCHOR=(-112.72204435,34.28406980)
FOOTPRINTS=[{'gersId': 'd1e84457-d3d6-40ad-aa61-9bdf10f3b021', 'version': 1, 'outline': [[-112.7219857, 34.2841584], [-112.7220976, 34.2841607], [-112.722103, 34.2839812], [-112.7219911, 34.2839789], [-112.7219857, 34.2841584]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000806b8203352e5cc01d716d4d5f2441404921dad8362e5cc07ca7b8605f244140fc5580ef362e5cc0e456f77e5924414032a0281a352e5cc08520ac6b59244140806b8203352e5cc01d716d4d5f244140",-112.72204435,34.28406980)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(-2,u1,v0,v1,0,EAVE); s.roof_gable(-2,u1,v0,v1,EAVE,TOTAL,axis='u',over=0.45)
    s.walls(u0,-2,v0+0.6,v1-0.6,0,3.0); s.roof_gable(u0,-2,v0+0.6,v1-0.6,3.0,4.7,axis='u',over=0.4)
    # Stage 2 openings/features on modelled walls
    s.win(F,0.72,5.2,1.1,2.8)  # classroom window band on modelled front wall
    s.win(F,0.16,1.2,1.1,2.5); s.win(F,0.32,1.0,0.15,2.4,'door')
    s.win(Rt,0.5,1.6,1.6,2.5)
    for t in (0.3,0.65): s.win(Bk,t,1.4,1.1,2.6)
    # Stage 3 materials/refinement
    s.win(Rt,0.5,0.7,3.7,4.4)  # gable vent
    s.column(1.5,v1+3.2,0,8.5,0.05,mat='accent')  # flagpole documented in photo
    s.steps(F,0.32,w=1.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 5.4m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
