#!/usr/bin/env python3
"""Frisco Station (79003137), Texas Ave., Idabel.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok4-1. 1912 Frisco Station, brick, 24x102 ft, wide 8-ft overhanging eaves on modillions, clay-tile hip roof with plastered eyelid dormers north/south, IDABEL sign on north end. Photos north end/east face viewed: long low depot, large freight doors/windows, raised platform.
MATCH: nearest 15.5m score24.5 area503m2 35.6x14.2 incl overhangs/platform vs 31x7.3m walls; assumptive <=25m Texas Ave, identity_held, footprint oversize. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 31.1m at 27deg, v depth 7.3m, front facade at +v, centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79003137"; NAME="Frisco Station"; GERS="1b7b2753-22fa-49e4-8af8-e074e102d8eb"
ANG=27; EAVE=3.9; TOTAL=6.4; W=31.1; D=7.3; OU=0; OV=0
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.48, 0.26, 0.2, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-94.8291539,33.89441697)
FOOTPRINTS=[{'gersId': '1b7b2753-22fa-49e4-8af8-e074e102d8eb', 'version': 2, 'outline': [[-94.8291738, 33.8945887], [-94.8293105, 33.8945303], [-94.829134, 33.8942453], [-94.8289973, 33.8943036], [-94.8291738, 33.8945887]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ce6cfc2e11b557c082efece181f24040afee586c13b557c0fae307f87ff240401b800d8810b557c0050d47a176f240403afeb04a0eb557c0f858558a78f24040ce6cfc2e11b557c082efece181f24040",-94.8291539,33.89441697)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0.45,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.5,over=2.3)
    s.box(U0-1,U1+1,V0-2.2,V1+2.2,0,0.45,mat='trim')
    # Stage 2: openings/features
    for t in (.1,.28,.46,.64,.82,.94):
     s.win(F,t,1.5,1.1,3.3); s.win(Bk,t,1.5,1.1,3.3)
    s.win(F,.55,2.6,0.5,3.4,'door'); s.win(Bk,.35,2.6,0.5,3.4,'door')
    s.win(Lf,.5,2.2,1.2,3.3); s.win(Rt,.5,2.2,1.2,3.3)
    # Stage 3: materials/refinement
    s.brackets(((U0,V1+2.1),(U1,V1+2.1)),EAVE,n=18); s.brackets(((U1,V0-2.1),(U0,V0-2.1)),EAVE,n=18)
    s.box(U0-0.28,U0+0.05,OV-2.7,OV+2.7,3.75,4.9,mat='trim'); s.box(U1-0.05,U1+0.28,OV-2.7,OV+2.7,3.75,4.9,mat='trim')
    for u in (OU-8,OU+8): s.box(u-1.5,u+1.5,V1+0.35,V1+1.35,4.5,5.05,mat='wall'); s.win(((u-1.5,V1+1.36),(u+1.5,V1+1.36)),.5,2.3,4.62,4.98)
    # Stage 5 fix: eyelid (low wide) dormers replacing gabled dormers and
    # IDABEL sign panels on both ends (above; lettering not modelled);
    # larger freight doors.
    s.win(F,.82,3.1,0.5,3.5,'door'); s.win(Bk,.18,3.1,0.5,3.5,'door')
    s.band(U0,U1,V0,V1,3.55,3.9,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.4m from nomination dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
