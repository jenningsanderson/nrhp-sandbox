#!/usr/bin/env python3
"""Maxwell--Abreu and North (Martinez) Houses (93000253), Jct. of NM 121 and Rayado Creek Rd., NW corner, Cimarron.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF viewed (Maxwell-Abreu from NE, east facade, NW corner). Maxwell-Abreu: adobe stucco, main block 147x20.5 ft east-west with wings south at centre and east, continuous gable red asphalt shingle roof with intersecting wing gables, eight brick chimneys 22 in square, east porch full width on turned posts with scrolled brackets, porch wrapping east half of north facade on octagonal posts, three 6/6 windows east half of north facade, bay window at south end of east wing with dentils, south porch between wings. North/Martinez house about 180 ft north: three rooms east-west plus one-room north wing in L-plan, red shingle gables, tan stucco adobe, three chimneys, south principal facade porch across eastern two-thirds, 2/2 windows.
MATCH: Both contributing houses modelled. Maxwell-Abreu footprint 530.3 m2 outline (main E-W bar with south wings at centre and east) matches nomination plan exactly; North/Martinez footprint 71.4 m2 about 55 m/180 ft north matches nomination separation. Scores low (17.5/14.5) but shape+separation evidence strong. Accepted as two FOOTPRINTS.
Frame: u east at 0.5deg, v north; Maxwell-Abreu main bar v[0.8,9.3] with south wings, Martinez house centred near (-7,68.7) in this frame.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import math, sys
from pathlib import Path
REF="93000253"; NAME="Maxwell--Abreu and North (Martinez) Houses"; GERS="7c61aebf-42a1-4a40-8f54-bb81c396fac7"
ANG=0.5; EAVE=3.6; TOTAL=5.4
WALL=[0.85, 0.78, 0.66, 1]; ROOF=[0.62, 0.32, 0.26, 1]; ACCENT=[0.3, 0.25, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-104.93086568,36.36736300)
FOOTPRINTS=[
 {'gersId': '7c61aebf-42a1-4a40-8f54-bb81c396fac7', 'version': 2, 'outline': [[-104.930924, 36.3674301], [-104.9311542, 36.3674284], [-104.9311535, 36.3673663], [-104.930923, 36.367368], [-104.9309219, 36.3672727], [-104.9308505, 36.3672732], [-104.9308516, 36.3673702], [-104.9307194, 36.3673712], [-104.9307185, 36.3672902], [-104.9306228, 36.3672909], [-104.9306246, 36.3674485], [-104.9309242, 36.3674463], [-104.930924, 36.3674301]]},
 {'gersId': '2345939e-9f1b-4c11-a25b-0d4f764cac6b', 'version': 2, 'outline': [[-104.9309115, 36.3680414], [-104.930972, 36.3680419], [-104.9309733, 36.3679263], [-104.9309128, 36.3679259], [-104.9309115, 36.3680414]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000f0c34142943b5ac0738813f3072f42401d22c907983b5ac091cfd0e4072f42409483d904983b5ac08613e2db052f42400806103e943b5ac068cc24ea052f424055e87239943b5ac0589bb5ca022f4240c7bdf90d933b5ac04059e7ce022f424079db9612933b5ac0334399fc052f42402d301ae8903b5ac003bffc04062f42400fd253e4903b5ac01692825d032f42405dbaee528f3b5ac028cf6163032f424099767b5a8f3b5ac06d3b6d8d082f424085831843943b5ac0a2c4f87a082f4240f0c34142943b5ac0738813f3072f4240",-104.93086568,36.36736300)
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
    s.walls(-25.8,21.7,0.8,9.3,0,EAVE)
    s.roof_gable(-25.8,21.7,0.8,9.3,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(-5.1,1.3,-9.9,0.8,0,EAVE)
    s.roof_gable(-5.1,1.3,-9.9,0.8,EAVE,5.2,axis='v',over=0.35)
    s.walls(13.1,21.7,-8.2,0.8,0,EAVE)
    s.roof_gable(13.1,21.7,-8.2,0.8,EAVE,5.2,axis='v',over=0.35)
    s.walls(-12.0,-2.0,66.0,71.5,0,3.4)
    s.roof_gable(-12.0,-2.0,66.0,71.5,3.4,5.0,axis='u',over=0.35)
    s.walls(-12.0,-8.5,71.5,76.0,0,3.4)
    s.roof_gable(-12.0,-8.5,71.5,76.0,3.4,4.9,axis='v',over=0.3)
    # Stage 2: openings/features
    N=((-25.8,9.3),(21.7,9.3))
    row(s,N,(0.12,0.28,0.44,0.62,0.76,0.9),1.05,1.1,2.95)
    s.win(N,0.53,1.35,0.1,2.75,'door')
    E=((21.7,-8.2),(21.7,9.3))
    row(s,E,(0.22,0.78),1.05,1.1,2.95)
    s.win(E,0.5,1.4,0.1,2.8,'door')
    row(s,((13.1,-8.2),(21.7,-8.2)),(0.5,),2.0,0.85,2.95)
    row(s,((-5.1,-9.9),(1.3,-9.9)),(0.3,0.7),1.0,1.1,2.9)
    S=((-2.0,66.0),(-12.0,66.0))
    row(s,S,(0.18,0.42,0.82),0.95,1.05,2.8)
    s.win(S,0.62,1.25,0.1,2.65,'door')
    row(s,((-12.0,76.0),(-8.5,76.0)),(0.5,),0.9,1.1,2.8)
    # Stage 3: materials/refinement
    porch(s,21.7,23.6,-8.2,9.3,0.35,3.15,'E',n=7)
    porch(s,-5.0,21.7,9.3,11.1,0.35,3.15,'N',n=9)
    porch(s,1.3,13.1,-2.2,-0.6,0.3,3.0,'S',n=5)
    porch(s,-8.6,-2.2,64.4,66.0,0.3,2.95,'S',n=5)
    for u,v in ((-20,5),(-10,5),(0,5),(8,5),(17,0),(-2,-5)):
        s.chimney(u,v,4.9,6.0,0.62)
    for u,v in ((-10,68.7),(-5,68.7),(-10.2,73.7)):
        s.chimney(u,v,4.6,5.6,0.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6 m/total 5.4 m from one-story form and photos; Overture heights 2.96/2.70 m flagged as low.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
