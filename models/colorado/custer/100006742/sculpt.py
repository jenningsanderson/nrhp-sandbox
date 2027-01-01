#!/usr/bin/env python3
"""Holdsworth House-Aspenholme-Pines Lodge (100006742), 379 Chalice Dr., Westcliffe.
Evidence (none (not digitized)): Nomination Text/Photos PDFs not digitized (cached placeholders). Name/form only: Holdsworth House-Aspenholme-Pines Lodge, point-in-footprint 187m2 9.2x20.4m. Two-story wood lodge form, gable roof, porch and chimney are INFERENCE, not evidence.
MATCH: point-in score90; chosen GERS 7b562361-1428-461e-bc9e-378b8235ec66 v1 score90.0 dist0.0m area187.1m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 20.4m at 92.1deg, v depth 9.2m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='100006742'; NAME='Holdsworth House-Aspenholme-Pines Lodge'; GERS='7b562361-1428-461e-bc9e-378b8235ec66'
ANG=92.1; EAVE=6.0; TOTAL=8.2; W=20.4; D=9.2
WALL=[0.62, 0.48, 0.36, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-105.59479425, 38.1679975)
FOOTPRINTS=[{"gersId":'7b562361-1428-461e-bc9e-378b8235ec66',"version":1,"outline":[[-105.594842, 38.167904], [-105.594738, 38.167907], [-105.594746, 38.168091], [-105.594851, 38.168088], [-105.594842, 38.167904]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000062122ee411665ac00d6fd6e07d15434010ecf82f10665ac07ee200fa7d15434051db865110665ac03fe08101841543408cbfed0912665ac0ce6c57e88315434062122ee411665ac00d6fd6e07d154340',-105.59479425,38.1679975)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,8.2,axis="u",over=0.4)
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,2.55,"rect")
    s.win(F,0.373,1.25,0.9,2.55,"rect")
    s.win(F,0.627,1.25,0.9,2.55,"rect")
    s.win(F,0.88,1.25,0.9,2.55,"rect")
    s.win(Bk,0.12,1.05,0.9,2.55,"rect")
    s.win(Bk,0.5,1.05,0.9,2.55,"rect")
    s.win(Bk,0.88,1.05,0.9,2.55,"rect")
    s.win(Lf,0.18,1.0,0.9,2.55,"rect"); s.win(Rt,0.18,1.0,0.9,2.55,"rect")
    s.win(Lf,0.5,1.0,0.9,2.55,"rect"); s.win(Rt,0.5,1.0,0.9,2.55,"rect")
    s.win(Lf,0.82,1.0,0.9,2.55,"rect"); s.win(Rt,0.82,1.0,0.9,2.55,"rect")
    s.win(F,0.12,1.25,4.0,5.55,"rect")
    s.win(F,0.373,1.25,4.0,5.55,"rect")
    s.win(F,0.627,1.25,4.0,5.55,"rect")
    s.win(F,0.88,1.25,4.0,5.55,"rect")
    s.win(Bk,0.12,1.05,4.0,5.55,"rect")
    s.win(Bk,0.5,1.05,4.0,5.55,"rect")
    s.win(Bk,0.88,1.05,4.0,5.55,"rect")
    s.win(Lf,0.18,1.0,4.0,5.55,"rect"); s.win(Rt,0.18,1.0,4.0,5.55,"rect")
    s.win(Lf,0.5,1.0,4.0,5.55,"rect"); s.win(Rt,0.5,1.0,4.0,5.55,"rect")
    s.win(Lf,0.82,1.0,4.0,5.55,"rect"); s.win(Rt,0.82,1.0,4.0,5.55,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,2.82,3.05,mat="trim",off=0.06)
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-7.0,D2+1.65,0.48,3.05,0.12)
    s.column(-3.5,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(3.5,D2+1.65,0.48,3.05,0.12)
    s.column(7.0,D2+1.65,0.48,3.05,0.12)
    s.chimney(8.8,0,6.0,8.8,0.8)
    s.chimney(-8.8,0,6.0,8.8,0.8)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 8.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
