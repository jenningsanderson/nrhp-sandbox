#!/usr/bin/env python3
"""Bowman Hotel (85001852), 314--316 Grand Ave., Nogales.
Evidence read/viewed: Text PDF not digitized; inventory form+photo in Photos PDF viewed. 1917 Bowman Hotel, 3-story 90x70ft glazed fired-brick commercial/hotel, flat built-up roof, artstone decorative cornice with enriched cresting border, artstone pilaster capitals and cartouches at attic, central entry with aluminum storefront door, two symmetrical storefronts with display windows, upper windows obscured by wood sheathing in 1984 photo.
MATCH: Score35.9 dist4.1m area1438.4m2 merged Burton+Bowman Hotel footprint (duplicate GERS with 85001848 flagged); only south 30m half modelled here as 3-story block, openings on that block's front wall only. 852.1m2 candidate south-west rejected as neighbour.
Frame: u at -110deg, modelled block u[-2,25.4] v[-10.65,10.65] m about anchor;
openings placed only on modelled wall segments below, never on footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001852"; NAME='Bowman Hotel'; GERS="0f5e3d23-7ee5-44a1-94f3-5a4bc8f71c9a"
ANG=-110; EAVE=10.8; TOTAL=11.6
WALL=[0.58, 0.42, 0.34, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-110.94007063,31.33712230)
FOOTPRINTS=[{'gersId': '0f5e3d23-7ee5-44a1-94f3-5a4bc8f71c9a', 'version': 1, 'outline': [[-110.9398093, 31.3373169], [-110.940082, 31.3374175], [-110.9402959, 31.3369109], [-110.9400953, 31.3368439], [-110.9398093, 31.3373169]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000081fee7d525bc5bc05be37d665a563f40bb63b14d2abc5bc01c9947fe60563f4006c4dace2dbc5bc07a2af1ca3f563f40e4277a852abc5bc06b5bde663b563f4081fee7d525bc5bc05be37d665a563f40",-110.94007063,31.33712230)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-2,25.4,-10.65,10.65  # 27.4x21.3m = documented 90x70ft; u=-2 party line shared with Burton north half
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0.2,U1-0.2,V0+0.2,V1-0.2,EAVE-0.12,EAVE,mat='roof')
    s.walls(U0,U1,V0,V1,EAVE,11.25)
    # Stage 2
    for t in (0.22,0.78): s.win(F,t,5.2,0.25,3.45)
    s.win(F,0.5,1.7,0.15,3.55,'door')
    for t in (0.12,0.27,0.42,0.58,0.73,0.88):
        s.win(F,t,1.2,4.6,7.0); s.win(F,t,1.2,7.9,10.25)
    for t in (0.3,0.7): s.win(Bk,t,1.1,7.9,10.2)
    # Stage 3
    s.band(U0,U1,V0,V1,10.45,10.95,mat='trim',off=0.12)
    for u in (1,6.5,11.7,16.9,22.4):
        s.box(u-0.28,u+0.28,V1,V1+0.14,3.7,10.45,mat='trim')
        s.box(u-0.45,u+0.45,V1,V1+0.2,10.15,10.5,mat='trim')  # artstone pilaster capitals
    for t in (0.2,0.5,0.8): s.win(F,t,0.6,10.55,11.15,'disc')
    s.box(0,23.4,V1,V1+0.12,3.65,4.15,mat='accent')
    for i in range(18): s.box(0.4+i*1.35,0.95+i*1.35,V1-0.05,V1+0.12,11.25,11.55,mat='trim')  # enriched cresting border
    s.box(U0,U0+0.3,V1,V1+0.18,0,11.25,mat='trim')  # party-wall seam pilaster at Burton/Bowman split
    # Stage 5 fix: see README fix round (judge largest discrepancy)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.8m three-story, cornice total 11.6m photo proportion.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
