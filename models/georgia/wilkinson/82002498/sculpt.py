#!/usr/bin/env python3
"""Elam-Camp House (82002498), 216 Jackson St., Gordon.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ga3). 1915 two-story brick Georgian house, full basement, partial wrap-around one-story porch (front + southeast side, brick/concrete pillars, cement floor, part screened), four-over-four, 2/2 windows concrete sills/lintels original shutters, virtually flat roof, two interior chimneys, front door large sidelights plain flat concrete lintel, 12ft ceilings. Photos 1-8 viewed: front/side facing NW, side/rear facing SE, front door facing west (front = east/+u face).
MATCH: score 39.4, dist 0.6m, margin 8.0 over 25.4m2 shed candidate (rejected by size); 13.5x15.2m incl. porch strips. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82002498"; NAME="Elam-Camp House"; GERS="029cf282-c584-4f40-bb1f-200818321c59"
ANCHOR=(-83.3368054,32.8833328)
FOOTPRINTS=[{'gersId': '029cf282-c584-4f40-bb1f-200818321c59', 'version': 2, 'outline': [[-83.3368162, 32.8832417], [-83.3366988, 32.8833135], [-83.3367946, 32.8834239], [-83.336912, 32.8833521], [-83.3368162, 32.8832417]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d5f088658ed554c052fb63100e7140408ea61f798cd554c0c24eb16a107140400b1ef00a8ed554c09c80cb0814714040516859f78fd554c02d2d7eae11714040d5f088658ed554c052fb63100e714040",-83.3368054,32.8833328)
ANG=36; EAVE=8.6; TOTAL=9.0
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-6.8,4.6,-5.4,7.6
WALL=[0.5,0.26,0.2,1]; ROOF=[0.28,0.28,0.3,1]; ACCENT=[0.82,0.8,0.74,1]; TEXTURE="brick"
F=((U1,V0),(U1,V1)); Bk=((U0,V1),(U0,V0)); Lf=((U0,V0),(U1,V0)); Rt=((U1,V1),(U0,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: two-story brick Georgian block, full basement, virtually flat roof; porch footprint strips east(+u front)/southeast(-v)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.35,U1+0.35,V0-0.35,V1+0.35,EAVE,TOTAL,mat='roof')
    s.box(U1,6.8,V0-2.2,V1,0,0.45,mat='trim'); s.box(U0,U1,-7.6,V0,0,0.45,mat='trim')
    # === STAGE2 ===
    # front door with sidelights, centred on front; 2/2 windows, concrete lintels (stage 3 bands)
    s.win(F,0.5,1.25,0.9,3.6,'door')
    for t in (0.427,0.573): s.win(F,t,0.45,0.9,3.6)  # stage-5: large front-door sidelights
    s.box(U1,U1+0.16,-0.1,2.3,3.6,3.85,mat='trim')  # plain flat concrete lintel over door+sidelights
    for t in (0.14,0.86): s.win(F,t,1.05,1.5,4.1); s.win(F,t,1.05,5.2,7.7)
    s.win(F,0.5,1.05,5.2,7.7)
    for seg in (Lf,Rt):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,1.05,1.5,4.1); s.win(seg,t,1.05,5.2,7.7)
    for t in (0.25,0.75): s.win(Bk,t,1.05,1.5,4.1); s.win(Bk,t,1.05,5.2,7.7)
    s.win(Bk,0.5,1.1,0.2,2.6,'door')  # rear basement kitchen entrance
    for t in (0.3,0.7): s.win(Lf,t,0.9,0.25,1.15)
    # === STAGE3 ===
    # partial wrap-around one-story porch: flat roof, brick/concrete pillars, screened panels
    s.box(U1,6.95,V0-2.35,V1+0.15,3.55,3.85,mat='roof'); s.box(U0-0.15,U1,-7.75,V0,3.55,3.85,mat='roof')
    for v in (-7.0,-3.5,0.0,3.5,7.1): s.box(6.35,6.8,v-0.24,v+0.24,0.45,3.55,mat='trim')
    for u in (-6.3,-3.5,-0.5,2.5): s.box(u-0.24,u+0.24,-7.6,-7.15,0.45,3.55,mat='trim')
    # stage-5: part-screened porch reads dark/open, not solid pale panels. Screened bay (front, v 0..6.8) dark screen;
    # remaining front + southeast porch open with low rail between pillars.
    s.box(6.55,6.68,0.2,6.8,0.7,3.4,mat='roof')
    s.box(6.55,6.68,-6.8,0.2,0.7,1.35,mat='trim'); s.box(6.5,6.72,-6.8,0.2,1.35,1.5,mat='trim')
    s.box(-6.0,4.0,-7.5,-7.36,0.7,1.35,mat='trim'); s.box(-6.0,4.0,-7.55,-7.31,1.35,1.5,mat='trim')
    # stage-5: original shutters (dark) + concrete sill/lintel contrast on front and side windows
    for v in (-3.58,5.78):
        for h0,h1 in ((1.5,4.1),(5.2,7.7)):
            s.box(U1,U1+0.12,v-0.95,v-0.58,h0,h1,mat='roof'); s.box(U1,U1+0.12,v+0.58,v+0.95,h0,h1,mat='roof')
            s.box(U1,U1+0.14,v-0.62,v+0.62,h1,h1+0.16,mat='trim'); s.box(U1,U1+0.14,v-0.62,v+0.62,h0-0.16,h0,mat='trim')
    for v in (V0-0.12,V1):
        for u in (-4.29,-1.1,2.09):
            for h0,h1 in ((1.5,4.1),(5.2,7.7)):
                s.box(u-0.95,u-0.58,v,v+0.12,h0,h1,mat='roof'); s.box(u+0.58,u+0.95,v,v+0.12,h0,h1,mat='roof')
                s.box(u-0.62,u+0.62,v-0.02,v+0.14,h1,h1+0.16,mat='trim'); s.box(u-0.62,u+0.62,v-0.02,v+0.14,h0-0.16,h0,mat='trim')
    s.band(U0,U1,V0,V1,0.8,1.0,mat='trim',off=0.05)  # basement storey distinguished
    s.band(U0,U1,V0,V1,8.25,8.6,mat='trim',off=0.09)
    s.chimney(-2.5,1.1,8.4,10.0,0.85); s.chimney(1.5,1.1,8.4,10.0,0.85)  # two interior chimneys
    s.steps(((6.8,V0-2.2),(6.8,V1)),0.5,w=2.2,top=0.85,n=3)
    # === STAGE5 fix (f-ga3, judge largest discrepancy) folded in above ===
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 9.0m from basement+two 12ft-ceiling floors + photos; Overture height 5.27m noted. Chimneys to 10.0m.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
