#!/usr/bin/env python3
"""Burton Building (85001848), 322--324 Grande, Nogales.
Evidence read/viewed: Text PDF not digitized; inventory form+photo in Photos PDF viewed. 1916 Burton Building, 2-story concrete-brick commercial/hotel, 90x50ft, flat built-up roof, parapet with central raised tablet, paired 1/1 double-hung upper windows, central entry to 2nd-level stairs with transom, two symmetrical storefront bays (one recessed central entry), south bay obscured by wood sheathing in 1984 photo (Money Exchange).
MATCH: Score90.0 point-in-footprint area1438.4m2 but footprint is merged Burton (north, 90ft frontage) + Bowman Hotel 85001852 (south) along Grand Ave; duplicate GERS flagged, only the north 25m half modelled here, openings on that block's walls only. Neighbour 1289.5m2 north rejected.
Frame: u at -110deg, modelled block u[-29,-2] v[-3,12] m about anchor;
openings placed only on modelled wall segments below, never on footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001848"; NAME='Burton Building'; GERS="0f5e3d23-7ee5-44a1-94f3-5a4bc8f71c9a"
ANG=-110; EAVE=7.6; TOTAL=8.6
WALL=[0.72, 0.62, 0.52, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.28, 0.24, 0.2, 1]; TEXTURE="concrete"
ANCHOR=(-110.94007063,31.33712230)
FOOTPRINTS=[{'gersId': '0f5e3d23-7ee5-44a1-94f3-5a4bc8f71c9a', 'version': 1, 'outline': [[-110.9398093, 31.3373169], [-110.940082, 31.3374175], [-110.9402959, 31.3369109], [-110.9400953, 31.3368439], [-110.9398093, 31.3373169]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000081fee7d525bc5bc05be37d665a563f40bb63b14d2abc5bc01c9947fe60563f4006c4dace2dbc5bc07a2af1ca3f563f40e4277a852abc5bc06b5bde663b563f4081fee7d525bc5bc05be37d665a563f40",-110.94007063,31.33712230)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-29,-2,-3,12  # 27x15m = documented 90x50ft; u=-2 party line shared with Bowman Hotel south half
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0.2,U1-0.2,V0+0.2,V1-0.2,EAVE-0.12,EAVE,mat='roof')
    s.walls(U0,U1,V0,V1,EAVE,8.15)
    # Stage 2
    for t in (0.18,0.82): s.win(F,t,4.6,0.25,3.35)
    s.win(F,0.5,1.5,0.15,3.5,'door')
    for c in (0.16,0.38,0.62,0.84):  # documented PAIRED 1/1 upper windows
        for dt in (-0.028,0.028): s.win(F,c+dt,0.78,4.55,6.95)
    for t in (0.3,0.7): s.win(Bk,t,1.1,4.55,6.9)
    s.win(Lf,0.5,1.1,4.55,6.9)
    # Stage 3
    s.box(-19.5,-13.5,V1-0.25,V1+0.15,8.15,TOTAL,mat='wall')
    s.band(U0,U1,V0,V1,7.3,7.6,mat='trim',off=0.08)
    s.box(-27,-4,V1,V1+0.12,3.55,4.05,mat='accent')
    s.box(U1-0.3,U1,V1,V1+0.18,0,8.15,mat='trim')  # party-wall seam pilaster at Burton/Bowman split
    s.box(-24.5,-20.5,V1,V1+0.1,0.25,3.35,mat='trim')  # south-bay sheathing panel (1984 photo, lettering omitted)
    # Stage 5 fix: see README fix round (judge largest discrepancy)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m two-story, parapet tablet total 8.6m photo proportion.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
