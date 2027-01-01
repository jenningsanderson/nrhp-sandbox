#!/usr/bin/env python3
"""Howard County Courthouse, Elm St., Cresco (81000246). 1879-80 Italianate, red and
buff brick, two 1964 additions (nomination/inventory text via NPS search index;
NPS pdfhost returned 503 on 2026-12-31, paced fetch stopped). Photo viewed
(Wikimedia): 2-storey main block, central pedimented west pavilion, arched
windows with buff trim, white clock cupola, 1-storey additions flanking front.
REASSIGNED: index match 679d6736 (331 m2, 1.4 m from NRHP point) rejected as
wrong building; named Overture footprint ee3e1eb4 'Howard County Courthouse'
(571 m2, civic, h10.3) chosen despite ~160 m from the displaced NRHP point.
footprintProblem: none (outline = main block + additions). Held pending judge.
u east-ish, v north-ish (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'ee3e1eb4-ad62-4993-84f3-67119882fc81', 'version': 2, 'outline': [[-92.11558, 43.3733231], [-92.1155224, 43.3735432], [-92.1155583, 43.3735482], [-92.1155473, 43.3735902], [-92.1156313, 43.3736018], [-92.1156209, 43.3736416], [-92.115707, 43.3736536], [-92.1157293, 43.3735686], [-92.1157496, 43.3735714], [-92.1157584, 43.373538], [-92.1157772, 43.3735406], [-92.1158007, 43.3734509], [-92.1157799, 43.373448], [-92.1157878, 43.3734178], [-92.1157651, 43.3734147], [-92.1157861, 43.3733343], [-92.1157133, 43.3733242], [-92.1157089, 43.373341], [-92.11558, 43.3733231]]},
]
import math, sys
from pathlib import Path
REF="81000246"; NAME="Howard County Courthouse"; GERS="ee3e1eb4-ad62-4993-84f3-67119882fc81"
ANG=0; EAVE=9.5; TOTAL=16.5
WALL=[0.52, 0.28, 0.2, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.16, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-92.11569575, 43.37349173)
WKB="010300000001000000130000009604a8a9650757c0b1ab240dc9af4540267d10b8640757c054d27943d0af454002d2a34e650757c0663d6b6dd0af454008a98020650757c0958dbdcdd1af454037f9d280660757c0065d0c2fd2af4540fb0e3455660757c06a36ea7cd3af4540c53a55be670757c02e0494e1d3af454018acdd1b680757c000e88b18d1af45409ba10271680757c048dc0830d1af4540308feb95680757c019e8da17d0af4540d6e7c5e4680757c0365daa2dd0af4540a6d65647690757c0b514353dcdaf4540300219f0680757c0d960e124cdaf4540a7913b11690757c0445f8b27ccaf45402aa105b2680757c03e2c8a0dccaf454035351a0a690757c0cf7c186bc9af454095cdc1d8670757c016e75e16c9af4540cb564dc6670757c0c3a04ca3c9af45409604a8a9650757c0b1ab240dc9af4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-7,6,-9,9,0,9.5)                                  # 1880 main block
    s.roof_hip(-7,6,-9,9,9.5,12.0,4.0)
    s.walls(-8.2,-6.8,-3.5,3.5,0,10.2)                        # west pavilion
    s.roof_gable(-8.2,-6.8,-3.5,3.5,10.2,12.0,axis="u",over=0.25)
    for vc in (-6.6,6.6):                                     # gabled end pavilions (photo)
        s.walls(-7.9,-6.8,vc-2.2,vc+2.2,0,10.0)
        s.roof_gable(-7.9,-6.8,vc-2.2,vc+2.2,10.0,11.7,axis="u",over=0.25)
    s.walls(-3,11,9,17.6,0,3.7); s.box(-3.2,11.2,8.8,17.8,3.7,4.0,mat="roof")   # 1964 north addition
    s.walls(-7,8,-18.2,-9,0,3.7); s.box(-7.2,8.2,-18.4,-8.8,3.7,4.0,mat="roof") # 1964 south addition
    s.box(-3.1,0.1,-1.6,1.6,9.0,11.2,mat="trim")              # cupola clock tier
    s.box(-3.3,0.3,-1.8,1.8,11.2,11.55,mat="trim")            # cupola cornice
    s.box(-2.7,-0.3,-1.2,1.2,11.55,13.6,mat="trim")           # belfry tier
    s.box(-2.9,-0.1,-1.4,1.4,13.6,13.95,mat="trim")
    s.pyramid(-1.5,0,1.55,1.55,13.95,16.1,mat="roof")         # tiered cap
    s.cyl(-1.5,0,0.14,16.0,16.5,mat="trim",seg=8)
def openings(s):
    W=((-7,9),(-7,-9)); E=((6,-9),(6,9)); N=((-7,9),(6,9)); S=((6,-9),(-7,-9))
    for t in (0.14,0.27,0.73,0.86):
        s.win(W,t,1.15,5.6,8.4,kind="rect"); s.win(W,t,1.15,1.8,4.4,kind="rect")
    for seg in (E,N,S):
        for t in (0.2,0.4,0.6,0.8):
            s.win(seg,t,1.1,5.6,8.4,kind="rect"); s.win(seg,t,1.1,1.8,4.4,kind="rect")
    P=((-8.2,3.5),(-8.2,-3.5))
    s.win(P,0.5,1.7,0.4,3.6,kind="door")
    for t in (0.28,0.5,0.72): s.win(P,t,1.05,6.0,8.8,kind="rect")
    for seg in (((-3.1,1.6),(-3.1,-1.6)),((0.1,-1.6),(0.1,1.6)),((-3.1,1.6),(0.1,1.6)),((0.1,-1.6),(-3.1,-1.6))):
        s.win(seg,0.5,1.35,9.55,10.9,kind="disc")              # clock faces, 4 sides
    for seg in (((-2.7,1.2),(-2.7,-1.2)),((-0.3,-1.2),(-0.3,1.2)),((-2.7,1.2),(-0.3,1.2)),((-0.3,-1.2),(-2.7,-1.2))):
        s.win(seg,0.5,0.95,11.9,13.3)                          # belfry openings, regular
    for vc in (-6.6,0,6.6):                                    # pediment oculi (photo)
        s.win(((-8.2 if vc==0 else -7.9,vc+1.1),(-8.2 if vc==0 else -7.9,vc-1.1)),0.5,0.85,10.35,11.2,kind="disc")
    for seg in (((-3,17.6),(-3,9)),((-7,-9),(-7,-18.2))):     # addition panel windows
        for t in (0.2,0.4,0.6,0.8): s.win(seg,t,1.3,1.2,3.4)
def refine(s):
    s.band(-7,6,-9,9,0,1.1,mat="trim"); s.band(-7,6,-9,9,4.7,5.05,mat="trim")
    s.band(-7,6,-9,9,9.05,9.5,mat="trim"); s.band(-8.2,-6.8,-3.5,3.5,9.7,10.2,mat="trim")
    s.box(-8.45,-8.15,-2.6,2.6,4.55,5.15,mat="trim")          # sign band over entrance
    for u,v in ((-7,-9),(-7,9),(6,-9),(6,9)): s.box(u-0.35,u+0.35,v-0.35,v+0.35,0,9.5,mat="trim")
    s.steps(((-8.2,3.5),(-8.2,-3.5)),0.5,w=3.0,top=0.45,n=3)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(-0.5,0)
    massing(s); openings(s); refine(s)
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF / Wikimedia Commons")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
