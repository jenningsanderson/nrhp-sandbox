#!/usr/bin/env python3
"""Rock Creek Stage Station (82004860), E of Toponas off CO 84, Toponas, Colorado.
Evidence: Nomination + Photo 1 viewed: 3-bay 2-story hand-hewn log stage station rectangular, V-notched corners, wide door openings each wall, long narrow upper windows, moderately pitched gable roof log-filled gable ends plank sheathing, animals ground/people loft, evidence of balcony/deck.
MATCH: only candidate: score7.2 dist32.8m, 105m2/12.7x8.2m fits unusually large log station in photo; no competing footprint. Assumptive/held identity — distance exceeds 25m rule, flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -9.4deg, W=12.7m D=8.2m centred CU=-0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82004860"; NAME='Rock Creek Stage Station'; GERS="a882d767-395b-401a-bf70-7221814c8aa8"
ANG=-9.4; EAVE=5.2; TOTAL=7.4; W=12.7; D=8.2; CU=-0.0; CV=0.0
WALL=[0.42, 0.31, 0.21, 1]; ROOF=[0.4, 0.36, 0.3, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='log'
ANCHOR=(-106.6456318,40.057159975)
FOOTPRINTS=[
 {'gersId': 'a882d767-395b-401a-bf70-7221814c8aa8', 'version': 1, 'outline': [[-106.6457131, 40.0571326], [-106.6455665, 40.0571139], [-106.6455505, 40.0571874], [-106.6456971, 40.057206], [-106.6457131, 40.0571326]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000052C6095D53A95AC08A44FC1E500744402A3927F650A95AC0D1521E824F074440A75A0BB350A95AC0235FAEEA51074440D0E7ED1953A95AC04791B5865207444052C6095D53A95AC08A44FC1E50074440",-106.6456318,40.057159975)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=2
    for i,(h0,h1) in enumerate([(0.9, 2.05), (3.6, 4.65)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,0.8,h0,h1,'rect')
            s.win(Bk,t,0.8,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,0.8,h0,h1,'rect')
            s.win(Rt,t,0.8,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    for t in (0.18,0.82): s.win(F,t,1.7,0.15,2.7,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'two-story log form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
