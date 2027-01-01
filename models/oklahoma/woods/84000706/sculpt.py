#!/usr/bin/env python3
"""I.O.O.F. Hall (84000706), 527 Barnes St., Alva.
Evidence: Section 7 read; Photos PDF viewed (from NE, Otasco). 1905 two-storey commercial I.O.O.F. Hall, red brick with upper storey painted white, flat roofline frieze like adjoining territorial buildings, six upper windows semi-elliptical arches flat contrasting sills framed in groups of three by pilaster strips, lower levels glass storefront with sign band (lettering not modelled).
MATCH: score 35.9 dist 4.1m area 2025m2 merged block; modelled as NW sub-block (20m Barnes front) at NRHP point west edge, merged mass excluded, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, u -29.0..-9.0m, v 8.0..26.0m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84000706"; NAME='I.O.O.F. Hall'; GERS="0bfdc1fa-a1c2-4457-a449-9240e0d025e5"
ANG=0; EAVE=7.8; TOTAL=8.6
U0=-29.0; U1=-9.0; V0=8.0; V1=26.0
WALL=[0.5, 0.26, 0.19, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-98.66637795,36.80334540)
FOOTPRINTS=[{'gersId': '0bfdc1fa-a1c2-4457-a449-9240e0d025e5', 'version': 4, 'outline': [[-98.6666099, 36.8033062], [-98.6666107, 36.8031872], [-98.6662796, 36.8031858], [-98.6662788, 36.8033005], [-98.6661888, 36.8033001], [-98.6661885, 36.8033495], [-98.6661027, 36.8033491], [-98.6661011, 36.8035832], [-98.6667088, 36.8035858], [-98.6667106, 36.8033066], [-98.6666099, 36.8033062]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000026ec91bca9aa58c047d6d0bcd26642407aeaecbfa9aa58c06d4892d6ce6642407cff3053a4aa58c049ced3cace6642402901d64fa4aa58c0232e008dd2664240893d59d6a2aa58c0d02fa589d26642402a1e17d5a2aa58c005e10a28d4664240bf11386da1aa58c0b1e2af24d466424019158266a1aa58c0b9ce75d0db66424025fd625babaa58c0d74345e6db66424061b9ef62abaa58c09ad42bc0d266424026ec91bca9aa58c047d6d0bcd2664240",-98.66637795,36.80334540)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.25,mat='roof')  # flat roof
    
    # Stage 2: openings/features
    # Stage 5 fix: six arched upper windows in groups of three, white-painted upper storey
    s.box(U0,U1,V1,V1+0.14,4.35,7.8,mat='trim')  # white upper storey, Barnes front
    s.box(U0-0.14,U0,V0,V1,4.35,7.8,mat='trim'); s.box(U1,U1+0.14,V0,V1,4.35,7.8,mat='trim')
    for c in (0.22,0.78):
        for d in (-0.11,0,0.11):
            s.win(F,c+d,0.95,4.85,7.3,'arch')
            s.win(F,c+d,1.25,4.62,4.83,mat='trim')  # flat contrasting sill
    for t in (0.055,0.385,0.615,0.945): s.box(U0+(U1-U0)*t-0.18,U0+(U1-U0)*t+0.18,V1,V1+0.3,4.35,7.8,mat='wall')
    s.win(F,0.5,1.5,0.1,3.55,'door')
    for seg in (Lf,Rt):
        for t in (0.25,0.55,0.85): s.win(seg,t,1.1,4.85,7.2,'arch')
    # Stage 3: materials/refinement
    for t in (0.14,0.32,0.68,0.86): s.win(F,t,2.6,0.4,3.5)  # glass lower
    s.box(U0,U1,V1,V1+0.25,3.6,4.3,mat='accent')  # sign band (no lettering)
    s.band(U0,U1,V0,V1,7.8,8.55,mat='wall',off=0.09)
    for i in range(6): s.win(Bk,(i+0.5)/6,1.1,4.85,7.2,'arch'); s.win(Bk,(i+0.5)/6,1.7,0.5,3.4)  # rear windows (stage5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 8.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
