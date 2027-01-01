#!/usr/bin/env python3
"""Clarks Grove Cooperative Creamery (86000480), Main St. E and Independence Ave., Clarks Grove.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-mn12).
1927 Clarks Grove Cooperative Creamery, two-story 62x62ft square masonry, yellow/brown+rust wire-faced brick, yellow sandstone trim, symmetrical 3 unequal front bays / 5 bays sides, concrete slab, soldier-course foundation, dentilled cornice, continuous 2nd-story sills, pier caps, entry surround with lamp standards + name/date blocks, 6/6 upper windows with transoms, 3-part lower windows, double doors+transom+sidelights between stone buttresses, rear porte-cochere (later enclosed) (photo confirms flat parapet roof, flagpole).
MATCH: GERS 9bcced57 score36.6 dist3.4m area414m2 bbox19.4x24.5 vs documented 18.9x18.9m plus rear porte-cochere/addition; margin 8.3 over 144m2 neighbour, size convergence decisive.
Chosen GERS 9bcced57-64da-4fbe-939d-8e922b8aa18a v4 score 36.6 dist 3.4m area 413.6m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 18.9m at 0deg, v depth 18.9m, front facade at +v, centre offset (0.46,2.2).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86000480"; NAME='Clarks Grove Cooperative Creamery'; GERS="9bcced57-64da-4fbe-939d-8e922b8aa18a"
ANG=0; EAVE=8.4; TOTAL=9.6; W=18.9; D=18.9; CU=0.46; CV=2.2
WALL=[0.62, 0.42, 0.3, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-93.32884817,43.76350333)
FOOTPRINTS=[
 {'gersId': '9bcced57-64da-4fbe-939d-8e922b8aa18a', 'version': 4, 'outline': [[-93.328723, 43.763462], [-93.328722, 43.763634], [-93.328961, 43.763635], [-93.328963, 43.763414], [-93.32886, 43.763413], [-93.32886, 43.763462], [-93.328723, 43.763462]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000005a9c31cc095557c08fde701fb9e1454072deffc7095557c08d0e48c2bee14540352a70b20d5557c05d8aabcabee1454005a6d3ba0d5557c07ea7c98cb7e145409b3dd00a0c5557c0ae2b6684b7e145409b3dd00a0c5557c08fde701fb9e145405a9c31cc095557c08fde701fb9e14540",-93.32884817,43.76350333)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing; Stage 2: openings/features; Stage 3: materials/refinement (folded, final only)

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.35,U1+0.35,V0-0.35,V1+0.35,EAVE,EAVE+0.5,mat='trim')
    s.box(U0+1.5,U1-1.5,V0+1.5,V1-1.5,EAVE+0.45,EAVE+0.85,mat='roof')
    s.column(0,2.0,EAVE+0.8,EAVE+4.2,0.05,mat='trim')
    for t in (0.16,0.5,0.84):
        s.win(F,t,2.5,1.1,3.7); s.win(F,t,2.2,5.0,7.8)
    s.win(F,0.5,1.9,0.15,3.5,'door')
    s.box(-2.6,2.6,V1,V1+0.25,3.9,4.75,mat='trim')  # name block
    for seg in (Lf,Rt):
        for t in (0.12,0.31,0.5,0.69,0.88):
            s.win(seg,t,1.35,1.1,3.7); s.win(seg,t,1.35,5.0,7.8)
    for t in (0.2,0.5,0.8):
        s.win(Bk,t,1.6,1.1,3.7); s.win(Bk,t,1.4,5.0,7.8)
    # rear porte-cochere, enclosed
    s.walls(U0+3,U1-3,V0-3.2,V0,0,3.6); s.box(U0+2.8,U1-2.8,V0-3.4,V0,3.6,3.9,mat='roof')
    s.win(Bk,0.5,3.2,0.1,3.1,'door')
    s.band(U0,U1,V0,V1,4.65,4.95,mat='trim',off=0.08)
    s.band(U0,U1,V0,V1,0,0.65,mat='trim',off=0.07)
    s.chimney(U0+2.5,V0+2.5,EAVE,EAVE+2.0,0.85)
    s.steps(F,0.5,w=3.0,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4m/total 9.6m from nomination storeys/form + photo proportion; Overture height 8.035505294799805 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
