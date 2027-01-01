#!/usr/bin/env python3
"""Mizell, William, Sr., House (97001089), 101 Palm St., Folkston.
Evidence: NPS nomination Text Section 7 read; Photos PDF as noted. Two-story frame restrained Neoclassical house, one-story wrap-around porch on paired Doric columns with partially intact roof balustrade, porte cochere on east side, enclosed rear porch/kitchen conversion, large lot. Photos 1-2 viewed (front through trees; side with porte cochere).
MATCH: Nearest candidate 18.5m, score 21.5, area 392.0m2 complex 15-pt outline (house+wrap porch+porte cochere); 92.1m2 candidate at 21.0m rejected as outbuilding-scale, named Mizell's House of Flowers 168m rejected. Assumptive, identity_held.
Frame: u width 25.1m at 99.9deg, v depth 21.3m, front facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="97001089"; NAME="Mizell, William, Sr., House"; GERS="d40f0b57-687e-4b22-b9af-fdfee4368e4a"
ANG=99.9; EAVE=6.6; TOTAL=9.0; W=25.1; D=21.3
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.25, 0.28, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-82.00773475,30.83395715)
FOOTPRINTS=[{'gersId': 'd40f0b57-687e-4b22-b9af-fdfee4368e4a', 'version': 4, 'outline': [[-82.0077849, 30.8340282], [-82.0077905, 30.8340561], [-82.0078712, 30.8340441], [-82.0078383, 30.8338809], [-82.0078175, 30.833884], [-82.0078053, 30.8338236], [-82.0076439, 30.8338476], [-82.0076603, 30.8339292], [-82.0076227, 30.8339348], [-82.0076338, 30.8339896], [-82.0076844, 30.8339821], [-82.0076848, 30.8339843], [-82.0077187, 30.8339793], [-82.0077302, 30.8340363], [-82.0077849, 30.8340282]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000c5b93c8c7f8054c016f142df82d53e400caeb9a37f8054c0818758b384d53e4023a534f6808054c0f8eb04ea83d53e40008a366c808054c05142fa3779d53e4089b5f814808054c05da8fc6b79d53e40120fcde17f8054c00ba2a47675d53e40e420d73c7d8054c01cd94b0977d53e40907ea0817d8054c0f02d51627cd53e4043cdebe37c8054c00eff44c07cd53e4007567a127d8054c04134a95780d53e401facb5e67d8054c00cf3d4d97fd53e40492b63e87d8054c0a1e0bdfe7fd53e40540493767e8054c07d0adbaa7fd53e40420ccfa67e8054c0462d286783d53e40c5b93c8c7f8054c016f142df82d53e40",-82.00773475,30.83395715)
T,_th=uv_transform(ANG)
# main-block extents are explicit in build(); facade segments:
F=((-7.5,5.5),(7.5,5.5)); Bk=((7.5,-6),(-7.5,-6)); Lf=((-7.5,-6),(-7.5,5.5)); Rt=((7.5,5.5),(7.5,-6))
def build():
    # stage-5: shrink 18x15 block+hip, enlarge wrap porch/paired Doric/balustrade/porte cochere
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.5,7.5,-6,5.5,0,EAVE)
    s.roof_hip(-7.5,7.5,-6,5.5,EAVE,8.8,3.2,over=0.5)
    s.box(-8.6,8.6,5.5,8.8,0,0.55,mat='trim'); s.roof_shed_v(-8.6,8.6,5.5,9.0,4.0,3.5)
    s.box(-8.6,-7.5,-2,5.5,0,0.55,mat='trim'); s.box(7.5,8.6,-2,5.5,0,0.55,mat='trim')  # wrap sides
    s.roof_shed_u(-8.8,-7.3,-2,5.5,3.5,4.0); s.roof_shed_u(7.3,8.8,-2,5.5,4.0,3.5)
    s.box(-12.8,-8.6,1.5,7.5,0,0.5,mat='trim'); s.roof_shed_u(-13.0,-8.4,1.3,7.7,3.6,4.0)  # east porte cochere, enlarged
    for t in (0.12,0.31,0.69,0.88):
        s.win(F,t,1.1,1.1,3.3); s.win(F,t,1.1,4.3,6.3)
    s.win(F,0.5,1.6,0.55,3.3,'door'); s.win(F,0.5,1.15,4.3,6.3)
    for seg in (Lf,Rt):
        for t in (0.2,0.45,0.7,0.9):
            s.win(seg,t,1.0,1.1,3.3); s.win(seg,t,1.0,4.3,6.3)
    for t in (0.3,0.7): s.win(Bk,t,1.0,4.3,6.3)
    for u in (-8.2,-5.5,-2.8,2.8,5.5,8.2):
        s.column(u-0.26,8.45,0.55,3.5,0.17); s.column(u+0.26,8.45,0.55,3.5,0.17)
    for v in (-1.5,2.0,5.2):
        s.column(-8.35,v,0.55,3.5,0.15); s.column(8.35,v,0.55,3.5,0.15)
    s.rail(((-8.6,8.65),(8.6,8.65)),0.6,1.55,n=23)
    s.rail(((-8.6,8.85),(8.6,8.85)),4.05,4.9,n=23)  # porch-roof balustrade
    for v in (1.9,7.1): s.column(-12.5,v,0.5,3.65,0.18)
    s.band(-7.5,7.5,-6,5.5,6.3,6.65,mat='trim',off=0.1)
    s.chimney(-3.5,-1.5,7.6,9.0,0.7); s.chimney(4,-2,7.6,9.0,0.7)
    s.steps(((-8.6,8.8),(8.6,8.8)),0.5,w=3.0,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.0m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
