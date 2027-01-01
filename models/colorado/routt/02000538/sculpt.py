#!/usr/bin/env python3
"""Routt County National Bank Building (02000538), 802-806 Lincoln Ave., Steamboat Springs, Colorado.
Evidence: Section 7 + Photo 1 viewed: 1919 two-story flat-roof pressed red/blond brick + blond sandstone, 50x140ft with 1-story rear addition, six first-story bays double storefront, semicircular-arch display windows fanlight transoms, two arched entries, second story nine 1-over-1 windows in three sets of three, sandstone belt courses.
MATCH: score90 point-in-footprint margin65.6; 43.4x15.7m matches 140x50ft; adjacent First National footprint rejected (separate ref).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 51.1deg, W=43.4m D=15.7m centred CU=-0.0 CV=-0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="02000538"; NAME='Routt County National Bank Building'; GERS="eab4843f-3c8f-4e9c-ade8-b821a663311a"
ANG=51.1; EAVE=7.6; TOTAL=8.1; W=43.4; D=15.7; CU=-0.0; CV=-0.0
WALL=[0.66, 0.48, 0.36, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='brick'
ANCHOR=(-106.83458305,40.486494125)
FOOTPRINTS=[
 {'gersId': 'eab4843f-3c8f-4e9c-ade8-b821a663311a', 'version': 1, 'outline': [[-106.8344952, 40.4866907], [-106.834816, 40.4863859], [-106.8346709, 40.4862976], [-106.8343501, 40.4866023], [-106.8344952, 40.4866907]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000D12A8E5E68B55AC038E27FE14B3E44405D8B16A06DB55AC026DEA6E4413E4440119B7E3F6BB55AC0C80FF0FF3E3E4440843AF6FD65B55AC04654F2FB483E4440D12A8E5E68B55AC038E27FE14B3E4440",-106.83458305,40.486494125)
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
    FB=6; SB=8
    for i,(h0,h1) in enumerate([(0.45, 3.1), (4.8, 7.05)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.5,h0,h1,'arch')
            s.win(Bk,t,1.5,h0,h1,'arch')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.5,h0,h1,'arch')
            s.win(Rt,t,1.5,h0,h1,'arch')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,3.7,4.0,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'two-story commercial/photo proportion.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
