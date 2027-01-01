#!/usr/bin/env python3
"""Bell and Canant Mercantile--Crossan's M and A Market (12001081), 101 Main St., Yampa, Colorado.
Evidence: Section 7 read, Photos PDF placeholder/not digitized (text-only): 1903 two-story 60x31ft False Front Commercial, wood frame white horizontal lap siding, front-gable metal ProPanel roof behind pedimented gable parapet, recessed central double entry flared walls transom flanked by storefront windows, wooden beam/stone slab foundation.
MATCH: score90 point-in-footprint margin67.9; 270m2/27.3x9.9m vs documented 173m2 18.3x9.4m — length oversize/merged flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -1.0deg, W=27.3m D=9.9m centred CU=-0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="12001081"; NAME="Bell and Canant Mercantile--Crossan's M and A Market"; GERS="e0793729-6d67-4a8c-97b8-9512eeb23e46"
ANG=-1.0; EAVE=6.6; TOTAL=8.6; W=27.3; D=9.9; CU=-0.0; CV=0.0
WALL=[0.85, 0.82, 0.75, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood'
ANCHOR=(-106.90843939999999,40.15155325)
FOOTPRINTS=[
 {'gersId': 'e0793729-6d67-4a8c-97b8-9512eeb23e46', 'version': 2, 'outline': [[-106.9082782, 40.1515958], [-106.9085987, 40.1515999], [-106.9086006, 40.1515107], [-106.9082801, 40.1515066], [-106.9082782, 40.1515958]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000DD2AE33A21BA5AC0019BBD7D671344400A6C297B26BA5AC0D74922A0671344401088218326BA5AC03EBFDEB364134440E346DB4221BA5AC067107A9164134440DD2AE33A21BA5AC0019BBD7D67134440",-106.90843939999999,40.15155325)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='v',over=0.25)
    s.box(CU-W2,CU+W2,CV+D2-0.25,CV+D2+0.05,EAVE,TOTAL+0.5,mat='wall')
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=6
    for i,(h0,h1) in enumerate([(0.45, 3.1), (4.3, 6.05)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.6,h0,h1,'rect')
            s.win(Bk,t,1.6,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.6,h0,h1,'rect')
            s.win(Rt,t,1.6,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,3.35,3.6,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'two-story false-front/photo-less text proportion; Overture 3.54m is one-story, rejected.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
