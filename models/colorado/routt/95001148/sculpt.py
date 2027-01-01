#!/usr/bin/env python3
"""Maxwell Building (95001148), 840 Lincoln Ave., Steamboat Springs, Colorado.
Evidence: Section 7 + Photo 1 viewed: 1908 two-story corner storefront, sandstone foundation running-bond brick, south facade 50ft recessed storefront door display windows, central half-light stair door, rock-faced sandstone string courses, five evenly spaced 1-over-1 second-story windows, parapet centered peak + end peaks stone coping, diamond brickwork, brick pilasters.
MATCH: score90 point-in-footprint margin53.9; footprint 257m2/33.2x7.7m long rectangle (depth along 9th St), adjacent 593/514m2 row footprints rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 51.1deg, W=33.2m D=7.7m centred CU=0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95001148"; NAME='Maxwell Building'; GERS="81fbcbc3-a7d6-4884-8da3-5145cf680c09"
ANG=51.1; EAVE=7.5; TOTAL=8.6; W=33.2; D=7.7; CU=0.0; CV=0.0
WALL=[0.6, 0.36, 0.29, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='brick'
ANCHOR=(-106.83486777499999,40.486609125)
FOOTPRINTS=[
 {'gersId': '81fbcbc3-a7d6-4884-8da3-5145cf680c09', 'version': 1, 'outline': [[-106.8347805, 40.4867476], [-106.8350264, 40.4865141], [-106.834955, 40.4864706], [-106.8347092, 40.4867042], [-106.8347805, 40.4867476]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000AAB5300B6DB55AC008B4CFBE4D3E4440FCD2911271B55AC07D451218463E44406DA818E76FB55AC095BB2AAB443E4440E7EA22E06BB55AC0B5E9BE524C3E4440AAB5300B6DB55AC008B4CFBE4D3E4440",-106.83486777499999,40.486609125)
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
    FB=5; SB=8
    for i,(h0,h1) in enumerate([(0.45, 3.1), (4.75, 6.95)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.2,h0,h1,'rect')
            s.win(Bk,t,1.2,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.2,h0,h1,'rect')
            s.win(Rt,t,1.2,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,3.65,3.95,mat='trim',off=0.12)
    s.box(CU-1.6,CU+1.6,CV+D2-0.3,CV+D2+0.05,EAVE,TOTAL+0.5,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'two-story + peaked parapet/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
