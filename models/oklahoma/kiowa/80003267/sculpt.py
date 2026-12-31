#!/usr/bin/env python3
"""Hobart Public Library (80003267), 200 S. Main St., Hobart.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok1-2). 1912 Carnegie library, one story+basement, approx 58x32 ft, faces west, red face brick, cut-stone entry/belt courses/bracketed terra-cotta cornice, plain parapet hiding low-pitched roof, cartouche 'CARNEGIE LIBRARY' over entry, triple windows either side of entry, short high double-sash windows other sides, covered basement stair south wall; photo viewed.
MATCH: score 90 point-in-footprint but same MERGED GERS eeec8b3d as Hobart City Hall (78002240); north-west block of outline approx 7x15 m modelled as library portion (documented 9.8x17.7 m); identity_held merged/shared GERS. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 6.6m, v north depth 15.2m (NW portion of merged footprint), centre offset (-17.7,17.9) from anchor; front facade at -v (south) unless noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80003267"; NAME="Hobart Public Library"; GERS="eeec8b3d-1815-4a67-aba9-58e3018bd724"
ANG=0.0; EAVE=5.6; TOTAL=6.15; W=6.6; D=15.2; CU=-17.7; CV=17.9
WALL=[0.52, 0.28, 0.21, 1]; ROOF=[0.4, 0.36, 0.33, 1]; ACCENT=[0.88, 0.84, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-99.09273676,35.02617743)
FOOTPRINTS=[
 {'gersId': 'eeec8b3d-1815-4a67-aba9-58e3018bd724', 'version': 4, 'outline': [[-99.0929656, 35.0261308], [-99.0929347, 35.0261309], [-99.0929336, 35.0259245], [-99.0925917, 35.0259257], [-99.0925928, 35.0261268], [-99.0925498, 35.0261269], [-99.0925503, 35.0262026], [-99.0924832, 35.0262029], [-99.0924836, 35.0262721], [-99.092894, 35.0262706], [-99.0928947, 35.0264078], [-99.0929671, 35.0264075], [-99.0929656, 35.0261308]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000cbe9fc25f3c558c08bb5094158834140784a62a4f2c558c02075e04158834140c52cc59ff2c558c024d5777e5183414063d8bc05edc558c01ed088885183414016f6590aedc558c04ac67b1f588341401610ff55ecc558c0df855220588341400aef1758ecc558c0fb08579b5a8341407cdba73eebc558c0ba47db9d5a834140a55a5540ebc558c00c2659e25c834140a8ffacf9f1c558c053ecc3d55c834140319e9cfcf1c558c0feadae5461834140a786472cf3c558c03f6f2a5261834140cbe9fc25f3c558c08bb5094158834140",-99.09273676,35.02617743)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    # plain parapet partly hiding a low-pitched roof set inside it
    s.box(U0,U1,V0,V1,EAVE,6.05,mat='wall')
    s.roof_hip(U0+0.45,U1-0.45,V0+0.45,V1-0.45,5.65,TOTAL,2.6,over=0)
    # front is west face Lf; documented triple windows either side of entry
    for c in (0.24,0.76):
     for dt in (-0.055,0,0.055): s.win(Lf,c+dt,0.62,2.2,4.4)
    s.win(Lf,0.5,1.5,0.7,3.6,'door')
    for t in (0.25,0.5,0.75):
     s.win(F,t,1.0,3.0,4.6); s.win(Bk,t,1.0,3.0,4.6); s.win(Rt,t,1.0,3.0,4.6)
    for t in (0.25,0.75): s.win(Lf,t,0.9,0.35,1.25)
    s.band(U0,U1,V0,V1,5.25,5.6,mat='trim',off=0.10)
    s.band(U0,U1,V0,V1,1.55,1.8,mat='trim',off=0.07)
    s.box(U0-0.55,U0+0.05,CV-1.7,CV+1.7,0,5.9,mat='wall')
    s.box(U0-0.62,U0,CV-1.1,CV+1.1,4.55,5.35,mat='trim')
    s.steps(Lf,0.5,w=2.2,top=0.7,n=3)
    # south basement stair: low, with its own door/window, not a blank annex
    s.box(U0+1.2,U1-1.2,V0-0.9,V0,0,2.2,mat='wall')
    s.win(((U0+1.2,V0-0.9),(U1-1.2,V0-0.9)),0.35,0.9,0.1,1.9,'door')
    s.win(((U0+1.2,V0-0.9),(U1-1.2,V0-0.9)),0.75,0.8,0.9,1.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/parapet-total 6.15m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
