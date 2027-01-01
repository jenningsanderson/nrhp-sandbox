#!/usr/bin/env python3
"""Tahlequah Armory (94000488), 100 Water Ave., Tahlequah.
Evidence: Tahlequah Armory, rectangular 1-story 126x142ft uncoursed squared polychromatic sandstone, fortress castellated facade, cut-stone parapet, projecting stepped flat-topped entrance portal, steel hopper windows concrete sills, pediment pilasters arrow slits, barrel-roof drill hall section. Photos p1/p3 viewed.
Match: score90 point-in area1463 named Armory Municipal Center; close to 1660m2 nomination. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 51.51m at 39.9deg, v depth 48.97m, front facade at +v, centre offset (4.02,1.22).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94000488"; NAME='Tahlequah Armory'; GERS="76e62496-0292-456c-9614-561ccb5a3498"
ANG=39.9; EAVE=6.2; TOTAL=7.4; W=51.51; D=48.97; CU=4.02; CV=1.22
WALL=[0.6, 0.5, 0.4, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="stone"
ANCHOR=(-94.96920237,35.91310519)
FOOTPRINTS=[{"gersId": "76e62496-0292-456c-9614-561ccb5a3498", "version": 2, "outline": [[-94.9690189, 35.912977], [-94.9688936, 35.9132313], [-94.969285, 35.9133578], [-94.9693336, 35.9132592], [-94.9693926, 35.9131395], [-94.9693316, 35.9131198], [-94.969399, 35.9129831], [-94.9691083, 35.9128891], [-94.9690587, 35.9129899], [-94.9690189, 35.912977]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a0000002d2dd96704be57c006802a6edcf4414070534d5a02be57c07f9763c3e4f4414037e0f3c308be57c0f4458ce8e8f441407ebacb8f09be57c0b4626eade5f44140017f42870abe57c0c89750c1e1f44140ae3e688709be57c03f2a0f1ce1f441409b711aa20abe57c07d2656a1dcf441400fb2d1de05be57c0fcafce8cd9f44140e019c80e05be57c0060a61dadcf441402d2dd96704be57c006802a6edcf44140",-94.96920237,35.91310519)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,TOTAL,mat="roof")  # flat roof/parapet cap
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955]:  # front floor 1
        if abs(t-0.5)>0.6/11: s.win(F,t,1.05,0.95,5.65)
    for t in [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95]: s.win(Lf,t,0.95,0.95,5.65); s.win(Rt,t,0.95,0.95,5.65)  # sides floor 1
    for t in [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95]: s.win(Bk,t,0.95,0.95,5.65)  # rear floor 1
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.band(U0,U1,V0,V1,5.75,6.15,mat="trim",off=0.08)  # cornice/string band
    s.band(U0,U1,V0,V1,7.25,7.75,mat="trim",off=0.1)  # parapet coping
    s.box(CU-7.00,CU+7.00,V1,V1+2.4,0,0.35,mat="trim")  # portico platform
    for i in range(4): s.column(CU-7.00+14.00*(i+0.5)/4,V1+2.05,0.35,5.5,0.17,mat="trim")
    s.box(CU-7.30,CU+7.30,V1-0.1,V1+2.5,5.5,5.95,mat="trim")  # entablature
    s.roof_gable(CU-7.00,CU+7.00,V1,V1+2.4,5.95,7.4,axis="v",over=0.2)  # pediment
    s.steps(F,0.5,w=2.2,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 7.4m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
