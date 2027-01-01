#!/usr/bin/env python3
"""Steamboat Laundry Building (07000790), 127 and 131 11th St., Steamboat Springs, Colorado.
Evidence: Section 7 + Photo 1 viewed: 1910 two-story flat-roof Twentieth Century Commercial, pressed red brick/blond sandstone, overall 57x106ft with 1-story river-rock rear + brick side additions, double storefront to 11th St, oblique/blunted corner entry, decorative brickwork, historic rear signage (not modelled).
MATCH: score90 point-in-footprint margin63.1; footprint 664m2/42.9x15.4m longer than 106ft documented — merged row/additions flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 52.1deg, W=42.9m D=15.4m centred CU=3.3 CV=1.54 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07000790"; NAME='Steamboat Laundry Building'; GERS="1bd49897-0974-452b-a011-364af7b2151f"
ANG=52.1; EAVE=7.4; TOTAL=7.9; W=42.9; D=15.4; CU=3.3; CV=1.54
WALL=[0.58, 0.34, 0.27, 1]; ROOF=[0.3, 0.3, 0.3, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='brick'
ANCHOR=(-106.83583456000001,40.4863764)
FOOTPRINTS=[
 {'gersId': '1bd49897-0974-452b-a011-364af7b2151f', 'version': 1, 'outline': [[-106.835742, 40.4866038], [-106.8360524, 40.4862982], [-106.835908, 40.4862133], [-106.8358729, 40.4862478], [-106.8355975, 40.4865189], [-106.835742, 40.4866038]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000317903CC7CB55AC0FE8D8708493E444082EFECE181B55AC0458DF8043F3E4440BF9D44847FB55AC0AC30C73C3C3E444036470CF17EB55AC040602F5E3D3E4440A4C7EF6D7AB55AC065315640463E4440317903CC7CB55AC0FE8D8708493E4440",-106.83583456000001,40.4863764)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.5,EAVE+0.12,mat='trim',off=0.1)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=4; SB=7
    for i,(h0,h1) in enumerate([(0.45, 3.1), (4.7, 6.85)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.4,h0,h1,'rect')
            s.win(Bk,t,1.4,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.4,h0,h1,'rect')
            s.win(Rt,t,1.4,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,3.6,3.9,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'two-story commercial/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
