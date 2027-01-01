#!/usr/bin/env python3
"""First National Bank Building (00001624), 803-807 Lincoln Ave., and 57 1/2 8th St., Steamboat Springs, Colorado.
Evidence: Section 7 + Photo 1 viewed: 1905 nearly square two-story Romanesque Revival, overall with 1-story rear addition 50x140ft; first story rock-faced beige sandstone, second red brick with sandstone quoins, flat asphalt roof brick parapet corbelled entablature, central recessed semicircular-arch north entry with carved sign block, tall windows.
MATCH: score90 point-in-footprint margin56.4; 43.2x14.6m footprint matches 140x50ft overall incl rear addition; next candidate adjacent row rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 52.1deg, W=43.2m D=14.6m centred CU=0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00001624"; NAME='First National Bank Building'; GERS="0d762742-03d9-42d7-8ad7-5feaeaf9ed59"
ANG=52.1; EAVE=7.6; TOTAL=8.1; W=43.2; D=14.6; CU=0.0; CV=0.0
WALL=[0.62, 0.42, 0.32, 1]; ROOF=[0.3, 0.3, 0.3, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='brick'
ANCHOR=(-106.8351062,40.4859838)
FOOTPRINTS=[
 {'gersId': '0d762742-03d9-42d7-8ad7-5feaeaf9ed59', 'version': 1, 'outline': [[-106.835018, 40.4861779], [-106.835331, 40.48587], [-106.8351944, 40.4857897], [-106.8348814, 40.4860976], [-106.835018, 40.4861779]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000916456EF70B55AC0DC44D2133B3E44407095271076B55AC0C30DF8FC303E44405A7336D373B55AC0E81D5D5B2E3E44407A4265B26EB55AC001553772383E4440916456EF70B55AC0DC44D2133B3E4440",-106.8351062,40.4859838)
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
    for i,(h0,h1) in enumerate([(0.45, 3.1), (4.8, 7.05)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.3,h0,h1,'arch')
            s.win(Bk,t,1.3,h0,h1,'arch')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.3,h0,h1,'arch')
            s.win(Rt,t,1.3,h0,h1,'arch')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,3.55,3.85,mat='trim',off=0.12)
    s.steps(F,0.5,w=2.4,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'two-story commercial form/photo proportion; parapet above eave.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
