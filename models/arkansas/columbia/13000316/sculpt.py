#!/usr/bin/env python3
"""Rushton Clinic, The (13000316), 219 N. Washington St., Magnolia.
Evidence: 1938 one-story Art Moderne Rushton Clinic: buff brick, stone/cast-concrete coping, roughly U-shaped plan legs facing south, metal casement windows, glass block at corners and flanking recessed main entrance with porthole door, flat metal canopy, brick terrace, cursive metal sign (lettering not modelled), awnings in photos. Section 7 + embedded photos viewed; Photos PDF invalid placeholder.
MATCH: NRHP point is ~207m north at wrong block (candidates there rejected as wrong buildings); nomination coordinates 33.269105,-93.240580 fall in/4m from U-plan footprint 4bf1acf2, area 394.9m2, whose U notch matches Section 7 plan. Identity by nomination coordinates + U-plan convergence; identity_held for point error.
Frame: u at 0deg from east, W=32.1m D=14.9m from footprint bbox; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="13000316"; NAME="Rushton Clinic, The"; GERS="4bf1acf2-8339-49f0-a3ea-eed8312fe2eb"
ANG=0; EAVE=4.0; TOTAL=4.45; W=32.1; D=14.9
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.14, 0.34, 0.32, 1]; TEXTURE="brick"
ANCHOR=(-93.2405758,33.26905466)
FOOTPRINTS=[{'gersId': '4bf1acf2-8339-49f0-a3ea-eed8312fe2eb', 'version': 4, 'outline': [[-93.2404462, 33.2691359], [-93.2407746, 33.2691384], [-93.2407761, 33.2690046], [-93.2406703, 33.2690038], [-93.2406697, 33.2690554], [-93.2405556, 33.2690546], [-93.2405561, 33.2690089], [-93.2404315, 33.2690079], [-93.2404309, 33.2690685], [-93.240447, 33.2690686], [-93.2404462, 33.2691359]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000a35c7578634f57c0fb56900b73a24040472dded9684f57c0840c892073a2404024ca28e0684f57c09ebc23be6ea2404096e76624674f57c0f7bf6db76ea24040d7a8e221674f57c0f6e7476870a24040a8b75043654f57c04feb916170a240409d966945654f57c09eea35e26ea24040685bcd3a634f57c0cd6ed2d96ea24040aa1c4938634f57c020f12bd670a24040f75ad07b634f57c0b4b002d770a24040a35c7578634f57c0fb56900b73a24040",-93.2405758,33.26905466)
_T0,_th=uv_transform(ANG)
def T(u,v):
    return _T0(u+-2.58,v+1.82)
W2=W/2; D2=D/2
Nf=((-W2,D2),(W2,D2)); Sf=((W2,-D2),(-W2,-D2)); Ef=((W2,-D2),(W2,D2)); Wf=((-W2,D2),(-W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-1.0,D2,0,EAVE)
    s.walls(W2-11.4,W2,-D2,-1.0,0,EAVE)
    s.walls(-W2,-W2+9.8,-D2,-1.0,0,EAVE)
    s.box(-W2-0.25,W2+0.25,-1.25,D2+0.25,EAVE,TOTAL,mat='roof')
    s.box(W2-11.65,W2+0.25,-D2-0.25,-0.75,EAVE,TOTAL,mat='roof')
    s.box(-W2-0.25,-W2+10.05,-D2-0.25,-0.75,EAVE,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(Ef,0.16,2.4,1.15,3.1); s.win(Ef,0.42,2.0,1.15,3.1)
    s.win(Ef,0.66,1.25,0.2,2.85,'door'); s.win(Ef,0.9,2.2,1.15,3.1)
    for t in (0.14,0.3,0.7,0.86):
        s.win(Nf,t,2.1,1.2,3.05)
    s.win(Sf,0.16,2.2,1.2,3.05); s.win(Sf,0.84,2.2,1.2,3.05)
    s.win(Wf,0.3,1.15,0.25,2.6,'door'); s.win(Wf,0.72,1.9,1.25,3.0)
    # Stage 3: materials/refinement
    s.box(W2-0.05,W2+1.15,-0.6,4.6,3.25,3.42,mat='accent')
    s.box(W2-0.02,W2+0.14,-2.6,-0.9,0.7,3.2,mat='accent')
    s.box(W2-0.02,W2+0.14,2.1,3.7,0.7,3.2,mat='accent')
    s.box(W2-0.02,W2+0.12,5.2,7.0,2.55,2.95,mat='trim')
    for u in (-11,11):
        s.box(u-1.5,u+1.5,-D2-0.85,-D2-0.05,3.15,3.32,mat='accent')
    s.band(-W2,W2,-D2,D2,3.82,4.0,mat='trim',off=0.08)
    s.steps(Ef,0.66,w=2.2,top=0.4,n=3); s.steps(Wf,0.3,w=1.8,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 4.45m from nomination form, storey count and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Text PDF embedded photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
