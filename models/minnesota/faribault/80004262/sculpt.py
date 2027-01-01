#!/usr/bin/env python3
"""Walters Jail (80004262), 3rd and Main Sts., Walters.
Evidence: NPS nomination Section 7 + Photos PDF viewed. 1906 one-storey false-front brick jail, gable asphalt-shingle roof, segmentally arched openings, barred grills front+side windows, office front/detention rear. Photo SE perspective viewed: door right of centre, small barred window left, sign band on parapet.
MATCH: nearest 19.5m score20.5 area160m2 10.1x16.0, assumptive identity_held (larger than photo suggests, may include later park structure). GERS fd8be0bd-b51c-4ca8-be6b-591525563b38 score 20.5 dist 19.5m area 160m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=10.1m at 89deg, v=16.0m, front at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80004262"; NAME='Walters Jail'; GERS="fd8be0bd-b51c-4ca8-be6b-591525563b38"
ANG=89; EAVE=3.9; TOTAL=5.6; W=10.07; D=15.98
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.25, 0.23, 0.22, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-93.67278965,43.60526650)
FOOTPRINTS=[{'gersId': 'fd8be0bd-b51c-4ca8-be6b-591525563b38', 'version': 4, 'outline': [[-93.6728898, 43.6052231], [-93.6726925, 43.6052197], [-93.6726895, 43.6053099], [-93.6728868, 43.6053133], [-93.6728898, 43.6052231]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f73361a0106b57c052a456f377cd4540edf0d7640d6b57c08d32d1d677cd454035b742580d6b57c0f73878cb7acd45403ffacb93106b57c0bbaafde77acd4540f73361a0106b57c052a456f377cd4540",-93.67278965,43.60526650)
T,_th=uv_transform(ANG)
A=-5.04; B=5.04; C=-7.99; E=7.99; W2=W/2; D2=D/2
F=((A,E),(B,E)); Bk=((B,C),(A,C)); Lf=((A,C),(A,E)); Rt=((B,E),(B,C))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(A,B,C,E,0,EAVE); s.roof_gable(A,B,C,E,EAVE,TOTAL,axis='v',over=0.25); s.box(A-0.15,B+0.15,E-0.35,E+0.15,0,5.1,mat='wall')
    # Stage 2: openings/features
    s.win(F,0.30,0.85,1.5,2.9,'arch'); s.win(F,0.68,1.05,0.15,2.85,'door'); [s.win(Lf,t,0.8,1.5,2.9,'arch') for t in (0.3,0.6)]; [s.win(Rt,t,0.8,1.5,2.9,'arch') for t in (0.3,0.6)]; s.win(Bk,0.5,0.8,1.5,2.9,'arch')
    # Stage 3: materials/refinement
    s.box(A+1.8,B-1.8,E+0.16,E+0.24,4.35,4.85,mat='trim'); [s.column(A+W*t,E+0.28,1.5,2.9,0.025,mat='accent') for t in (0.26,0.30,0.34)]; s.band(A,B,C,E,3.65,3.9,mat='trim',off=0.06); s.steps(F,0.68,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 5.6m from nomination form + photo proportion; Overture height 4.623986721038818 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
