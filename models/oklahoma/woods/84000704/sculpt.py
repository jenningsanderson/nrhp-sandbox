#!/usr/bin/env python3
"""Building at 500 Flynn Street (84000704), 500 Flynn St., Alva.
Evidence: Section 7 read; Photos PDF viewed (from SE, Korner Cigar/Daisey Village). 1905 two-storey commercial building 500 Flynn, crenellated roofline, sixteen upper windows (three front, thirteen side) narrow rectangular framed by pilaster strips in groups of 1-3, cantilevered awning between storeys, glass entrance and small square windows front, eight very small high windows on side lower level. Modelled front at south end, long side east (side labelled north in nomination; footprint long axis N-S).
MATCH: score 31.4 dist 8.6m area 353m2 nearest, 8.5x41.7m long narrow store footprint fits 3-bay front + long side; nearest <=25m assumptive, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, u -4.3..4.3m, v -20.9..20.9m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84000704"; NAME='Building at 500 Flynn Street'; GERS="e5e95bde-b47a-47f7-b59f-240a11fcd885"
ANG=0; EAVE=7.8; TOTAL=8.7
U0=-4.3; U1=4.3; V0=-20.9; V1=20.9
WALL=[0.46, 0.24, 0.17, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-98.66578508,36.80520490)
FOOTPRINTS=[{'gersId': 'e5e95bde-b47a-47f7-b59f-240a11fcd885', 'version': 1, 'outline': [[-98.6657363, 36.8053935], [-98.6658312, 36.8053939], [-98.6658339, 36.8050163], [-98.6657389, 36.8050159], [-98.6657363, 36.8053935]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a5106d6c9baa58c09b745b2217674240032a77fa9caa58c0ee72b625176742405c44ca059daa58c09b9f2cc60a67424033cb54779baa58c048a1d1c20a674240a5106d6c9baa58c09b745b2217674240",-98.66578508,36.80520490)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.25,mat='roof')  # flat roof
    
    # Stage 2: openings/features
    # Stage 5 fix: sixteen upper windows (3 front + 13 side) in pilaster groups, glass entry
    for t in (0.2,0.5,0.8): s.win(Bk,t,0.95,4.9,7.3)
    for i in range(13): s.win(Rt,(i+0.5)/13,0.9,4.9,7.3)
    for i in range(14):
        v=V0+i*(V1-V0)/13; s.box(U1,U1+0.18,v-0.16,v+0.16,4.5,7.8,mat='wall')
    s.win(Bk,0.5,1.5,0.1,3.7,'door')  # glass entrance front
    for i in range(8): s.win(Lf,(i+0.5)/8,0.8,2.6,3.4)  # small high side windows W
    for i in range(7): s.win(Lf,(i+0.5)/7,0.9,4.9,7.3)
    # Stage 3: materials/refinement
    for t in (0.2,0.8): s.win(Bk,t,1.6,0.6,3.2)
    for t in (0.12,0.28,0.44,0.60,0.76,0.90): s.win(Rt,t,0.8,2.6,3.4)  # small high side windows
    s.box(U0,U1,V0-1.5,V0,3.8,4.05,mat='trim')  # awning front
    for u in range(-4,5,2): s.box(u-0.5,u+0.5,V0-0.2,V0,8.6,9.3,mat='wall')  # crenellation front
    for v in range(-20,21,4): s.box(U1,U1+0.2,v-0.5,v+0.5,8.6,9.3,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 8.7m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
