#!/usr/bin/env python3
"""Dawson Armory and Community Building (95000615), 676 Pine St., Dawson, Minnesota.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for text-only/not-digitized labels). 1923 Late Romanesque Revival armory/community building, approx 116x110ft, reddish-brown brick, limestone trim, three-part south front with recessed central entrance flanked by three-bay projecting wings, brick parapet with stone coping, ARMORY limestone panel, buttressed entrance bay, three rounded-arch garage doors in east wing, rounded-arch first-story windows west wing, rectangular upper windows, flat roof south administrative half, gabled asphalt roof north drill-hall half with ridge ventilators, tall chimney. Front south.
MATCH: score 90.0 point-in-footprint, margin 66.9; 39.5x34.7m vs documented 35.4x33.5m. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 39.5m, v north depth 34.7m, rooted in Overture footprint bbox 39.5x34.7m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="95000615"; NAME='Dawson Armory and Community Building'; GERS="fbeb51ee-f30d-4d68-8ea5-7a4105736dbd"
ANG=0.0; EAVE=8.2; TOTAL=10.6; W=39.52; D=34.65
U0=-19.76; U1=19.76; V0=-17.33; V1=17.33
WALL=[0.48, 0.26, 0.2, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-96.05563505,44.92919435)
FOOTPRINTS=[
 {'gersId': 'fbeb51ee-f30d-4d68-8ea5-7a4105736dbd', 'version': 2, 'outline': [[-96.0553843, 44.929349], [-96.0558831, 44.9293511], [-96.0558858, 44.9290397], [-96.055387, 44.9290376], [-96.0553843, 44.929349]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008f4d976a8b0358c000c974e8f47646408bb9b596930358c0358012faf4764640e4d308a2930358c0c317dcc5ea764640e867ea758b0358c08e603eb4ea7646408f4d976a8b0358c000c974e8f4764640",-96.05563505,44.92919435)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,(V0+V1)/2,EAVE,EAVE+0.45,mat='wall')
    s.roof_gable(U0,U1,(V0+V1)/2,V1,EAVE,TOTAL,axis='u',over=0.3)
    # STAGE2 openings/features
    Sf=((U0,V0),(U1,V0)); Nf=((U1,V1),(U0,V1)); Ef=((U1,V0),(U1,V1)); Wf=((U0,V1),(U0,V0))
    s.win(Sf,0.5,2.4,0.2,3.4,'door')
    for t in (0.10,0.20,0.30): s.win(Sf,t,1.3,1.0,3.4,'arch')
    for t in (0.70,0.80,0.90): s.win(Sf,t,2.7,0.1,3.9,'arch')
    for t in (0.10,0.20,0.30,0.42,0.58,0.70,0.80,0.90): s.win(Sf,t,1.25,5.0,7.3)
    for f in (Ef,Wf):
     for t in (0.18,0.38,0.58,0.78): s.win(f,t,1.2,1.2,3.6); s.win(f,t,1.2,5.0,7.3)
    for t in (0.2,0.4,0.6,0.8): s.win(Nf,t,1.2,2.0,5.0)
    # STAGE3 materials/refinement
    s.band(U0,U1,V0,V1,7.8,8.2,mat='trim',off=0.1)
    s.box(-2.4,2.4,V0-0.18,V0+0.02,4.1,5.0,mat='trim')
    for u in (-3.2,3.2): s.box(u-0.45,u+0.45,V0-0.55,V0+0.1,0,5.6,mat='wall')
    for u in (-12,-6,0,6,12): s.cyl(u,V1-D*0.25,TOTAL-0.4,TOTAL+0.55,0.35,mat='trim',seg=8) if False else s.box(u-0.35,u+0.35,V1-D*0.25-0.35,V1-D*0.25+0.35,TOTAL-0.3,TOTAL+0.5,mat='trim')
    s.chimney(U1-2.5,V1-4.0,8.0,12.2,1.1)
    s.column(0,V0-0.2,EAVE+0.45,EAVE+3.4,0.05,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 10.6m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
