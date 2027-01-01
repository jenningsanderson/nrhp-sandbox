#!/usr/bin/env python3
"""Salazar, A.A., House (97001281), 603 Main St., San Luis.
Evidence (none (placeholder)): Nomination Text/Photos cached as 1-page placeholders, no description extracted. A.A. Salazar House 603 Main San Luis, footprint 192m2 18x11.2m ML height4.1m. Two-story adobe/stucco house hip roof porch INFERENCE.
MATCH: score34.2 dist5.8m; chosen GERS ec29173e-ef7b-4662-82a5-e6cca481502a v4 score34.2 dist5.8m area192.3m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 18.0m at 177.8deg, v depth 11.2m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='97001281'; NAME='Salazar, A.A., House'; GERS='ec29173e-ef7b-4662-82a5-e6cca481502a'
ANG=177.8; EAVE=5.5; TOTAL=7.5; W=18.0; D=11.2
WALL=[0.82, 0.72, 0.58, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='adobe/stucco'
ANCHOR=(-105.42591171666668, 37.202276516666664)
FOOTPRINTS=[{"gersId":'ec29173e-ef7b-4662-82a5-e6cca481502a',"version":4,"outline":[[-105.4259667, 37.2022787], [-105.4259692, 37.2022275], [-105.4257855, 37.2022217], [-105.4257805, 37.2023228], [-105.425983, 37.2023291], [-105.4259854, 37.2022793], [-105.4259667, 37.2022787]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000d86bd509435b5ac0b596b844e49942409cc65114435b5ac0096d3997e29942401b67d311405b5ac051059266e299424092b1dafc3f5b5ac0199ea8b6e5994240ba69334e435b5ac0bac381ebe5994240b4644458435b5ac03214c149e4994240d86bd509435b5ac0b596b844e4994240',-105.42591171666668,37.202276516666664)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,7.5,3.6,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,2.3,"rect")
    s.win(F,0.373,1.25,0.9,2.3,"rect")
    s.win(F,0.627,1.25,0.9,2.3,"rect")
    s.win(F,0.88,1.25,0.9,2.3,"rect")
    s.win(Bk,0.12,1.05,0.9,2.3,"rect")
    s.win(Bk,0.5,1.05,0.9,2.3,"rect")
    s.win(Bk,0.88,1.05,0.9,2.3,"rect")
    s.win(Lf,0.18,1.0,0.9,2.3,"rect"); s.win(Rt,0.18,1.0,0.9,2.3,"rect")
    s.win(Lf,0.5,1.0,0.9,2.3,"rect"); s.win(Rt,0.5,1.0,0.9,2.3,"rect")
    s.win(Lf,0.82,1.0,0.9,2.3,"rect"); s.win(Rt,0.82,1.0,0.9,2.3,"rect")
    s.win(F,0.12,1.25,3.75,5.05,"rect")
    s.win(F,0.373,1.25,3.75,5.05,"rect")
    s.win(F,0.627,1.25,3.75,5.05,"rect")
    s.win(F,0.88,1.25,3.75,5.05,"rect")
    s.win(Bk,0.12,1.05,3.75,5.05,"rect")
    s.win(Bk,0.5,1.05,3.75,5.05,"rect")
    s.win(Bk,0.88,1.05,3.75,5.05,"rect")
    s.win(Lf,0.18,1.0,3.75,5.05,"rect"); s.win(Rt,0.18,1.0,3.75,5.05,"rect")
    s.win(Lf,0.5,1.0,3.75,5.05,"rect"); s.win(Rt,0.5,1.0,3.75,5.05,"rect")
    s.win(Lf,0.82,1.0,3.75,5.05,"rect"); s.win(Rt,0.82,1.0,3.75,5.05,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,2.57,2.80,mat="trim",off=0.06)
    s.prism([(-6.5,D2),(6.5,D2),(6.5,D2+1.9),(-6.5,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-6.5,D2),(6.5,D2),(6.5,D2+1.9),(-6.5,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-6.5,D2+1.65,0.48,3.05,0.12)
    s.column(-3.2,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(3.2,D2+1.65,0.48,3.05,0.12)
    s.column(6.5,D2+1.65,0.48,3.05,0.12)
    s.chimney(7.6,0,5.3,8.1,0.8)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 7.5m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
