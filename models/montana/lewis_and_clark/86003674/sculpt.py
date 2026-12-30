#!/usr/bin/env python3
"""Bespoke HELD rebuild: Lincoln Community Hall 86003674. Index heldReason polygon cannot contain octagon+vestibule+rear addition; group/judge: 1918 octagonal log hall, 8-sided conical roof, 24ft sides each horizontal sliding window, dull red logs, south gabled vestibule double doors white frame (judge), 1920 rear log addition, east clapboard wing, west shed; shrinking octagon to fit polygon would contradict nomination."""
import argparse, json, math, sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import polygon_walls, polygon_cap, rect_pts, onion_dome, ModelSpec, cli_main
import footprints
FOOTPRINTS=[
 {'gersId':'291c1ad8-7d09-45c3-938e-b463e33a389c','version':2,
  'outline':[[-112.6833345,46.9554931],[-112.6835436,46.9554967],[-112.6835436,46.955396],[-112.6836053,46.9553466],[-112.6836053,46.9552734],[-112.6835275,46.9552239],[-112.6834363,46.9552203],[-112.6833451,46.9552606],[-112.6833345,46.9554931]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from manual_lib import Builder, P
# Footprint cache lives in sibling repo (restructured .cache-nrhp-match has no
# overture-montana.json); point manual_lib.ROOT there only for footprint().
ml.ROOT=Path.home()/"workspace/helena-procedural-buildings"
import build_nrhp_models as bm

REF="86003674"; NAME="Lincoln Community Hall"; GERS=None; HELD=True
WALL=[0.45, 0.25, 0.18, 1]; ROOF=[0.32, 0.28, 0.24, 1]; ACCENT=[0.15, 0.19, 0.22, 1]; TEXTURE="clapboard"
EAVE=4.2; TOTAL=11.3; NOTE="Held evidence-form: octagon 24ft sides, conical apex 11.3 estimated; candidate polygon cannot contain form."

walls, cap, onion = polygon_walls, polygon_cap, onion_dome


import math as _m
_R=7.315/(2*_m.sin(_m.pi/8))  # 24ft side -> circumradius 9.56, flats 17.66
PTS=[[_R*_m.cos(_m.pi/8+i*_m.pi/4),_R*_m.sin(_m.pi/8+i*_m.pi/4)] for i in range(8)]
def stage1(B):
    walls(B,PTS,4.2)
    for i in range(8):                                      # 8-sided conical roof
        B.g.triangle("roof",P(PTS[i],4.2),P(PTS[(i+1)%8],4.2),P([0,0],11.3))
    B.box("wall",-2.1,2.1,-11.6,-8.55,0,3.2)               # south vestibule
    B.gable(-2.1,2.1,-11.6,-8.55,3.2,4.7,axis="y",over=0.2)
    B.box("wall",-4.6,4.6,8.55,13.4,0,3.6)                 # 1920 rear (north) log addition
    B.gable(-4.6,4.6,8.55,13.4,3.6,5.4,axis="x")
    B.box("trim",8.55,13.6,-3.4,3.4,0,3.5)                 # east clapboard wing (pale)
    B.gable(8.55,13.6,-3.4,3.4,3.5,5.2,axis="x")
    B.box("wall",-12.6,-8.55,-2.6,2.6,0,2.9)               # west shed
    B.box("roof",-12.85,-8.4,-2.85,2.85,2.9,3.25)
def stage2(B):
    for i in range(8):                                      # horizontal sliding window/facet
        a,b=PTS[i],PTS[(i+1)%8]
        if i==5: continue                                   # south facet behind vestibule
        B.rect(a,b,0.5,3.4,1.75,3.15,mullions=2)
    S=[[-2.1,-11.6],[2.1,-11.6]]
    B.door(S[0],S[1],0.5,w=1.8,h0=0.15,h1=2.85,double=True,transom=False)
    B.steps(S[0],S[1],0.5,w=2.6,top=0.3,n=2)
    E=[[13.6,-3.4],[13.6,3.4]]
    for t in (0.3,0.7): B.rect(E[0],E[1],t,1.0,1.2,2.9)
    NA=[[4.6,13.4],[-4.6,13.4]]
    for t in (0.28,0.72): B.rect(NA[0],NA[1],t,1.0,1.2,3.0)
def stage3(B):
    # log courses on octagon facets + white vestibule door frame (judge fix)
    for i in range(8):
        a,b=PTS[i],PTS[(i+1)%8]
        for h in (0.9,1.6,3.55): B.strip(a,b,h,h+0.13,"trim",0.045)
    S=[[-2.1,-11.6],[2.1,-11.6]]
    B.strip(S[0],S[1],2.95,3.18,"trim",0.09)
    for t in (0.18,0.82): B.poly(S[0],S[1],t,0.24,[(-.5,0.1),(.5,0.1),(.5,3.0),(-.5,3.0)],"trim",0.10)
    B.g.cylinder("trim",[0,11.3,0],0.10,0.85,segments=8)    # apex finial
    B.chimney(0,11.0,4.6,6.4,w=0.7)


def stage4(B):
    # JUDGE FIX (held form): east clapboard wing read as blank pale block;
    # add clapboard courses and vestibule gable trim. Siting unchanged.
    E=[[13.6,-3.4],[13.6,3.4]]
    for h in (0.8,1.5,2.2,3.15): B.strip(E[0],E[1],h,h+0.12,"accent",0.06)
    for t in (0.3,0.7): B.rect(E[0],E[1],t,1.0,1.2,2.9)
    B.strip([-2.1,-11.6],[2.1,-11.6],3.05,3.30,"trim",0.12)


# ===== STAGE 6: REMATCH to true hall at 404 Main St =====
# Former candidate de7c1e34 is at 220 Main St (Hap's Hideaway places) --
# wrong building, ~295 m west. True hall: 404 Main Street, place point
# (-112.683460,46.955157), address point 404 Main inside GERS
# 291c1ad8-7d09-45c3-938e-b463e33a389c named "Lincoln Community Center"
# (OSM w259087773, latest Overture 2026-12-16.0, 515 m2, bbox 21.1x30.9 m,
# centroid -112.683459,46.955358). Polygon south part IS the octagon
# (west/east flats x=-11/+9.5 rel place point, diagonal facets, south flat
# flattened by vestibule); north rectangle is rear addition + east wing
# merged. Polygon flats ~19.8 m vs nomination 24 ft sides (17.7 m flats):
# polygon taken as size truth (eaves/merge), discrepancy labelled.
GERS="291c1ad8-7d09-45c3-938e-b463e33a389c"
ANCHOR_LON=-112.683459; ANCHOR_LAT=46.955358
STAGE=6
def stage6(B):
    # local frame rel footprint centroid; octagon centre (-1.1,-5.3)
    cx,cy,ap=-1.1,-5.3,9.9
    R=ap/math.cos(math.pi/8)
    octp=[[cx+R*math.cos(math.pi/8+i*math.pi/4),cy+R*math.sin(math.pi/8+i*math.pi/4)] for i in range(8)]
    walls(B,octp,3.7)
    ov=1.01 if STAGE>=7 else 1.04  # stage7: eave no longer crushes vestibule
    for i in range(8):  # 8-sided conical roof, eave overhang
        a=[cx+(octp[i][0]-cx)*ov,cy+(octp[i][1]-cy)*ov]
        b=[cx+(octp[(i+1)%8][0]-cx)*ov,cy+(octp[(i+1)%8][1]-cy)*ov]
        B.g.triangle("roof",P(a,3.7),P(b,3.7),P([cx,cy],10.6))
    # south vestibule inside polygon south flat; stage7 widened/raised,
    # front recessed so steps stay inside polygon, clear of conical eave
    vx0,vx1,vy0,vy1=(-4.4,2.2,-14.5,-12.0) if STAGE>=8 else ((-3.8,1.6,-14.5,-12.2) if STAGE>=7 else (-3.3,1.1,-15.2,-12.4))
    vh=3.7 if STAGE>=8 else (3.4 if STAGE>=7 else 3.1)
    B.box("wall",vx0,vx1,vy0,vy1,0,vh)
    B.gable(vx0,vx1,vy0,vy1,vh,5.5 if STAGE>=8 else (5.0 if STAGE>=7 else 4.5),axis="y",over=0.18)
    S=[[vx0,vy0],[vx1,vy0]]
    B.door(S[0],S[1],0.5,w=1.8,h0=0.15,h1=2.85,double=True,transom=False)
    B.steps(S[0],S[1],0.5,w=2.6,top=0.3,n=2)
    B.strip(S[0],S[1],2.95,3.2,"trim",0.10)                 # white door frame
    # rear (north) log addition + east clapboard wing, in north rectangle
    B.box("wall",-6.4,3.4,3.9,15.3,0,3.5)
    B.gable(-6.4,3.4,3.9,15.3,3.5,5.6,axis="y",over=0.2)
    B.box("trim",3.4,9.5,3.9,14.9,0,3.4)                    # east wing pale clapboard
    B.gable(3.4,9.5,3.9,14.9,3.4,5.2,axis="y",over=0.2)
    # sliding window per facet except south (vestibule) and north (addition)
    for i in range(8):
        a,b=octp[i],octp[(i+1)%8]
        mx,my=(a[0]+b[0])/2-cx,(a[1]+b[1])/2-cy
        if my<-ap*0.9 or my>ap*0.9: continue
        B.rect(a,b,0.5,3.2,1.7,3.0,mullions=2)
    # log courses
    for i in range(8):
        for h in (0.8,1.5,3.3): B.strip(octp[i],octp[(i+1)%8],h,h+0.13,"accent",0.045)
    # addition/wing windows + clapboard courses east
    for t in (0.3,0.7): B.rect([3.4,15.3],[-6.4,15.3],t,1.0,1.2,2.8)
    E=[[9.5,3.9],[9.5,14.9]]
    for t in (0.3,0.7): B.rect(E[0],E[1],t,1.0,1.2,2.8)
    if STAGE>=7:
        # differentiate: rear addition = dull-red log (courses N+E faces),
        # east wing = pale clapboard (dense courses + corner boards)
        for h in (0.8,1.5,2.2,2.9):
            B.strip([3.4,15.3],[-6.4,15.3],h,h+0.13,"accent",0.05)
            B.strip([3.4,3.9],[3.4,15.3],h,h+0.13,"accent",0.05)
        for h in (0.55,1.0,1.45,1.9,2.35,2.8,3.2):
            B.strip(E[0],E[1],h,h+0.10,"accent",0.06)
            B.strip([9.5,14.9],[3.4,14.9],h,h+0.10,"accent",0.06)
        for x,y in ((9.5,3.9),(9.5,14.9)):
            B.box("trim",x-0.12,x+0.12,y-0.12,y+0.12,0,3.4)
        # facet window head/sill trim so sliding windows read
        for i in range(8):
            a,b=octp[i],octp[(i+1)%8]
            mx,my=(a[0]+b[0])/2-cx,(a[1]+b[1])/2-cy
            if my<-ap*0.9 or my>ap*0.9: continue
            B.strip(a,b,3.0,3.18,"trim",0.07); B.strip(a,b,1.52,1.7,"trim",0.07)
    else:
        for h in (0.8,1.5,2.2,3.05): B.strip(E[0],E[1],h,h+0.12,"accent",0.06)
    B.g.cylinder("trim",[cx,10.6,-cy],0.10,0.8,segments=8)  # apex finial
    B.chimney(0.0,10.5,4.4,6.3,w=0.7)
    if STAGE>=8:
        # vestibule read: white frame posts, pediment band, wider double door
        for x in (vx0+0.15,vx1-0.15): B.box("trim",x-0.14,x+0.14,vy0-0.10,vy0+0.16,0,3.7)
        B.strip(S[0],S[1],3.35,3.68,"trim",0.12)
        B.door(S[0],S[1],0.5,w=2.1,h0=0.15,h1=3.05,double=True,transom=True)
        # clean rear/wing roofs: one roof-mat gable skin over patchy triangles
        B.gable(-6.4,3.4,3.9,15.3,3.52,5.62,axis="y",over=0.30,gable_mat="roof")
        B.gable(3.4,9.5,3.9,14.9,3.42,5.22,axis="y",over=0.28,gable_mat="roof")
        B.box("trim",-1.65,-1.35,3.8,15.45,5.55,5.75)  # rear ridge cap
        B.box("trim",6.3,6.6,3.8,15.05,5.15,5.35)      # wing ridge cap
        # decomposition junction: north rectangle meets octagon at y=3.9
        B.box("trim",-6.4,9.5,3.78,4.02,0,3.5)
        # facet windows: vertical mullions + deeper sills at scale
        for i in range(8):
            a,b=octp[i],octp[(i+1)%8]
            mx,my=(a[0]+b[0])/2-cx,(a[1]+b[1])/2-cy
            if my<-ap*0.9 or my>ap*0.9: continue
            B.strip(a,b,1.38,1.56,"trim",0.10)
            for t in (0.38,0.62):
                px,py=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t
                B.box("trim",px-0.07,px+0.07,py-0.07,py+0.07,1.7,3.0)

def build(stage):
    global STAGE; STAGE=stage
    B=Builder(PTS)
    if stage>=6: stage6(B)
    else:
        stage1(B)
        if stage>=2: stage2(B)
        if stage>=3: stage3(B)
        if stage>=4: stage4(B)
    return B

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, NOTE, photo_credit='NRHP nomination Photos PDF')
def main():
    cli_main(SPEC, build, Path(__file__).parent, wall_color_from_stage=7,
             extras_factory=lambda stage: {"held":HELD,"stage":stage,"sculptOriginLocal":[0,0],"overtureBuildingId":GERS,"overtureRelease":"2026-12-16.0","sculptOriginLonLat":[-112.683459,46.955358],"stage6":'rematch 291c1ad8 Lincoln Community Center at 404 Main; former de7c1e34 is 220 Main wrong building; octagon in polygon south, addition/east wing north rectangle; held pending judge',"stage7":'dull-red log wall baseColorFactor; east pale-clapboard wing differentiated from rear log addition; south vestibule widened/raised/recessed clear of conical eave, steps in polygon; facet window trim; held pending judge',"stage8":'south vestibule widened/raised (x[-4.4,2.2], eave 3.7/gable 5.5) white frame posts+pediment band+wider double door clear of conical eave; rear/wing roofs re-skinned single roof-mat gable + ridge caps (patchy triangles covered); y=3.9 junction band decomposes octagon vs north rectangle; facet mullions/sills; two-panel iteration-8; held pending judge',"footprintDecomposition":{"octagon":"centre (-1.1,-5.3) apothem 9.9 polygon south","vestibule":"south flat inside polygon","rearLogAddition":"x[-6.4,3.4] y[3.9,15.3]","eastClapboardWing":"x[3.4,9.5] y[3.9,14.9]"},"inference":'manual bespoke sculpt; no photo textures',
        "method":"manual bespoke sculpt.py (tranche E rebuild); manual_lib primitives; no generic generator, no photo textures"},
             held=HELD, set_bm_root=True, final_stage=7)
if __name__=="__main__": main()
