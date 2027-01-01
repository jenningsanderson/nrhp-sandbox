#!/usr/bin/env python3
"""Deen, C. W., House (82002381), 413 N. Main St., Baxley.
Evidence: 1894-97 two-and-half-story Queen Anne frame house, weatherboard first floor, decorative staggered/imbricated/fishscale shingles above and in gables, hip roof with five projecting gables (two front, one each other side), four corbeled brick chimneys, one-story porches wrap front/south/rear with paired bracketed columns and turned railing, second-story front balcony with French door over central entrance, bay windows flanking entrance, porch-roof pediment, rear kitchen ell. Photo 1 front/south viewed.
MATCH: Chosen score 46.5, dist 11.4m, area 376.0m2, name-sim 0.71 'C. W. Deen House', margin 25.7. Outline includes wrap porch and rear ell projection; main block inset from porch footprint. Anchor = footprint ring vertex-mean, never NRHP point [-82.34820762299995, 31.780690035000077].
Frame: u at 76.1deg (front-facade direction), v depth; main rect u -9.2..7.2, v -11.2..2.2 m from outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82002381"; NAME='Deen, C. W., House'; GERS="861ade2e-8a47-4b41-a4c8-3ba889a1b3f2"
ANG=76.1; EAVE=7.4; TOTAL=11.0
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.25, 0.28, 0.3, 1]; TEXTURE="wood"
ANCHOR=(-82.34846355,31.78075236)
FOOTPRINTS=[{'gersId': '861ade2e-8a47-4b41-a4c8-3ba889a1b3f2', 'version': 2, 'outline': [[-82.3484945, 31.7807289], [-82.348514, 31.7806611], [-82.3483499, 31.7806269], [-82.3483, 31.7807999], [-82.3484641, 31.7808341], [-82.3484727, 31.7808043], [-82.3485457, 31.7808196], [-82.3485675, 31.7807441], [-82.3484945, 31.7807289]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000007f15e0bb4d9654c0c48a64d9ddc73f40ae0caa0d4e9654c067c2e567d9c73f402704615d4b9654c0bce01d2ad7c73f40984c158c4a9654c057389380e2c73f4020555e3c4d9654c0021a5bbee4c73f40208370604d9654c0801365cae2c73f4055aa9f924e9654c0681316cbe3c73f40b43c0fee4e9654c0820b68d8dec73f407f15e0bb4d9654c0c48a64d9ddc73f40",-82.34846355,31.78075236)
T,_th=uv_transform(ANG)
F=((-9.2, -11.2), (7.2, -11.2)); Bk=((7.2, 2.2), (-9.2, 2.2)); Lf=((-9.2, -11.2), (-9.2, 2.2)); Rt=((7.2, 2.2), (7.2, -11.2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-9.2,7.2,-11.2,2.2,0,EAVE); s.roof_hip(-9.2,7.2,-11.2,2.2,EAVE,TOTAL,5.2,over=0.45)
    s.walls(-3.2,5.3,2.2,9.3,0,3.8); s.roof_gable(-3.2,5.3,2.2,9.3,3.8,6.2,axis='v',over=0.35)
    # Stage 2: openings/features
    s.win(F,0.5,1.5,0.5,3.2,'door'); s.win(F,0.5,1.4,4.1,6.7,'door')
    for t in (0.14,0.30,0.70,0.86): s.win(F,t,1.15,1.1,3.3); s.win(F,t,1.05,4.4,6.8)
    for t in (0.2,0.45,0.7,0.9): s.win(Lf,t,1.05,1.1,3.3); s.win(Lf,t,1.05,4.4,6.8); s.win(Rt,t,1.05,1.1,3.3); s.win(Rt,t,1.05,4.4,6.8)
    s.win(Bk,0.35,1.0,4.4,6.8); s.win(Bk,0.65,1.0,4.4,6.8)
    # Stage 3: materials/refinement
    s.box(-10.9,8.8,-13.8,-11.0,3.35,3.62,mat='roof'); s.box(7.2,8.8,-13.8,2.2,3.35,3.62,mat='roof')
    for u in (-10.2,-6.5,-2.8,0.9,4.6,8.1): s.column(u,-13.45,0.45,3.35,0.13)
    for v in (-10,-6,-2,1.5): s.column(8.45,v,0.45,3.35,0.13)
    s.rail(((-10.6,-13.55),(8.5,-13.55)),0.55,1.35,n=20); s.rail(((8.6,-13.5),(8.6,1.8)),0.55,1.35,n=14)
    s.box(-3.4,1.4,-13.9,-11.0,3.62,3.85,mat='trim'); s.roof_gable(-3.4,1.4,-14.1,-10.9,3.85,5.0,axis='v',over=0.15)
    s.box(-2.9,0.9,-12.9,-11.0,3.85,4.08,mat='trim'); s.rail(((-2.8,-12.8),(0.8,-12.8)),4.08,5.05,n=9)  # second-story balcony
    s.rail(((-2.9,-12.8),(-2.9,-11.1)),4.08,5.05,n=4); s.rail(((0.9,-12.8),(0.9,-11.1)),4.08,5.05,n=4)
    # Stage-5: five projecting gables (2 front, 1 each other side) replacing token dormers
    for u in (-6.2,4.2):
        s.walls(u-1.7,u+1.7,-12.35,-10.7,3.8,7.45); s.roof_gable(u-1.7,u+1.7,-12.35,-10.7,7.45,9.75,axis='v',over=0.18)
        s.win(((u-1.7,-12.35),(u+1.7,-12.35)),0.5,1.05,4.5,6.9); s.win(((u-1.7,-12.35),(u+1.7,-12.35)),0.5,0.75,7.7,8.9,'arch')
    for sx,xx in ((-1,-9.2),(1,7.2)):
        s.walls(min(xx,xx+sx*1.25),max(xx,xx+sx*1.25),-6.2,-2.8,3.8,7.45); s.roof_gable(min(xx,xx+sx*1.25),max(xx,xx+sx*1.25),-6.2,-2.8,7.45,9.75,axis='u',over=0.18)
        s.win(((xx+sx*1.25,-6.2),(xx+sx*1.25,-2.8)),0.5,1.05,4.5,6.9)
    s.walls(-2.7,0.7,1.7,3.35,3.8,7.45); s.roof_gable(-2.7,0.7,1.7,3.35,7.45,9.75,axis='v',over=0.18)
    s.win(((0.7,3.35),(-2.7,3.35)),0.5,1.05,4.5,6.9)
    for u in (-4.6,2.6):  # bay windows flanking entrance
        s.cyl(u,-11.55,1.25,0.45,3.35,mat='wall',seg=10); s.cone(u,-11.55,1.45,3.35,3.85,mat='roof',seg=10)
        s.win(((u-1.1,-12.55),(u+1.1,-12.55)),0.5,1.25,1.05,3.05)
    for u,v in ((-7.5,-8),(-7.5,0),(5.5,-8),(5.5,0)): s.chimney(u,v,8.2,10.8,0.75)
    s.band(-9.2,7.2,-11.2,2.2,7.05,7.4,mat='trim',off=0.09); s.steps(F,0.5,w=2.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 11.0m from nomination form, photo proportion and footprint height 4.115627288818359; see README.",photo_credit="NRHP nomination Photos PDF" if "82002381" not in ("80000965","80000984") else "NRHP nomination Text PDF (photos not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
