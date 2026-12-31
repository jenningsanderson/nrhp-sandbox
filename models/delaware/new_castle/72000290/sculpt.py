#!/usr/bin/env python3
"""Hale-Byrnes House (Corner of DE 7 and 4, Stanton).
Evidence: NPS Text Sec.7 + Photos viewed (exterior from northwest; rest interiors). Five-bay brick house built upon stone, two stories with attic on road side, basement fully exposed on creek side; built in two sections (south dated 1750, north later), Georgian brickwork, belt course and water table, roof renewed as original, triangular chimney in south section, large brick fireplace in north section. Photo NW: brick gable end with end chimney and small attic window, stone foundation, five-bay long facade with tall sash and doors. MATCH: Top candidate chosen: exact name 'Hale-Byrnes House', score 42.1, dist 22.9 m, area 144.3 m2, clean 8.8 x 16.2 m rectangle (frame 18.8 deg). Road/west facade is u=-4.4, creek/east u=+4.4. Anchor unverified.
Frame u at 18.8 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. No Mapillary used; NPS photos sufficient."""
import math, sys
from pathlib import Path
REF="72000290"; NAME="Hale-Byrnes House"; GERS="b328ddaf-da28-40a4-99eb-762b94883336"
ANG=18.8; EAVE=6.0; TOTAL=9.6
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.34, 0.33, 0.34, 1]; ACCENT=[0.16, 0.2, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-75.650500525, 39.70131335)
FOOTPRINTS=[
 {'gersId': 'b328ddaf-da28-40a4-99eb-762b94883336', 'version': 2, 'outline': [[-75.6504821, 39.7013953], [-75.6505798, 39.7013699], [-75.6505189, 39.7012314], [-75.6504213, 39.7012568], [-75.6504821, 39.7013953]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000008a88ac7fa1e952c0b8883952c7d943400c1c7519a3e952c00c73277dc6d94340833b061aa2e952c0d2f654f3c1d94340cc07a980a0e952c07f0c67c8c2d943408a88ac7fa1e952c0b8883952c7d94340",-75.650500525,39.70131335)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-4.55,4.55,-8.25,8.25,-0.9,0.45,mat='roof')  # stone foundation, exposed creek side
    s.walls(-4.4,4.4,-8.1,8.1,0,6.0)
    s.roof_gable(-4.4,4.4,-8.1,8.1,6.0,9.2,axis="v",over=0.4)
def openings(s):
    W=lambda seg,ts,w,h0,h1,k="rect": [s.win(seg,t,w,h0,h1,k) for t in ts]
    W(((-4.4,-8.1),(-4.4,8.1)),[0.14,0.32,0.68,0.86],0.95,1.0,2.8)  # west road facade ground
    W(((-4.4,-8.1),(-4.4,8.1)),[0.5],1.1,0.1,2.85,"door")
    W(((-4.4,-8.1),(-4.4,8.1)),[0.14,0.32,0.5,0.68,0.86],0.95,3.9,5.7)  # five-bay upper
    W(((4.4,8.1),(4.4,-8.1)),[0.16,0.38,0.62,0.84],0.95,1.0,2.8)
    W(((4.4,8.1),(4.4,-8.1)),[0.16,0.38,0.62,0.84],0.95,3.9,5.7)
    W(((4.4,8.1),(4.4,-8.1)),[0.5],1.05,3.2,5.4,"door")  # upper creek-side door (former landing)
    W(((4.4,8.1),(4.4,-8.1)),[0.3,0.7],0.8,-0.7,0.3)  # exposed basement
    W(((-4.4,8.1),(4.4,8.1)),[0.5],0.65,6.7,7.7); W(((4.4,-8.1),(-4.4,-8.1)),[0.5],0.65,6.7,7.7)  # attic gable
def refine(s):
    s.band(-4.4,4.4,-8.1,8.1,0.45,0.72,mat='trim',off=0.1)  # water table
    s.band(-4.4,4.4,-8.1,8.1,3.25,3.5,mat='trim',off=0.08)  # belt course
    s.band(-4.4,4.4,-8.1,8.1,5.75,6.0,mat='trim',off=0.09)
    s.chimney(0,7.5,6.0,10.0,w=1.15); s.chimney(0,-7.5,6.0,10.0,w=1.15)
    s.steps(((-4.4,-8.1),(-4.4,8.1)),0.5,w=1.8,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0 m, ridge 9.6 m incl. end chimneys to 10.0 (two stories + attic; Overture height 4.66 m too low, not used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
