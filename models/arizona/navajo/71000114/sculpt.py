#!/usr/bin/env python3
"""Smith, Jesse N., House (71000114), 203 W. Smith Ave., Snowflake.
Evidence: 1.5/2-story red-brick house, sandstone foundation, high gable roof, rear wing roof N-S, dormers flush with wall plane breaking fascia, white wood trim, double-hung windows, north porch (relocated) with 2nd-story door. Photo north facade: symmetrical, centre entry, paired dormers. Viewed.
MATCH: score90 point-in-footprint area238.7, margin 84.4; 11.9m front x 20.1m deep incl rear wing. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.9m at 0deg, v depth 20.1m. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="71000114"; NAME="Smith, Jesse N., House"; GERS="92ea8c15-6131-4914-bee8-cb7948208018"
ANG=0; EAVE=6.2; TOTAL=9.6; W=11.9; D=20.1
WALL=[0.58, 0.32, 0.26, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-110.08097428,34.50815205)
FOOTPRINTS=[{'gersId': '92ea8c15-6131-4914-bee8-cb7948208018', 'version': 2, 'outline': [[-110.0809086, 34.5082425], [-110.0810381, 34.5082434], [-110.0810399, 34.5080616], [-110.0809105, 34.5080607], [-110.0809086, 34.5082425]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c5bd439b2d855bc0f9f719170e414140b84e6dba2f855bc034b4a61e0e414140f30afac12f855bc03d2d9a2908414140cbd93ba32d855bc002710d2208414140c5bd439b2d855bc0f9f719170e414140",-110.08097428,34.50815205)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: front reoriented - main block's long eave facade faces
    # north with paired flush dormers and central porch/balcony; rear wing
    # is a separate lower N-S volume (was one long gable barn).
    s.walls(-W2,W2,2.0,D2,0,EAVE)                           # main block
    s.roof_gable(-W2,W2,2.0,D2,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(-3.0,3.0,-D2,2.0,0,5.4)                         # rear wing
    s.roof_gable(-3.0,3.0,-D2,2.0,5.4,8.4,axis='v',over=0.35)
    # symmetrical north facade: centre entry, flanking windows both floors
    s.win(F,0.5,1.3,0.2,2.9,'door')
    s.win(F,0.5,1.1,3.4,5.7,'door')  # second-story door to balcony
    for t in (0.16,0.34,0.66,0.84):
        s.win(F,t,0.95,1.0,3.0); s.win(F,t,0.95,4.0,5.8)
    # paired flush wall dormers breaking the fascia
    s.dormer(-2.9,D2,'N',5.3,w=1.3,h=1.8,depth=1.6)
    s.dormer(2.9,D2,'N',5.3,w=1.3,h=1.8,depth=1.6)
    # central north porch + balcony
    s.box(-2.3,2.3,D2,D2+1.9,0,0.35,mat='trim')
    s.box(-2.3,2.3,D2,D2+1.9,3.15,3.4,mat='trim')
    s.box(-2.45,2.45,D2-0.05,D2+2.0,5.85,6.1,mat='roof')
    for u in (-2.05,2.05): s.column(u,D2+1.65,0.35,5.85,0.15)
    s.rail(((-2.25,D2+1.8),(2.25,D2+1.8)),3.4,4.25,n=9)
    s.steps(F,0.5,w=2.2,top=0.35,n=3)
    # main-block sides and rear-wing openings on local walls
    for seg in (((W2,D2),(W2,2.0)),((-W2,2.0),(-W2,D2))):
        for t in (0.3,0.7): s.win(seg,t,0.9,1.0,2.9); s.win(seg,t,0.9,4.0,5.7)
    for seg in (((3.0,2.0),(3.0,-D2)),((-3.0,-D2),(-3.0,2.0))):
        for t in (0.25,0.55,0.85): s.win(seg,t,0.9,1.0,2.9)
    s.win(((3.0,-D2),(-3.0,-D2)),0.5,0.95,1.0,2.9)
    s.chimney(0,6.0,8.8,10.4,0.85)
    s.band(-W2,W2,2.0,D2,5.9,6.2,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.6m from nomination form, photo proportion and footprint scale; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
