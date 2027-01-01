#!/usr/bin/env python3
"""La Veta Pass Narrow Gauge Railroad Depot (80000902), Off U.S. 160, La Veta.
Evidence (text+photos): One-story L-shaped stone depot stuccoed/painted white, north facade 3 bays, east/west 2 bays, south none, gabled shingle roof, small chimney, openings boarded with wooden slats. Photo 1 viewed: white gabled depot, boarded windows.
MATCH: nearest 10m assumptive; 'Old Depot' 485m2 at44.8m rejected oversize; chosen GERS c69014e6-c0a8-4fb9-90de-d5599a31739c v1 score30.0 dist10.0m area62.8m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 9.8m at 157.4deg, v depth 8.1m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='80000902'; NAME='La Veta Pass Narrow Gauge Railroad Depot'; GERS='c69014e6-c0a8-4fb9-90de-d5599a31739c'
ANG=157.4; EAVE=3.6; TOTAL=5.4; W=9.8; D=8.1
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco/stone'
ANCHOR=(-105.2036966, 37.59315686666667)
FOOTPRINTS=[{"gersId":'c69014e6-c0a8-4fb9-90de-d5599a31739c',"version":1,"outline":[[-105.2036302, 37.5931748], [-105.2037321, 37.5932087], [-105.2037678, 37.5931413], [-105.2037091, 37.5931218], [-105.2036918, 37.5931545], [-105.2036486, 37.5931401], [-105.2036302, 37.5931748]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000975ef646084d5ac0da67df26edcb42404ea95cf2094d5ac0f1193f43eecb4240953e19880a4d5ac016b4da0deccb42407299e491094d5ac0b7c5466aebcb4240a8dd5449094d5ac0d47c957ceccb424013382394084d5ac01cb9c903eccb4240975ef646084d5ac0da67df26edcb4240',-105.2036966,37.59315686666667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,5.4,axis="u",over=0.4)
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,3.15,"rect")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.88,1.25,0.9,3.15,"rect")
    s.win(Bk,0.12,1.05,0.9,3.15,"rect")
    s.win(Bk,0.88,1.05,0.9,3.15,"rect")
    s.win(Lf,0.18,1.0,0.9,3.15,"rect"); s.win(Rt,0.18,1.0,0.9,3.15,"rect")
    s.win(Lf,0.5,1.0,0.9,3.15,"rect"); s.win(Rt,0.5,1.0,0.9,3.15,"rect")
    s.win(Lf,0.82,1.0,0.9,3.15,"rect"); s.win(Rt,0.82,1.0,0.9,3.15,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.chimney(3.5,0,3.2,6.0,0.8)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
