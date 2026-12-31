#!/usr/bin/env python3
"""San Jose Church (92001817), 317 Josephine St., La Mesa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF viewed (facade/tower, distant views). 1868-77 small cruciform adobe church, light brown stucco, pitched metal roof over original flat roof, curvilinear gable main facade facing southeast, square bell tower on west side of facade with open-arched belfry, round dome and cross (reconstructed 1992), arched brick-faced openings, double entrance doors with choir window above, three long arched windows each nave side, transept walls blank with triangular gables, sacristy/rear additions; nave about 90x21x19 ft, transept 36.5 ft wide.
MATCH: Score 57.9, dist 1.4 m, name-sim 0.77 'San Jose Catholic Church', 349.2 m2, long axis NW-SE facing southeast as nomination. Accepted.
Frame: u SE at -58deg along nave (facade u=25.6, rear u=-11.0), v NE; transept u[-7.0,-0.3] v[-6.8,6.8], bell tower southwest side of facade.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import math, sys
from pathlib import Path
REF="92001817"; NAME="San Jose Church"; GERS="7ccdda12-6cfd-4da9-8116-dffc3cb6382f"
ANG=-58.0; EAVE=6.2; TOTAL=10.8
WALL=[0.82, 0.72, 0.6, 1]; ROOF=[0.55, 0.53, 0.5, 1]; ACCENT=[0.6, 0.38, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-106.70503113,32.12319351)
FOOTPRINTS=[
 {'gersId': '7ccdda12-6cfd-4da9-8116-dffc3cb6382f', 'version': 2, 'outline': [[-106.7051047, 32.1232284], [-106.7051317, 32.1232142], [-106.7050949, 32.123164], [-106.7050733, 32.1231753], [-106.7049276, 32.1229761], [-106.7048453, 32.1230193], [-106.704991, 32.1232185], [-106.7049715, 32.1232287], [-106.7050083, 32.123279], [-106.7050373, 32.1232637], [-106.7050603, 32.1232951], [-106.7051277, 32.1232598], [-106.7051047, 32.1232284]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000061b0766f20ad5ac01ef8bdf2c50f4040ddb7b5e020ad5ac08fb39f7bc50f4040e4045c4620ad5ac0b40584d6c30f40401932c3eb1fad5ac066964e35c40f40400f03a7881dad5ac046d84baebd0f4040510f762f1cad5ac06f23af18bf0f40405c3e92921ead5ac08fe1b19fc50f40402c47c8401ead5ac0dc3642f5c50f404026fa21db1ead5ac04ca4349bc70f4040737dc4541fad5ac05924dc1ac70f40404f8d3cb51fad5ac0e7204322c80f40403dc0eecf20ad5ac0acf424fac60f404061b0766f20ad5ac01ef8bdf2c50f4040",-106.70503113,32.12319351)
T,_th=uv_transform(ANG)
def flat(s,u0,u1,v0,v1,h,mat="wall",cap="roof",h0=0.0):
    s.walls(u0,u1,v0,v1,h0,h,mat=mat)
    s.box(u0-0.12,u1+0.12,v0-0.12,v1+0.12,h-0.16,h,mat=cap)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def porch(s,u0,u1,v0,v1,deck,roofh,edge,n=5):
    s.box(u0,u1,v0,v1,0,deck,mat="trim")
    s.box(u0-0.18,u1+0.18,v0-0.18,v1+0.18,roofh,roofh+0.16,mat="roof")
    for i in range(n):
        t=0.05+0.9*(i/(n-1) if n>1 else 0.5)
        if edge=="S": s.column(u0+(u1-u0)*t,v0+0.15,deck,roofh,0.1)
        elif edge=="N": s.column(u0+(u1-u0)*t,v1-0.15,deck,roofh,0.1)
        elif edge=="W": s.column(u0+0.15,v0+(v1-v0)*t,deck,roofh,0.1)
        else: s.column(u1-0.15,v0+(v1-v0)*t,deck,roofh,0.1)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-0.4,25.6,-4.4,4.7,0,EAVE)
    s.roof_gable(-0.4,25.6,-4.4,4.7,EAVE,8.2,axis='u',over=0.35)
    s.walls(-7.0,-0.3,-6.8,6.8,0,5.8)
    s.roof_gable(-7.0,-0.3,-6.8,6.8,5.8,7.4,axis='v',over=0.3)
    flat(s,-11.0,-6.9,-3.8,3.6,4.8)
    s.walls(22.0,25.6,-7.6,-4.4,0,9.2)
    s.cone(23.8,-6.0,2.05,9.2,10.8,mat='roof',seg=12)
    # Stage 2: openings/features
    F=((25.6,-4.4),(25.6,4.7))
    s.win(F,0.5,1.9,0.1,3.4,'arch')
    s.win(F,0.5,1.0,4.1,5.7,'arch')
    row(s,((-0.4,4.7),(25.6,4.7)),(0.22,0.5,0.78),1.05,1.6,5.0,'arch')
    row(s,((25.6,-4.4),(-0.4,-4.4)),(0.22,0.5,0.78),1.05,1.6,5.0,'arch')
    s.win(((25.6,-7.6),(25.6,-4.4)),0.5,1.05,6.9,8.8,'arch')
    s.win(((22.0,-7.6),(25.6,-7.6)),0.5,1.05,6.9,8.8,'arch')
    # Stage 3: materials/refinement
    s.box(25.45,25.8,-3.4,3.7,6.2,7.0,mat='wall')
    s.box(25.45,25.8,-1.9,2.2,7.0,7.85,mat='wall')
    s.column(23.8,-6.0,10.8,11.9,0.055,mat='accent')
    s.box(23.42,24.18,-6.08,-5.92,11.35,11.5,mat='accent')
    s.band(-0.4,25.6,-4.4,4.7,5.85,6.2,mat='accent',off=0.07)
    s.steps(((25.6,-4.4),(25.6,4.7)),0.5,w=3.0,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2 m (19 ft nave height), ridge 8.2 m, total 10.8 m at tower dome/cross; Overture height 3.83 m rejected as ML underestimate.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
