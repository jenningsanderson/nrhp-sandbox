#!/usr/bin/env python3
"""Christian Science Society Building (07000839), 641 Oak St., Steamboat Springs, Colorado.
Evidence: Section 7 + Photo 1 viewed: 1934 one-story 24x35.5ft front-gable log church, rubble/river-rock foundation ~2.5-3ft, entry vestibule with arched battened door, diagonal logs in gables, saw-toothed log bargeboard, metal panel roof, triple multi-light windows each side + smaller front window.
MATCH: score35.8 dist4.2m margin31.4; 104m2/13.4x8.2m vs documented 79m2 incl vestibule — plausible, slight oversize.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 54.9deg, W=13.4m D=8.2m centred CU=-2.67 CV=0.01 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07000839"; NAME='Christian Science Society Building'; GERS="b93eaa92-4f59-4b1c-88d7-bfa58ec42ce1"
ANG=54.9; EAVE=3.4; TOTAL=6.2; W=13.4; D=8.2; CU=-2.67; CV=0.01
WALL=[0.4, 0.29, 0.19, 1]; ROOF=[0.38, 0.38, 0.4, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='log'
ANCHOR=(-106.832657775,40.486109925)
FOOTPRINTS=[
 {'gersId': 'b93eaa92-4f59-4b1c-88d7-bfa58ec42ce1', 'version': 2, 'outline': [[-106.8326571, 40.4861388], [-106.8326796, 40.4861508], [-106.8327612, 40.4860618], [-106.8326816, 40.4860196], [-106.8326001, 40.4861086], [-106.8326221, 40.4861203], [-106.8326128, 40.4861305], [-106.8326477, 40.486149], [-106.8326571, 40.4861388]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000105201414AB55AC089A8D3CB393E4440F882609F4AB55AC04D767D303A3E44402CD8A1F54BB55AC0DE6AE745373E4440C8FEC3A74AB55AC0859BE7E3353E44405D09EE5149B55AC0F5A67DCE383E4440515B34AE49B55AC0FB35A330393E4440C98E328749B55AC0488B3386393E4440BC2594194AB55AC0D6FD63213A3E4440105201414AB55AC089A8D3CB393E4440",-106.832657775,40.486109925)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=1; SB=3
    for i,(h0,h1) in enumerate([(0.9, 2.85)]):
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
    s.box(CU-1.3,CU+1.3,CV+D2,CV+D2+1.8,0,2.9,mat='wall')
    s.roof_gable(CU-1.3,CU+1.3,CV+D2,CV+D2+1.8,2.9,4.2,axis='v',over=0.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture height 4.79m is below gable peak in photo; eave 3.4 total 6.2 from form.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
