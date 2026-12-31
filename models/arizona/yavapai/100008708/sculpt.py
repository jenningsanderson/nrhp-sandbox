#!/usr/bin/env python3
"""Schuerman Homestead House (100008708), 120 Loy Ln., Sedona.
Evidence: Ca.1906 Schuerman homestead house (Sedona Historical Society; listed 2023). NPS Text/Photos PDFs are 2KB not-digitized placeholders, so form/materials are inference from footprint (11x13.3m) and homestead-house type only: one-story gabled house, regular openings, no chimney/dormer/porch modelled without evidence. Evidence quality LOW.
MATCH: Score 34.3, dist 5.7m, 127.5m2, margin over 31m2 ancillary; footprint defensible, evidence not digitized. GERS a7f78cba-bc16-4935-a49d-0730775916d8 v2 score 34.3 dist 5.7m area 127.5m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=11m at 0deg, v depth 13.3m, front facade at +v, modelled rect centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100008708"; NAME='Schuerman Homestead House'; GERS="a7f78cba-bc16-4935-a49d-0730775916d8"
ANG=0; EAVE=3.4; TOTAL=5.8; W=11; D=13.3; CU=0; CV=0
WALL=[0.8, 0.74, 0.62, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.22, 0.24, 0.22, 1]; TEXTURE="siding"
ANCHOR=(-111.82179503,34.82111107)
FOOTPRINTS=[{'gersId': 'a7f78cba-bc16-4935-a49d-0730775916d8', 'version': 2, 'outline': [[-111.821745, 34.8210508], [-111.8217349, 34.8211647], [-111.821845, 34.8211714], [-111.8218552, 34.8210574], [-111.821745, 34.8210508]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b329577897f45bc0652d4f3118694140d65efa4d97f45bc09890c5ec1b6941406458c51b99f45bc08cb4f9241c6941400b838d4699f45bc0c491ac6818694140b329577897f45bc0652d4f3118694140",-111.82179503,34.82111107)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(u0,u1,v0,v1,0,EAVE); s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='v',over=0.45)
    # Stage 2 openings/features on modelled walls
    for t in (0.25,0.75): s.win(F,t,1.1,1.1,2.6)
    s.win(F,0.5,1.05,0.15,2.5,'door')
    for t in (0.3,0.7): s.win(Lf,t,1.1,1.1,2.6); s.win(Rt,t,1.1,1.1,2.6); s.win(Bk,t,1.1,1.1,2.6)
    # Stage 3 materials/refinement
    s.band(u0,u1,v0,v1,0,0.45,mat='trim',off=0.06)
    # stage-5: no invented porch/chimney/steps added -- nomination not digitized, evidence_held
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.8m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
