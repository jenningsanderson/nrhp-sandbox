#!/usr/bin/env python3
"""Stine Building (82003717), 601 Barnes St., Alva.
Evidence: Section 7 read; Photos PDF viewed (NE and SE views 1981). 1906 two-storey solid-brick Stine Building 50x140ft corner site, ground-floor commercial fronts divided by pilasters, centre Barnes St stair to second floor (Elks Lodge), low balustrade-like bracketed brick parapet, projecting brick courses between floors, paired second-floor windows (tripled facing Barnes) with sunken horizontal panels above and white stone lintels, single Doric column at angled corner entrance.
MATCH: score 90 point-in 2283m2 merged block shared with Branson Building; documented 15.2x42.7m modelled as east sub-block at NRHP point, merged mass excluded, identity_held duplicate GERS. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, u 23.0..38.5m, v -16.0..27.0m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003717"; NAME='Stine Building'; GERS="5ac2ae16-6e76-40e7-9973-3e97142979e6"
ANG=0; EAVE=7.6; TOTAL=8.4
U0=23.0; U1=38.5; V0=-16.0; V1=27.0
WALL=[0.46, 0.24, 0.17, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="brick"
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
    # Stage 5 fix: paired/tripled upper windows, pilasters, panels, angled corner door
    for c in (0.14,0.34,0.54,0.74,0.92):
        s.win(Rt,c-0.022,0.95,4.65,7.05); s.win(Rt,c+0.022,0.95,4.65,7.05)
        s.win(Rt,c,2.5,7.12,7.5,mat='trim')  # sunken panel + stone lintel read
    for c in (0.3,0.5,0.7):
        for d in (-0.055,0,0.055): s.win(F,c+d,0.95,4.65,7.05)  # tripled facing Barnes
    for c in (0.3,0.62):
        s.win(Lf,c-0.03,0.95,4.65,7.05); s.win(Lf,c+0.03,0.95,4.65,7.05)
        s.win(Bk,c,1.2,4.65,7.05); s.win(Bk,c,2.4,0.4,3.5)
    for v in range(-14,27,6): s.box(U1,U1+0.22,v-0.3,v+0.3,0,7.6,mat='wall')  # pilasters E
    for u in range(24,38,4): s.box(u-0.3,u+0.3,V1,V1+0.22,0,7.6,mat='wall')
    s.win(((U1-2.4,V1),(U1,V1-2.4)),0.5,1.5,0.1,3.6,'door')  # angled corner entrance
    s.win(F,0.5,1.5,0.1,3.6,'door')  # centre Barnes stair entry
    # Stage 3: materials/refinement
    for t in (0.12,0.30,0.48,0.66,0.84): s.win(Rt,t,2.6,0.4,3.5)  # storefronts E
    for t in (0.2,0.5,0.8): s.win(F,t,2.6,0.4,3.5)
    s.band(U0,U1,V0,V1,3.85,4.2,mat='trim',off=0.10); s.band(U0,U1,V0,V1,7.6,8.35,mat='wall',off=0.10)  # parapet balustrade
    s.column(U1-0.3,V1-0.3,0,3.8,0.28)  # Doric corner column NE
    s.brackets(F,7.55,n=7); s.brackets(Rt,7.55,n=14)
    for i in range(7): s.win(Lf,(i+0.5)/7,1.15,4.65,7.05)  # west upper row (stage5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
