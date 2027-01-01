#!/usr/bin/env python3
"""Hobart City Hall (78002240), Main and 3rd Sts., Hobart.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok1-2). 1912 three-story brick City Hall, 70x100 ft, loft/stage-fly superstructure atop, main entrance south with double-width stair, enclosed stair west, fire-exit stair north; photo: tall arched auditorium windows upper floor, storefront-like ground floor, dentilled cornice, recessed south portico entry.
MATCH: score 90 point-in-footprint but GERS eeec8b3d is MERGED with Hobart Public Library (80003267) and a north-east block; south block of outline is 32x22 m = documented 100x70 ft, modelled only that portion; identity_held merged/shared GERS. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 30.5m, v north depth 21.3m, centre offset (-2.4,-17.0) from anchor; front facade at -v (south) unless noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78002240"; NAME="Hobart City Hall"; GERS="eeec8b3d-1815-4a67-aba9-58e3018bd724"
ANG=0.0; EAVE=11.0; TOTAL=13.5; W=30.5; D=21.3; CU=-2.4; CV=-17.0
WALL=[0.48, 0.26, 0.2, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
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
    s.box(CU-6,CU+6,CV-4,CV+4,EAVE,TOTAL-0.6,mat='wall')
    s.roof_hip(CU-6,CU+6,CV-4,CV+4,TOTAL-0.6,TOTAL,2.0,over=0.2)
    for t in (0.08,0.20,0.32,0.44,0.56,0.68,0.80,0.92):
     s.win(F,t,1.7,5.2,10.2,'arch'); s.win(Bk,t,1.7,5.2,10.2,'arch')
    for t in (0.10,0.24,0.76,0.90): s.win(F,t,2.6,0.4,3.6)
    for t in (0.12,0.28,0.44,0.60,0.76,0.90): s.win(Bk,t,1.4,0.8,3.4)
    for t in (0.18,0.38,0.58,0.78):
     s.win(Lf,t,1.7,5.2,10.2,'arch'); s.win(Rt,t,1.7,5.2,10.2,'arch')
    s.win(F,0.5,2.2,0.1,3.8,'door')
    s.band(U0,U1,V0,V1,10.55,11.0,mat='trim',off=0.12)
    s.band(U0,U1,V0,V1,4.15,4.45,mat='trim',off=0.08)
    # recessed south portico: flush stone frame + dark reveal, no projecting canopy
    s.box(CU-2.0,CU-1.55,V0-0.10,V0+0.02,0,4.15,mat='trim')
    s.box(CU+1.55,CU+2.0,V0-0.10,V0+0.02,0,4.15,mat='trim')
    s.box(CU-2.0,CU+2.0,V0-0.10,V0+0.02,3.85,4.3,mat='trim')
    s.box(CU-1.55,CU+1.55,V0-0.04,V0+0.02,3.8,3.88,mat='accent')
    s.steps(F,0.5,w=3.4,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 13.5m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
