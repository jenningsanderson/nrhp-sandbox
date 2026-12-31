#!/usr/bin/env python3
"""House at 334--338 Walnut Street (85001857), 334--338 Walnut St., Nogales.
Evidence read/viewed: NPS Text inventory form + Photos PDF photo viewed. 1917-30 house at 334-338 Walnut, 1-story 70x30ft reinforced-concrete stucco Second Renaissance Revival, flat built-up roof, classical cornice, central recessed entry two wood doors on flanking walls, flat-roofed portico on 2 classical square columns, classical pilasters/cantons, 1/1 double-hung wood windows, original garage; photo shows raised terrace, portico right, pilastered side wall.
MATCH: Score38.5 dist1.5m area236.2m2 margin 2.4 over 22.6m2 fragment; block 21x10.9m close to documented 70x30ft, notch at SE corner excluded from modelled block.
Frame: u at 132.4deg, modelled block u[-14.4,6.6] v[-5.5,5.4] m about anchor;
openings placed only on modelled wall segments below, never on footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001857"; NAME='House at 334--338 Walnut Street'; GERS="580b82aa-bfc7-46f8-98dc-7142756d59f2"
ANG=132.4; EAVE=4.0; TOTAL=4.6
WALL=[0.87, 0.83, 0.75, 1]; ROOF=[0.45, 0.43, 0.41, 1]; ACCENT=[0.35, 0.31, 0.27, 1]; TEXTURE="stucco"
ANCHOR=(-110.94412497,31.34005092)
FOOTPRINTS=[{'gersId': '580b82aa-bfc7-46f8-98dc-7142756d59f2', 'version': 1, 'outline': [[-110.9440643, 31.339922], [-110.9439795, 31.3399884], [-110.9441376, 31.3401371], [-110.9441822, 31.3401023], [-110.944173, 31.3400936], [-110.9442132, 31.3400621], [-110.9440643, 31.339922]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000008d74ab8c6bbc5bc0e030d12005573f400b26fe286abc5bc0f504d37a09573f4022bb1cc06cbc5bc002a8983913573f40c89d2d7b6dbc5bc05dcbbff110573f400a3197546dbc5bc03394c95f10573f40e59c33fd6dbc5bc0ed1b4e4f0e573f408d74ab8c6bbc5bc0e030d12005573f40",-110.94412497,31.34005092)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-14.4,6.6,-5.5,5.4
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0.2,U1-0.2,V0+0.2,V1-0.2,EAVE-0.12,EAVE,mat='roof')
    s.walls(U0,U1,V0,V1,EAVE,TOTAL)
    # Stage 2
    s.win(F,0.5,1.5,0.15,2.95,'door')
    for t in (0.16,0.32,0.68,0.84): s.win(F,t,1.0,1.15,3.1)
    for seg in (Lf,Rt):
        for t in (0.35,0.65): s.win(seg,t,0.95,1.15,3.05)
    for t in (0.3,0.7): s.win(Bk,t,0.95,1.15,3.05)
    # Stage 3
    s.box(-6.4,-0.4,V1,V1+2.3,3.25,3.5,mat='trim')
    for u in (-5.9,-0.9): s.box(u-0.26,u+0.26,V1+1.95,V1+2.45,0,3.25,mat='trim')
    s.band(U0,U1,V0,V1,3.7,4.0,mat='trim',off=0.1)
    for u in (-12.5,-8.5,1.5,5.5): s.box(u-0.3,u+0.3,V1,V1+0.13,0,3.7,mat='trim')
    s.steps(F,0.5,w=2.6,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.0m one-story, parapet total 4.6m photo proportion.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
