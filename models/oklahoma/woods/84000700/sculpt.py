#!/usr/bin/env python3
"""Branson Building (84000700), 531 Barnes St., Alva.
Evidence: Section 7 read; Photos PDF viewed (from NW). 1905 two-storey business-block Branson Building, flat roofline bordered with brick frieze, twelve narrow rectangular upper windows each framed by pilaster strips, ten very large tall lower windows (15ft first-floor ceilings), corner entrance on the bias, handsome dark-red masonry, no other decoration.
MATCH: score 90 point-in 2283m2 merged block shared with Stine Building; modelled as NW sub-block at NRHP point, merged mass excluded, identity_held duplicate GERS. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, u -18.0..4.0m, v 7.0..27.0m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84000700"; NAME='Branson Building'; GERS="5ac2ae16-6e76-40e7-9973-3e97142979e6"
ANG=0; EAVE=8.2; TOTAL=9.0
U0=-18.0; U1=4.0; V0=7.0; V1=27.0
WALL=[0.4, 0.19, 0.15, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-98.66740788,36.80334520)
FOOTPRINTS=[{'gersId': '5ac2ae16-6e76-40e7-9973-3e97142979e6', 'version': 4, 'outline': [[-98.6674891, 36.8033969], [-98.6673267, 36.8033967], [-98.6673272, 36.8031747], [-98.6669758, 36.8031742], [-98.666975, 36.8035887], [-98.667667, 36.8035896], [-98.6676675, 36.8033134], [-98.6675805, 36.8033133], [-98.6675806, 36.8032523], [-98.6674894, 36.8032522], [-98.6674891, 36.8033969]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000efbb3324b8aa58c0999aa9b5d5664240d90f0c7bb5aa58c06f1bfcb3d5664240cdee247db5aa58c0c0bcb66dce6642404d0e44bbafaa58c0d8fe8469ce664240f90fe9b7afaa58c0b3f798fedb66424094675e0ebbaa58c0efb32506dc66424088467710bbaa58c023b836f9d2664240a1bc8fa3b9aa58c08ef85ff8d26642406b1cfba3b9aa58c0e877abf8d06642404edb7525b8aa58c054b8d4f7d0664240efbb3324b8aa58c0999aa9b5d5664240",-98.66740788,36.80334520)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.25,mat='roof')  # flat roof
    
    # Stage 2: openings/features
    # Stage 5 fix: twelve narrow upper windows + pilaster strips both fronts, bias corner door
    for i in range(6):
        s.win(F,(i+0.5)/6,0.95,5.35,7.75); s.win(Lf,(i+0.5)/6,0.95,5.35,7.75)
    for v in range(8,27,4): s.box(U0-0.16,U0,v-0.18,v+0.18,4.6,8.2,mat='wall')  # pilasters W
    s.win(((U0+2.6,V1),(U0,V1-2.6)),0.5,1.55,0.1,4.2,'door')  # corner entrance on the bias
    s.band(U0,U1,V0,V1,4.55,4.85,mat='trim',off=0.08)  # storey division
    for t in (0.2,0.5,0.8): s.win(Bk,t,1.2,5.35,7.75); s.win(Rt,t,1.2,5.35,7.75)
    # Stage 3: materials/refinement
    for t in (0.10,0.28,0.46,0.64,0.82): s.win(F,t,2.4,0.4,4.2); s.win(Lf,t,2.4,0.4,4.2)  # tall lower windows
    s.band(U0,U1,V0,V1,8.2,8.95,mat='wall',off=0.09)  # brick frieze parapet
    for u in range(-16,5,4): s.box(u-0.18,u+0.18,V1,V1+0.16,4.6,8.2,mat='wall')  # pilaster strips
    for t in (0.15,0.38,0.62,0.85): s.win(Rt,t,1.6,0.5,4.2); s.win(Bk,t,1.6,0.5,4.2)  # rear/side lower windows (stage5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 9.0m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
