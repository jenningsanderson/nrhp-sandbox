#!/usr/bin/env python3
"""Riverside Inn (79000770), 112 Portneuf Ave., Lava Hot Springs, Idaho.
Evidence read/viewed: 1914 three-story red-brick Colonial Revival inn on Portneuf River, symmetrical facade, dentils + paired sheet-metal modillions under flared eaves, flat-arched windows, outset brick quoins, monumental outset pedimented two-tiered portico, open porch below overlooks river approached steps east, pairs square+Doric columns, low wooden balustrade rectilinear. Exterior photo: long hip-roof block, regular sash, portico end, sign on roof (lettering not modelled).
MATCH: Chosen b58d3702 v2 score90 point-in-footprint area462m2 18.8x24.6m. Rejected cfb71a82 neighbor 31m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 1.7deg, W=18.8m D=24.6m center offset CU=0 CV=0. Long facade -u? Model front = -v short? Footprint depth v 24.6 long axis N-S; river facade taken as -u long face, portico center -u. Windows regular documented symmetry, not invented grid beyond 3 floors.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000770"; NAME='Riverside Inn'; GERS="b58d3702-0036-4f3c-87f1-8063d57dc859"
ANG=1.7; EAVE=10.6; TOTAL=13.2; W=18.8; D=24.6; CU=0; CV=0
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.88, 0.82, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-112.008600050,42.619818225)
FOOTPRINTS=[
 {'gersId': 'b58d3702-0036-4f3c-87f1-8063d57dc859', 'version': 2, 'outline': [[-112.0084895, 42.6199317], [-112.0087194, 42.6199267], [-112.0087106, 42.6197048], [-112.0084807, 42.6197097], [-112.0084895, 42.6199317]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000000378b178b005cc079a004ec594f4540cf75d0db8e005cc0673513c2594f45403a88e7b68e005cc04d96a47c524f45406c49a2f28a005cc0ca41bfa5524f454000378b178b005cc079a004ec594f4540",-112.008600050,42.619818225)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_hip(u0,u1,v0,v1,EAVE,TOTAL,4.2,over=0.65)
    for fl in range(3):
     h0=1.4+fl*3.2
     for i in range(7): s.win(FW,(i+0.5)/7,1.1,h0,h0+1.95,'arch')
     for i in range(5): s.win(FE,(i+0.5)/5,1.1,h0,h0+1.95,'arch')
    s.win(FW,0.5,1.7,0.3,3.1,'door')
    for t in (0.25,0.5,0.75): s.win(FS,t,1.1,4.6,6.55,'arch'); s.win(FS,t,1.1,7.8,9.75,'arch')
    s.roof_shed_u(u0-2.6,u0,CV-4.6,CV+4.6,4.15,4.45,over=0.15)
    s.roof_shed_u(u0-2.6,u0,CV-4.6,CV+4.6,7.55,7.85,over=0.15)
    for vv in (CV-4.2,CV-1.5,CV+1.5,CV+4.2):
     s.box(u0-2.75,u0-2.3,vv-0.22,vv+0.22,0.5,4.2,mat='trim'); s.column(u0-2.05,vv,0.5,4.2,0.11)
     s.column(u0-2.45,vv,4.45,7.6,0.11)
    s.pyramid(u0-1.3,CV,1.55,4.9,7.85,9.35,mat='roof')
    s.rail(((u0-2.55,CV-4.55),(u0-2.55,CV+4.55)),0.55,1.45,n=14)
    s.band(u0,u1,v0,v1,EAVE-0.55,EAVE-0.05,mat='trim',off=0.14)
    s.brackets(FW,EAVE-0.6,n=16)
    for uu,vv in ((u0,v0),(u0,v1),(u1,v0),(u1,v1)): s.box(uu-0.3,uu+0.3,vv-0.3,vv+0.3,0,EAVE,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.6m/total 13.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
