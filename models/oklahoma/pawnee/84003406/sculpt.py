#!/usr/bin/env python3
"""Pawnee County Courthouse (84003406), Courthouse Sq., Pawnee.
Evidence read/viewed: 1932 Pawnee County Courthouse, three-story buff brick simple vertical lines, rectangular, concrete foundation flat roof, carved stone details, four bas-relief panels either side front entrance Indians/pioneers, four rear, doorways wide smooth stone posts/lintels, pedimental frontispiece cow skull/owl/eagle/open book, cornice inscribed PAWNEE COUNTY COURTHOUSE carved Indian heads feathered warbonnets, original wood doors paired 1/1 sash windows, grooved stone pilasters. Photo south front viewed: seven paired bays, centre door, parapet, rooftop penthouse.
MATCH: score 130.0 point-in-footprint + name-sim 1.00, area 707.4m2, 31.3x22.6m; identity certain. Sheriff footprint north rejected (separate building).
Frame: u at 1.07deg from east, u -15.67..15.67m, v -11.29..11.29m about footprint ring vertex-mean anchor; never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003406"; NAME="Pawnee County Courthouse"; GERS="aebcba46-f50c-4baf-a509-9d02a09e0a6a"
ANG=1.07; EAVE=10.85; TOTAL=11.65; U0=-15.67; U1=15.67; V0=-11.29; V1=11.29; W=U1-U0; D=V1-V0
WALL=[0.8, 0.7, 0.54, 1]; ROOF=[0.5, 0.46, 0.42, 1]; ACCENT=[0.9, 0.86, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-96.80284287,36.33852805)
FOOTPRINTS=[
 {'gersId': 'aebcba46-f50c-4baf-a509-9d02a09e0a6a', 'version': 2, 'outline': [[-96.8026706, 36.3386328], [-96.8030199, 36.3386275], [-96.8030152, 36.3384233], [-96.8026658, 36.3384286], [-96.8026706, 36.3386328]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007c1d82f45e3358c02cadd051582b4240612294ad643358c05c035b25582b4240388cdd99643358c02ada6674512b4240882760e05e3358c0fa83dca0512b42407c1d82f45e3358c02cadd051582b4240",-96.80284287,36.33852805)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE-0.2,EAVE,mat='roof')
    # Stage 2: openings/features
    for seg in (Bk,F):
        for t in (0.10,0.23,0.36,0.64,0.77,0.90):
            for h0 in (1.15,4.55,7.95): s.win(seg,t,1.85,h0,h0+2.15)
        s.win(seg,0.5,1.85,7.95,10.1); s.win(seg,0.5,1.85,4.55,6.7)
    s.win(Bk,0.5,1.85,0.15,3.15,'door'); s.win(F,0.5,1.85,0.15,3.15,'door')
    for seg in (Lf,Rt):
        for t in (0.22,0.5,0.78):
            for h0 in (1.15,4.55,7.95): s.win(seg,t,1.7,h0,h0+2.15)
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,10.15,10.85,mat='trim',off=0.13)
    for i in range(8):
        uu=U0+1.2+i*(U1-U0-2.4)/7
        s.box(uu-0.34,uu+0.34,V0-0.16,V0+0.05,0,10.15,mat='trim')
        s.box(uu-0.34,uu+0.34,V1-0.05,V1+0.16,0,10.15,mat='trim')
    s.box(-1.65,1.65,V0-0.42,V0+0.05,3.15,3.95,mat='trim')
    s.box(U1-7.5,U1-2.5,V1-6.5,V1-1.5,EAVE,11.65,mat='wall')
    s.steps(Bk,0.5,w=2.6,top=0.45,n=3)
# Stage 5 fix: flat roof/parapet/penthouse reads pitched slab; relief panels/frontispiece/inscribed cornice absent
    s.box(U0,U1,V0,V1,EAVE-0.05,EAVE+0.35,mat='wall')
    s.band(U0,U1,V0,V1,EAVE-0.55,EAVE+0.35,mat='trim',off=0.2)
    s.box(U1-8.2,U1-1.8,V1-7.2,V1-0.8,EAVE,11.65,mat='wall')
    for t in (0.25,0.5,0.75): s.win(((U1-8.2,V1-0.78),(U1-1.8,V1-0.78)),t,1.15,10.95,11.5)
    for seg in (Bk,F):
        for t in (0.165,0.295,0.5,0.705,0.835): s.win(seg,t,1.05,4.7,6.55,'disc')
    s.box(-2.3,2.3,V0-0.6,V0+0.05,3.15,4.25,mat='trim'); s.pyramid(0,V0-0.28,2.3,0.4,4.25,5.35,mat='trim')
    s.box(-2.3,2.3,V1-0.05,V1+0.6,3.15,4.25,mat='trim'); s.pyramid(0,V1+0.28,2.3,0.4,4.25,5.35,mat='trim')
    s.band(U0,U1,V0,V1,9.95,10.6,mat='accent',off=0.22)
    for i in range(13):
        uu=U0+2.0+i*(U1-U0-4.0)/12; s.box(uu-0.42,uu+0.42,V0-0.34,V0-0.2,10.08,10.48,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.85m/total 11.65m from nomination dimensions/storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-0)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
