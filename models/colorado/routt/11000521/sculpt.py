#!/usr/bin/env python3
"""Solandt Memorial Hospital (11000521), 150 W. Jackson St., Hayden, Colorado.
Evidence: Section 7 + Figures 3-4 in Text PDF viewed (Photos PDF placeholder/not digitized): 1923 two-story blond brick hospital 64x32ft flat roof raised basement, red brick trim/sills/belt courses/parapet designs, symmetrical seven-bay north facade central entry paired windows flanking, single outer, concrete stairs/porch, 1-over-1 wood windows.
MATCH: assumptive nearest: score16.8 dist23.2m (<=25m), 226m2/23.1x9.8m vs documented 190m2 19.5x9.8m — depth exact, length oversize; no other candidate within 250m. Flagged assumptive, road/address convergence from Jackson St siting.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 18.3deg, W=23.1m D=9.8m centred CU=-0.0 CV=-0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="11000521"; NAME='Solandt Memorial Hospital'; GERS="bc479906-017a-4f89-be42-cc933c49bdcb"
ANG=18.3; EAVE=8.6; TOTAL=9.3; W=23.1; D=9.8; CU=-0.0; CV=-0.0
WALL=[0.78, 0.66, 0.48, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.6, 0.32, 0.26, 1]; TEXTURE='brick'
ANCHOR=(-107.2569565,40.49343455)
FOOTPRINTS=[
 {'gersId': 'bc479906-017a-4f89-be42-cc933c49bdcb', 'version': 4, 'outline': [[-107.257104, 40.4934437], [-107.2570674, 40.49336], [-107.256809, 40.4934254], [-107.2568456, 40.4935091], [-107.257104, 40.4934437]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000EEEA556474D05AC068F5C429293F444089F7D2CA73D05AC0C993A46B263F44406214048F6FD05AC003024290283F4440C707872870D05AC0A263624E2B3F4440EEEA556474D05AC068F5C429293F4440",-107.2569565,40.49343455)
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
    FB=7; SB=3
    for i,(h0,h1) in enumerate([(0.9, 3.75), (5.3, 8.05)]):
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
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,1.15,1.45,mat='accent',off=0.1)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,7.9,8.2,mat='accent',off=0.1)
    s.box(CU-2.2,CU+2.2,CV+D2,CV+D2+1.8,3.0,3.25,mat='trim')
    s.steps(F,0.5,w=3.0,top=1.1,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'two stories + raised basement/photo; Overture 5.54m too low for form, not used.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
