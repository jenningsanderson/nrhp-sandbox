#!/usr/bin/env python3
"""Camp Verde Grammar School (100003126), 435 S Main St., Camp Verde.
Evidence: 1915 quarried-limestone grammar school, cruciform original plan, cross-hipped shingle roof with front-gabled foyer; c.1940/1966 shed-roof additions SE, 1950 rectangular classroom/cafeteria addition 133x30ft with front-gabled roof extending as covered porch along its length; multi-light steel casements. Text summary read; Photos PDF is placeholder, photos embedded in Text PDF.
MATCH: Score 90 point-in-footprint 874.8m2 complex footprint; modelled original+1950 addition massing within footprint extent, identity held for complex plan simplification. GERS c408e6a6-3f93-4961-9d46-74fdf6141960 v2 score 90.0 dist 0.0m area 874.8m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=58m at 15deg, v depth 24m, front facade at +v, modelled rect centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100003126"; NAME='Camp Verde Grammar School'; GERS="c408e6a6-3f93-4961-9d46-74fdf6141960"
ANG=15; EAVE=4.2; TOTAL=6.4; W=58; D=24; CU=0; CV=0
WALL=[0.78, 0.72, 0.6, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.2, 0.26, 0.28, 1]; TEXTURE="stone"
ANCHOR=(-111.85368569,34.56327093)
FOOTPRINTS=[{'gersId': 'c408e6a6-3f93-4961-9d46-74fdf6141960', 'version': 2, 'outline': [[-111.8537083, 34.5632174], [-111.8531695, 34.5633373], [-111.8532107, 34.5634629], [-111.853652, 34.5633646], [-111.8536354, 34.563314], [-111.8537365, 34.5632915], [-111.8537456, 34.5633195], [-111.8538606, 34.5632939], [-111.8538437, 34.5632424], [-111.8538662, 34.5632374], [-111.8538503, 34.5631889], [-111.8538203, 34.5631955], [-111.8538058, 34.5631515], [-111.8536948, 34.5631762], [-111.8537083, 34.5632174]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000b8342328a3f65bc0e2c4fc8117484140761c3f549af65bc0f80ec86f1b4841403a460d019bf65bc03101648d1f4841408f8aff3ba2f65bc0b05cca541c4841404e6d5ff6a1f65bc081b053ac1a484140b2b96a9ea3f65bc0b14e95ef19484140a6c695c4a3f65bc07bd976da1a484140f315eea6a5f65bc0a544b7031a48414052d90b60a5f65bc03bdcb353184841403a0a6bbea5f65bc02971c22918484140828bba7ba5f65bc0307ce992164841404c4ae6fda4f65bc08fe046ca16484140a60815c1a4f65bc0bf982d5915484140fab083efa2f65bc05a71602816484140b8342328a3f65bc0e2c4fc8117484140",-111.85368569,34.56327093)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(-24,-2,v0,v1,0,EAVE); s.roof_hip(-24,-2,v0,v1,EAVE,TOTAL,4.5,over=0.45)
    s.walls(-2,26,v0+2,v1-2,0,3.8); s.roof_gable(-2,26,v0+2,v1-2,3.8,5.35,axis='u',over=0.4)  # 1950 addition, lower than original
    s.walls(-10,-2,v1-2,v1+2.5,0,4.0); s.roof_gable(-10,-2,v1-2,v1+2.5,4.0,6.1,axis='v',over=0.4)  # front-gabled foyer
    s.walls(-20,-13,v0-2.5,v0,0,4.0); s.roof_hip(-20,-13,v0-2.5,v0,4.0,5.8,2.2,over=0.35)  # cruciform rear arm
    # Stage 2 openings/features on modelled walls
    for u in (-22,-18,-14): s.win(((u-1,v1),(u+1,v1)),0.5,2.3,1.0,3.3)  # original front casements, clear of foyer
    for u in (2,7,12,17,22): s.win(((u-1,v1-2),(u+1,v1-2)),0.5,2.7,1.0,3.15)  # 1950 addition multi-light rhythm
    s.win(((-10,v1+2.5),(-2,v1+2.5)),0.5,2.0,0.12,3.1,'door')  # foyer door on foyer wall
    for u in (-22,-18): s.win(((u-1,v0),(u+1,v0)),0.5,2.2,1.0,3.2)
    for u in (4,10,16,22): s.win(((u+1,v0+2),(u-1,v0+2)),0.5,2.5,1.0,3.1)  # addition rear wall
    for t in (0.3,0.7): s.win(((-24,v0),(-24,v1)),t,2.2,1.0,3.2); s.win(((26,v1-2),(26,v0+2)),t,2.2,1.0,3.1)  # end walls
    # Stage 3 materials/refinement
    # covered porch along 1950 addition front, attached to its wall
    s.box(-1,25,v1-2,v1+0.8,3.15,3.35,mat='roof')
    s.box(-1,25,v1+0.55,v1+0.85,2.9,3.18,mat='accent')  # covered-porch beam
    for u in range(0,26,5): s.column(u,v1+0.5,0,3.15,0.17)
    s.box(18,26,v0-1,v0+2,0,3.2,mat='trim'); s.roof_shed_v(18,26,v0-1,v0+2,3.2,3.9,over=0.25)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.4m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
