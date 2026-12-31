#!/usr/bin/env python3
"""Beaver Creek School (16000631), 4810 E. Beaver Creek Rd., Rimrock.
Evidence: 1932 Rock Schoolhouse: one-story rectangular 54x24ft4in unquarried local limestone, medium-pitch front-gable composition-shingle roof, shingled wood gable siding, front/rear entrances centered on short walls, peeled-wood-pole front porch, stone chimney mass (non-functioning), wood hopper windows. Text+elevation figures read; Photos placeholder.
MATCH: Score 90 point-in-footprint 145.7m2 (54x24ft=120m2 plus porch); modelled on footprint axes. GERS 70b2c9bd-d82e-4e71-871d-d8354df9a571 v2 score 90.0 dist 0.0m area 145.7m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=16.5m at 52deg, v depth 7.4m, front facade at +v, modelled rect centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="16000631"; NAME='Beaver Creek School'; GERS="70b2c9bd-d82e-4e71-871d-d8354df9a571"
ANG=52; EAVE=3.6; TOTAL=5.9; W=16.5; D=7.4; CU=0; CV=0
WALL=[0.7, 0.62, 0.5, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.22, 0.26, 0.24, 1]; TEXTURE="stone"
ANCHOR=(-111.76533080,34.65642460)
FOOTPRINTS=[{'gersId': '70b2c9bd-d82e-4e71-871d-d8354df9a571', 'version': 2, 'outline': [[-111.7652366, 34.6564598], [-111.7653115, 34.6565082], [-111.765425, 34.6563894], [-111.7653501, 34.656341], [-111.7652366, 34.6564598]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f1aceea2f9f05bc0c111eedf065441402cf015ddfaf05bc02547f075085441409ca223b9fcf05bc075385f9104544140625ffc7efbf05bc010035dfb02544140f1aceea2f9f05bc0c111eedf06544140",-111.76533080,34.65642460)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(u0,u1,v0,v1,0,EAVE); s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='u',over=0.5,gable='trim')
    # Stage 2 openings/features on modelled walls
    for t in (0.18,0.38,0.62,0.82): s.win(F,t,1.5,1.2,2.9); s.win(Bk,t,1.5,1.2,2.9)
    s.win(Rt,0.5,1.15,0.15,2.7,'door'); s.win(Lf,0.5,1.15,0.15,2.7,'door')
    # Stage 3 materials/refinement
    # peeled-pole porch attached to front long wall
    s.box(-4,4,v1,v1+2.2,2.9,3.1,mat='roof')
    for u in (-3.8,-1.3,1.3,3.8): s.column(u,v1+1.95,0,2.9,0.09,mat='accent')
    s.chimney(5.5,0,4.2,6.6,0.95,mat='wall')
    s.steps(Rt,0.5,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.9m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
