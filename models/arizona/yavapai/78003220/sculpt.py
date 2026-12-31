#!/usr/bin/env python3
"""Clark House (78003220), 109 N. Pleasant, Prescott.
Evidence: 1883 Clark House: two-story wood-frame ~30x45ft, asymmetrical, two-story bay on south side, one-story bay west, L-shaped veranda wrapping southwest corner, low truncated-hip + gabled roof, clapboard with shingles in front gable. Inventory text + front/side photo viewed.
MATCH: Nearest 183.6m2 is Martin/Ling (125 N Pleasant) by latitude ordering; chosen merged 353.6m2 footprint containing Clark/Otis, modelled Clark at south portion, identity_held merged/duplicate. GERS d7292ae9-3087-4aad-a46b-a1c953429f8a v2 score 16.3 dist 23.7m area 353.6m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=13.7m at 90deg, v depth 9.1m, front facade at +v, modelled rect centre offset (-4,0)m from anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78003220"; NAME='Clark House'; GERS="d7292ae9-3087-4aad-a46b-a1c953429f8a"
ANG=90; EAVE=6.4; TOTAL=8.8; W=13.7; D=9.1; CU=-4; CV=0
WALL=[0.84, 0.82, 0.76, 1]; ROOF=[0.46, 0.42, 0.38, 1]; ACCENT=[0.24, 0.26, 0.24, 1]; TEXTURE="siding"
ANCHOR=(-112.46417433,34.54207800)
FOOTPRINTS=[{'gersId': 'd7292ae9-3087-4aad-a46b-a1c953429f8a', 'version': 2, 'outline': [[-112.464284, 34.541997], [-112.464029, 34.541997], [-112.464029, 34.542155], [-112.46421, 34.542155], [-112.46421, 34.542082], [-112.464284, 34.542082], [-112.464284, 34.541997]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000097033dd4b61d5cc0dbc35e286045414051d9b0a6b21d5cc0dbc35e286045414051d9b0a6b21d5cc0732ec55565454140791edc9db51d5cc0732ec55565454140791edc9db51d5cc009e066f16245414097033dd4b61d5cc009e066f16245414097033dd4b61d5cc0dbc35e2860454140",-112.46417433,34.54207800)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(u0,u1,v0,v1,0,EAVE); s.roof_hip(u0,u1,v0,v1,EAVE,TOTAL,3.0,over=0.5)
    s.walls(u1,u1+1.1,v0+1.2,v1-1.2,0,6.4)  # two-story south bay, proud of side wall
    s.roof_hip(u1,u1+1.1,v0+1.2,v1-1.2,6.4,7.5,0.8,over=0.25)
    s.walls(u0-1.0,u0,v1-3.2,v1,0,3.4)  # one-story west bay
    s.roof_hip(u0-1.0,u0,v1-3.2,v1,3.4,4.3,0.7,over=0.2)
    # Stage 2 openings/features on modelled walls
    for t in (0.25,0.55,0.82): s.win(F,t,1.15,1.1,2.9); s.win(F,t,1.15,4.2,6.0)
    s.win(F,0.4,1.1,0.25,2.8,'door')
    for t in (0.3,0.7): s.win(((u1+1.1,v0+1.2),(u1+1.1,v1-1.2)),t,1.15,1.05,2.95); s.win(((u1+1.1,v0+1.2),(u1+1.1,v1-1.2)),t,1.15,4.15,6.05)  # two-story bay windows
    s.win(((u0-1.0,v1),(u0-1.0,v1-3.2)),0.5,1.5,1.05,2.9)  # west bay window
    for t in (0.25,0.55,0.85): s.win(Bk,t,1.1,1.05,2.95); s.win(Bk,t,1.1,4.15,6.05)
    # Stage 3 materials/refinement
    # L veranda attached front + side walls
    s.box(u0,u1,v1,v1+2.2,0,0.4,mat='trim'); s.box(u0-2.2,u0,v0,v1+2.2,0,0.4,mat='trim')
    for u in (u0+0.4,CU-2,CU+2,u1-0.4): s.column(u,v1+1.9,0.4,3.35,0.15)
    for v in (-3,0,2.5): s.column(u0-1.9,v,0.4,3.35,0.15)
    s.box(u0,u1,v1+1.75,v1+2.1,3.15,3.4,mat='trim'); s.box(u0-2.1,u0-1.75,v0,v1+2.1,3.15,3.4,mat='trim')  # veranda beams: columns meet roof
    s.roof_shed_v(u0-2.4,u1+0.2,v1-0.2,v1+2.5,3.85,3.35,over=0.2)
    s.roof_shed_u(u0-2.4,u0,v0,v1+2.5,3.35,3.85,over=0.2)  # L-veranda side roof, no longer missing
    s.roof_gable(CU-2.5,CU+2.5,v1-5,v1,EAVE,TOTAL-0.4,axis='v',over=0.35,gable='trim')  # front gable, shingle-clad
    s.win(((CU-2.5,v1),(CU+2.5,v1)),0.5,1.0,6.7,7.9)  # front-gable window
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.8m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
