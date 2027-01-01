#!/usr/bin/env python3
"""Fairplay Hotel (07001395), 500 Main St., Fairplay, Colorado.
Evidence: Section 7 + Photo 1 viewed: 1922 two-story Rustic L hotel wood shingle walls board water table concrete/river-rock foundation piers porch chimneys, broad clipped gable asphalt false-thatch deep overhangs, stone entry porch.
MATCH: score36 dist4m margin16; 673m2 L footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -34.4deg, W=33.3m D=30.3m centred CU=0.9 CV=0.72 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07001395"; NAME='Fairplay Hotel'; GERS="367e3556-bbc4-447c-a0da-0c0b16400fde"
ANG=-34.4; EAVE=6.8; TOTAL=9.6; W=33.3; D=30.3; CU=0.9; CV=0.72
WALL=[0.5, 0.42, 0.34, 1]; ROOF=[0.44, 0.4, 0.36, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE='wood-shingle'
ANCHOR=(-106.00142199999999,39.22468275)
FOOTPRINTS=[
 {'gersId': '367e3556-bbc4-447c-a0da-0c0b16400fde', 'version': 2, 'outline': [[-106.0012634, 39.2245824], [-106.0014497, 39.2246818], [-106.0013353, 39.2248104], [-106.0014669, 39.2248807], [-106.0016673, 39.2246554], [-106.0013494, 39.2244858], [-106.0012634, 39.2245824]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000A26B15B314805AC0ECA0B71DBF9C4340B2857BC017805AC0D2808B5FC29C43402475A7E015805AC07DE65196C69C4340B2E19F0818805AC034000AE4C89C43403FBE29511B805AC056EF1582C19C4340A137CB1B16805AC04CB560F3BB9C4340A26B15B314805AC0ECA0B71DBF9C4340",-106.00142199999999,39.22468275)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=8; SB=4
    for i,(h0,h1) in enumerate([(0.9, 2.85), (4.4, 6.25)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-4,CU+4,CV+D2,CV+D2+2.6,3.2,3.5,mat='roof')
    for u in (CU-3.6,CU+3.6): s.column(u,CV+D2+2.3,0.6,3.2,0.3)
    s.chimney(CU-W2+3,CV,8.2,10.4,0.9); s.chimney(CU+W2-3,CV,8.2,10.4,0.9)
    s.steps(F,0.5,w=3.4,top=0.7,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 5.46m below eave; form-based.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
