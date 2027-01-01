#!/usr/bin/env python3
"""United States Post Office-Adel, Georgia (08001319), 115 E. 4th St., Adel.
Evidence: NPS nomination Section 7 + Photos PDF (cache-ga5). 1939 Colonial Revival post office: one-story five-bay brick, square massive block, flat roof, marble beltcourse/coping/sills, 8/12 sash, small square cupola, granite steps, Classical surround with fluted pilasters/entablature/transom, metal lettering above entry (not modelled), six-bay sides (blind east vault window), rear mailing-platform ell, chimney in photo 1. Photos 1-2 viewed.
MATCH: Score90 point-in-footprint area1097.6; footprint larger than main block (rear ell/lot structures), main block modelled within it. GERS 097c1a8e-1a24-49f0-bdc8-37f9a8b9f479 v2 score 90.0 dist 0.0m area 1097.6m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -74.2deg, front at +v (inferred street side; openings on all elevations).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="08001319"; NAME='United States Post Office-Adel, Georgia'; GERS="097c1a8e-1a24-49f0-bdc8-37f9a8b9f479"
ANG=-74.2; EAVE=5.8; TOTAL=8.6
U0,U1,V0,V1=-13,13,-10,10
WALL=[0.52, 0.28, 0.22, 1]; ROOF=[0.28, 0.28, 0.3, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-83.42264590,31.13693530)
FOOTPRINTS=[{'gersId': '097c1a8e-1a24-49f0-bdc8-37f9a8b9f479', 'version': 2, 'outline': [[-83.4225524, 31.137128], [-83.4228512, 31.1370514], [-83.4227475, 31.1367348], [-83.4224325, 31.136827], [-83.4225524, 31.137128]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002ab638190bdb54c0ab5d13d21a233f40c2c47afe0fdb54c0fbdef0cc15233f40cfbd874b0edb54c0a039460d01233f401f11532209db54c0b535221807233f402ab638190bdb54c0ab5d13d21a233f40",-83.42264590,31.13693530)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # Stage 5 fix: smaller five-bay block inside the oversize footprint, flat
    # roof slab (not a cap), square cupola standing on it with arched lights.
    s.walls(U0,U1,V0,V1,0,EAVE); s.walls(-5,5,V0-3.5,V0,0,4.0)
    s.box(U0-0.25,U1+0.25,V0-0.25,V1+0.25,EAVE,EAVE+0.28,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.05,EAVE+0.42,mat='trim',off=0.14)
    for t in (0.1,0.3,0.7,0.9): s.win(F,t,1.65,1.55,4.65)
    s.win(F,0.5,2.1,0.3,3.9,'door'); s.win(F,0.5,2.1,3.95,4.5)
    for t in [i/7 for i in range(1,7)]:
        s.win(Lf,t,1.45,1.55,4.65); s.win(Rt,t,1.45,1.55,4.65)
    for t in (0.18,0.38,0.62,0.82): s.win(Bk,t,1.45,1.55,4.65)
    s.band(U0,U1,V0,V1,4.95,5.25,mat='trim',off=0.1); s.band(U0,U1,V0,V1,0.9,1.15,mat='trim',off=0.08)
    for u in (-1.85,1.85):
        s.box(u-0.3,u+0.3,V1,V1+0.42,0.3,4.55,mat='trim')
    s.box(-2.6,2.6,V1,V1+0.6,4.55,5.05,mat='trim')
    s.box(-1.85,1.85,-1.85,1.85,6.08,7.7,mat='trim')
    for seg in (((-1.45,1.45),(1.45,1.45)),((1.45,-1.45),(-1.45,-1.45)),
                ((-1.45,-1.45),(-1.45,1.45)),((1.45,1.45),(1.45,-1.45))):
        s.win(seg,0.5,1.15,6.3,7.25,'arch')
    s.pyramid(0,0,2.25,2.25,7.7,8.6)
    s.chimney(8,-5,5.6,7.5,1.0); s.steps(F,0.5,w=4.2,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 7.6m from nomination form, photo proportion and footprint scale; Overture height 4.180906295776367 noted not blindly used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
