#!/usr/bin/env python3
"""Thief River Falls Auditorium and Municipal Building (100005247), 123 Main Ave. North, Thief River Falls.
Evidence: WEAK EVIDENCE: NPS Text+Photos PDFs not digitized (1965-byte placeholders); MN SHPO nomination PDF link dead (404); Mapillary panoramas none within 300m. Secondary sources: City Auditorium dedicated Feb 1934 (predecessor burned 1933), basement+ground+second floor with balcony/gym/stage, SW corner of Second St/Main Ave, county-owned, demolition debated 2023-24. Exterior form inferred: large rectangular brick municipal/auditorium block, flat parapet roof, tall auditorium windows, east Main Ave entrance. All facade detail flagged inference.
MATCH: score 109.6 point-in-footprint, name-sim 0.79 'Auditorium and Municipal Building', margin 79.6; 41.5x24.5m/1026.1m2, Overture height 7.60m. Identity confident, form evidence weak. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -0.3deg, U (-20.75, 20.75), V (-12.25, 12.25) (m rel. anchor). No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100005247"; NAME="Thief River Falls Auditorium and Municipal Building"; GERS="a0568842-06fd-46fc-aad9-89252258e096"
ANG=-0.3; EAVE=7.6; TOTAL=8.1; U0,U1=(-20.75, 20.75); V0,V1=(-12.25, 12.25); W=U1-U0; D=V1-V0
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-96.18200024999999, 48.1178341)
FOOTPRINTS=[{'gersId': 'a0568842-06fd-46fc-aad9-89252258e096', 'version': 2, 'outline': [[-96.1817203, 48.1179441], [-96.1822785, 48.117946], [-96.1822802, 48.1177241], [-96.181722, 48.1177222], [-96.1817203, 48.1179441]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003c612e4ea10b58c0ca20d2ca180f4840e4107173aa0b58c0d658c2da180f4840556d927aaa0b58c0bbb95395110f4840adbd4f55a10b58c0b0816385110f48403c612e4ea10b58c0ca20d2ca180f4840",-96.18200024999999,48.1178341)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')  # flat parapet cap (inferred)
    s.box(U0,U1,V0,V1,0,0.7,mat='trim')
    # Stage 2: openings/features
    # east Main Ave front (Rt): center entrance, tall windows; north Second St similar
    s.win(Rt,0.5,2.6,0.2,3.6,'door')
    for t in (0.14,0.30,0.70,0.86): s.win(Rt,t,1.5,1.4,6.4)
    for t in (0.08,0.20,0.32,0.44,0.56,0.68,0.80,0.92):
        s.win(F,t,1.6,1.6,6.4); s.win(Bk,t,1.6,1.6,6.4)
    for t in (0.25,0.5,0.75): s.win(Lf,t,1.5,1.6,6.4)
    s.win(F,0.5,1.8,0.2,3.2,'door')
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,6.95,7.35,mat='trim',off=0.1)  # stone cornice band (inferred)
    s.band(U0,U1,V0,V1,3.75,4.0,mat='trim',off=0.06)
    s.box(U1,U1+1.5,-2.2,2.2,3.7,3.95,mat='accent')  # entrance canopy
    s.box(U1-0.35,U1+0.35,-3.4,3.4,EAVE,8.75,mat='wall')  # stepped center parapet, east
    s.steps(Rt,0.5,w=3.6,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total 7.6/8.1m from Overture height 7.60m + parapet.",photo_credit="NRHP nomination Text/Photos PDFs (see README evidence quality)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
