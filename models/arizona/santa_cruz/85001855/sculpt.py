#!/usr/bin/env python3
"""Marsh, George B., Building (85001855), 213--225 Grand, Nogales.
Evidence read/viewed: NPS Text inventory form + Photos PDF photo viewed. 1905-14 George B. Marsh Building, 2-story 200x70ft fired-brick commercial, flat built-up roof parapet, paired 2/2 double-hung upper windows, entry at north bay to 2nd level, various recessed storefront bays with display windows, photo shows long Grand Ave facade ~10 upper bays, Carlos Cota Furniture signage (lettering not modelled).
MATCH: Score90.0 point-in-footprint but area3924.0m2 is a merged city-block trapezoid, 3x documented 200x70ft=1301m2; documented block modelled along front (Grand Ave) edge centred on NRHP point, openings on that block's front wall only, remainder of merged footprint not modelled.
Frame: u at -122.5deg, modelled block u[-55,6] v[-5,15.5] m about anchor;
openings placed only on modelled wall segments below, never on footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001855"; NAME='Marsh, George B., Building'; GERS="d8b6de9c-81be-477e-9bd8-f6c8a2195f3c"
ANG=-122.5; EAVE=7.8; TOTAL=8.4
WALL=[0.66, 0.5, 0.42, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.3, 0.25, 0.21, 1]; TEXTURE="brick"
ANCHOR=(-110.94039715,31.33554490)
FOOTPRINTS=[{'gersId': 'd8b6de9c-81be-477e-9bd8-f6c8a2195f3c', 'version': 1, 'outline': [[-110.9402778, 31.3362001], [-110.9407606, 31.3350913], [-110.9406318, 31.334963], [-110.9399184, 31.3359252], [-110.9402778, 31.3362001]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e909f0822dbc5bc07469b23511563f406297f26b35bc5bc093ac1e8bc8553f40f8a4b84f33bc5bc0bb5e9a22c0553f40273a819f27bc5bc0fae6a331ff553f40e909f0822dbc5bc07469b23511563f40",-110.94039715,31.33554490)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-55,6,-5,15.5
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0.2,U1-0.2,V0+0.2,V1-0.2,EAVE-0.12,EAVE,mat='roof')
    s.walls(U0,U1,V0,V1,EAVE,TOTAL)
    # Stage 2
    for t in (0.1,0.26,0.42,0.58,0.74,0.9): s.win(F,t,5.4,0.25,3.5)
    s.win(F,0.035,1.5,0.15,3.6,'door')
    for i in range(10):  # documented PAIRED 2/2 upper windows, 10 bays
        for dt in (-0.013,0.013): s.win(F,0.07+i*0.095+dt,0.72,4.7,7.15)
    for t in (0.25,0.5,0.75): s.win(Bk,t,1.1,4.7,7.1)
    # Stage 3
    s.band(U0,U1,V0,V1,7.45,7.8,mat='trim',off=0.09)
    s.box(-52,3,V1,V1+0.12,3.7,4.3,mat='accent')
    for u in (-52,-45,-33,-21,-9,3,5.7): s.box(u-0.32,u+0.32,V1,V1+0.22,0,7.8,mat='trim')  # storefront piers = recessed bays between; end piers delineate documented 200ft block in merged footprint
    # Stage 5 fix: see README fix round (judge largest discrepancy)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8m two-story, parapet total 8.4m photo proportion.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
