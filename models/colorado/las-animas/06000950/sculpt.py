#!/usr/bin/env python3
"""Zion's German Lutheran Church (06000950), 510 Pine St., Trinidad, Colorado.
Evidence: Section 7 + Photo 1 viewed: 1890 Late Victorian brick church sandstone foundation wood shingle steep gable, front tower with spire/pinnacles half-timber gable rose window, arched side windows, faces north Pine St.
MATCH: score38 dist2m margin7 over 148m2; chosen 246m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 1.0deg, W=21.8m D=11.2m centred CU=-0.0 CV=-0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="06000950"; NAME="Zion's German Lutheran Church"; GERS="7c9915a7-b46d-4d0d-b37b-d47d2d2fff11"
ANG=1.0; EAVE=5.2; TOTAL=9.4; W=21.8; D=11.2; CU=-0.0; CV=-0.0
WALL=[0.58, 0.38, 0.32, 1]; ROOF=[0.4, 0.36, 0.34, 1]; ACCENT=[0.9, 0.86, 0.78, 1]; TEXTURE='brick'
ANCHOR=(-104.514145125,37.17341985)
FOOTPRINTS=[
 {'gersId': '7c9915a7-b46d-4d0d-b37b-d47d2d2fff11', 'version': 4, 'outline': [[-104.5140236, 37.1734725], [-104.514269, 37.1734689], [-104.5142666, 37.1733672], [-104.5140213, 37.1733708], [-104.5140236, 37.1734725]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000D2D73DC3E5205AC0B020CD58349642402F1686C8E9205AC0C22F9A3A34964240351B75BEE9205AC07C197BE530964240A23C98B9E5205AC06A0AAE0331964240D2D73DC3E5205AC0B020CD5834964240",-104.514145125,37.17341985)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=4
    for i,(h0,h1) in enumerate([(0.9, 4.65)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'gothic')
            s.win(Bk,t,1.05,h0,h1,'gothic')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'gothic')
            s.win(Rt,t,1.05,h0,h1,'gothic')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-1.7,CU+1.7,CV+D2-1.2,CV+D2+1.4,0,8.2,mat='wall')
    s.pyramid(CU,CV+D2+0.1,2.0,1.6,8.2,11.6)
    s.win(F,0.5,1.8,5.6,7.2,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 5.19m ~eave; spire above total.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
