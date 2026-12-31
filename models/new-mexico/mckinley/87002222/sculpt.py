#!/usr/bin/env python3
"""El Rancho Hotel (87002222), 100 E. Sixty-sixth Ave., Gallup.
Evidence: 1936 Rustic El Rancho, central three-story lobby block pitched shake roof brick/stone chimneys, large portico + second-floor balcony on six square posts, stone entry vestibule, wavy brick/stone/wood, east/west additions linear E-W, white/dark-brown paint, balconies. Photo viewed.
MATCH: reassigned: nearest 315m2 strip is only part; chosen 2014m2 U-shaped complex footprint 25.9m from point fits rambling linear hotel on ~1 acre; address in matches (100 E) vs nomination 1000 E 66th. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 26m at 0deg, v depth 18m, front facade at +v, centre offset (0,14).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87002222"; NAME='El Rancho Hotel'; GERS="f9c6c2bd-33e4-4bd6-b238-4277c1ed6325"
ANG=0; EAVE=11.0; TOTAL=14.6; W=26; D=18; CU=0; CV=14
WALL=[0.95, 0.92, 0.85, 1]; ROOF=[0.32, 0.24, 0.18, 1]; ACCENT=[0.2, 0.13, 0.09, 1]; TEXTURE='stucco'
ANCHOR=(-108.7222797,35.5295089)
FOOTPRINTS=[
 {'gersId': 'f9c6c2bd-33e4-4bd6-b238-4277c1ed6325', 'version': 2, 'outline': [[-108.72271, 35.529195], [-108.722758, 35.529698], [-108.722865, 35.529691], [-108.722809, 35.529105], [-108.721815, 35.529168], [-108.721874, 35.529793], [-108.722042, 35.529783], [-108.722035, 35.529703], [-108.721967, 35.529708], [-108.721922, 35.529245], [-108.72271, 35.529195]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b000000809f71e1402e5bc0761a69a9bcc34140083bc5aa412e5bc0d960e124cdc34140139b8f6b432e5bc026fe28eaccc341404910ae80422e5bc036936fb6b9c34140c9b08a37322e5bc07c0bebc6bbc341404b75012f332e5bc02a53cc41d0c34140a915a6ef352e5bc0077de9edcfc3414050e449d2352e5bc0eacbd24ecdc34140a47213b5342e5bc0fc36c478cdc34140d41055f8332e5bc02849d74cbec34140809f71e1402e5bc0761a69a9bcc34140',-108.7222797,35.5295089)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): U-shaped complex traced with returning wings, stone vestibule/first-floor band, portico/balcony with posts/deck/criss-cross rail, roof sign panel with letter bars, white/dark-brown palette
    s=UVSculptor(PTS,T,_th)
    # U-shaped complex traced: central 3-storey block, E/W wings returning south
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    s.walls(U0-25,U0,V0-3,V1-5,0,7.0); s.roof_gable(U0-25,U0,V0-3,V1-5,7.0,9.7,axis='u',over=0.4)
    s.walls(U1,U1+21,V0-3,V1-5,0,7.0); s.roof_gable(U1,U1+21,V0-3,V1-5,7.0,9.7,axis='u',over=0.4)
    s.walls(U0-25,U0-15,V0-33,V0-3,0,6.4); s.roof_gable(U0-25,U0-15,V0-33,V0-3,6.4,8.9,axis='v',over=0.4)  # west return
    s.walls(U1+11,U1+21,V0-33,V0-3,0,6.4); s.roof_gable(U1+11,U1+21,V0-33,V0-3,6.4,8.9,axis='v',over=0.4)  # east return
    # stone entry vestibule + first-floor stone band, white/dark-brown paint
    s.box(CU-5.5,CU+5.5,V1,V1+2.6,0,3.6,mat='trim')
    s.box(CU-5.8,CU+5.8,V1-0.1,V1+2.9,3.6,3.95,mat='accent')
    s.band(U0,U1,V0,V1,0,3.55,mat='trim',off=0.06)
    for t in (0.32,0.5,0.68): s.win(((CU-5.5,V1+2.6),(CU+5.5,V1+2.6)),t,1.6,0.12,3.1,'door')
    # portico + second-floor balcony: six square posts, deck, criss-cross rail
    s.box(CU-8.2,CU+8.2,V1,V1+3.6,7.7,8.05,mat='accent')
    s.box(CU-8.2,CU+8.2,V1,V1+3.6,4.15,4.42,mat='accent')
    for i in range(6): s.box(CU-7.5+i*3-0.24,CU-7.5+i*3+0.24,V1+3.0,V1+3.5,0,7.7,mat='accent')
    s.rail(((CU-8.0,V1+3.45),(CU+8.0,V1+3.45)),4.42,5.35,n=17)
    for i in range(8): s.box(CU-7.6+i*2.15-0.05,CU-7.6+i*2.15+0.05,V1+3.38,V1+3.5,4.5,5.28,mat='accent')
    # roof sign panel with letter bars on supports
    s.box(CU-6.4,CU+6.4,CV-0.16,CV+0.16,TOTAL+0.4,TOTAL+2.35,mat='trim')  # enlarged roof sign
    for i in range(8): s.box(CU-5.5+i*1.55-0.5,CU-5.5+i*1.55+0.5,CV+0.16,CV+0.26,TOTAL+0.85,TOTAL+1.9,mat='accent')
    for u in (CU-3.8,CU+3.8): s.box(u-0.09,u+0.09,CV-0.09,CV+0.09,TOTAL-0.6,TOTAL+0.55,mat='accent')
    # windows: central varied, wings regular 4/4; returns courtyard-facing only
    for h0,h1 in ((4.85,6.9),(8.4,10.45)):
        for t in (0.14,0.32,0.68,0.86): s.win(F,t,1.15,h0,h1,'rect')
    for seg in (((U0-25,V1-5),(U0,V1-5)),((U1,V1-5),(U1+21,V1-5))):
        for t in (0.14,0.36,0.58,0.82): s.win(seg,t,1.05,1.25,3.25,'rect'); s.win(seg,t,1.05,4.5,6.4,'rect')
    for seg in (((U0-15,V0-33),(U0-15,V0-3)),((U1+11,V0-3),(U1+11,V0-33))):
        for t in (0.2,0.45,0.7): s.win(seg,t,1.0,1.25,3.15,'rect')
    for seg in (((U0-25,V0-33),(U0-25,V0-3)),((U1+21,V0-3),(U1+21,V0-33))):  # outer return faces, sparse
        for t in (0.3,0.62): s.win(seg,t,1.0,1.25,3.15,'rect')
    s.chimney(CU-7,CV,12.7,15.5,1.05,mat='trim'); s.chimney(CU+7,CV,12.7,15.5,1.05,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 14.6m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
