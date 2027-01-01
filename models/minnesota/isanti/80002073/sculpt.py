#!/usr/bin/env python3
"""Olson, Oscar, House (80002073), 309 Beechwood, Braham, Minnesota.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for text-only/not-digitized labels). 1914 two-story Colonial Revival frame house, bevel siding, two-story entrance portico on columns with pediment, large three-part windows, corner pilasters, bay windows, central entry with sidelights, central second-story balcony/door flanked by oval windows, shutters on west front, two interior chimneys piercing gable roof (south ridge end and rear). Front west.
MATCH: REASSIGNED: top candidate af55cadd (score29.9,10.1m,61.7m2,11.6x7.8) north is likely garage (text: garage immediately northeast); chosen a02e181d score21.4 dist18.6m area99.2m2 11.1x14.0m house size/layout convergence. identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 11.1m, v north depth 14.0m, rooted in Overture footprint bbox 11.1x14.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002073"; NAME='Olson, Oscar, House'; GERS="a02e181d-fba2-452b-acf3-9d94e049aab9"
ANG=0.0; EAVE=6.4; TOTAL=8.8; W=11.05; D=13.95
U0=-5.53; U1=5.53; V0=-6.98; V1=6.98
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-93.16831300,45.72590400)
FOOTPRINTS=[
 {'gersId': 'a02e181d-fba2-452b-acf3-9d94e049aab9', 'version': 4, 'outline': [[-93.1683841, 45.7258602], [-93.1682845, 45.7258409], [-93.1682419, 45.7259478], [-93.1683415, 45.7259671], [-93.1683841, 45.7258602]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a6aa1acec64a57c0e83baefce8dc46401efb592cc54a57c0b3ccc75ae8dc46404894ac79c44a57c034cd85dbebdc4640d0436d1bc64a57c0693c6c7decdc4640a6aa1acec64a57c0e83baefce8dc4640",-93.16831300,45.72590400)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.45)
    # STAGE2 openings/features
    Wf=((U0,V1),(U0,V0)); Ef=((U1,V0),(U1,V1)); Nf=((U1,V1),(U0,V1)); Sf=((U0,V0),(U1,V0))
    s.win(Wf,0.5,1.5,0.25,2.8,'door'); s.win(Wf,0.5,1.2,3.7,6.0,'door')
    for t in (0.16,0.84): s.win(Wf,t,1.9,1.0,3.1); s.win(Wf,t,1.9,3.9,6.0)
    for f in (Nf,Sf):
     for t in (0.3,0.7): s.win(f,t,1.15,1.1,3.0); s.win(f,t,1.15,4.0,6.0)
    for t in (0.3,0.7): s.win(Ef,t,1.15,1.1,3.0); s.win(Ef,t,1.15,4.0,6.0)
    # STAGE3 materials/refinement
    for v in ((V0+V1)/2-2.6,(V0+V1)/2+2.6): s.column(U0-1.55,v,0.35,6.55,0.30,mat='trim')
    s.prism([(U0-1.85,(V0+V1)/2-3.4),(U0-1.85,(V0+V1)/2+3.4),(U0-1.85,(V0+V1)/2)],6.55,7.85,mat='wall',cap='trim')
    s.box(U0-1.85,U0,(V0+V1)/2-3.4,(V0+V1)/2+3.4,6.3,6.6,mat='trim')
    s.box(U0-1.5,U0,(V0+V1)/2-1.5,(V0+V1)/2+1.5,3.45,3.62,mat='trim')
    s.rail(((U0-1.5,(V0+V1)/2-1.5),(U0-1.5,(V0+V1)/2+1.5)),3.62,4.45,n=7)
    for t in (0.34,0.66): s.win(Wf,t,0.65,4.55,5.35,'disc')
    s.chimney(0,V0+1.2,7.6,9.7,0.85); s.chimney(U1-2.2,(V0+V1)/2,7.4,9.5,0.85)
    s.steps(Wf,0.5,w=2.4,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.8m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
