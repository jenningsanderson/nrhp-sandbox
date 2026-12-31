#!/usr/bin/env python3
"""Hermits Rest Concession Building (74000335), Grand Canyon National Park, Grand Canyon.
Evidence: Hermits Rest: native stone and log rustic structure on canyon rim, enclosed sales room with porch/veranda extending toward rim on log posts, porch roof of limbs/timber with mud mortar, gigantic recessed stone fireplace whose back wall curves in half-dome. Text+photo viewed.
MATCH: GERS b277e011-0c15-43aa-8fff-528bd480d657 v2 score 13.3 dist 113.8m area 283.8m2 name='Hermit’s Rest' evidence=["name-sim 0.53 'Hermit’s Rest'"]. identity by exact name convergence despite 113.8m point offset; identity_held.
Frame: footprint PCA u at 75.4deg, modelled rect 15.3x15.7m (scale 0.6785190699601205 of footprint ranges), front facade at +v, openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="74000335"; NAME="Hermits Rest Concession Building"; GERS="b277e011-0c15-43aa-8fff-528bd480d657"
ANG=75.38; EAVE=3.6; TOTAL=5.6; W=15.28; D=15.72
U0=-9.05; U1=6.22; V0=-7.72; V1=8.00
WALL=[0.58, 0.5, 0.42, 1]; ROOF=[0.4, 0.32, 0.24, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-112.21111101,36.06205117)
FOOTPRINTS=[{'gersId': 'b277e011-0c15-43aa-8fff-528bd480d657', 'version': 2, 'outline': [[-112.2110735, 36.061979], [-112.2109684, 36.062086], [-112.2110508, 36.0621304], [-112.2111238, 36.0621189], [-112.2111602, 36.0620879], [-112.2111729, 36.0621004], [-112.2112484, 36.0620427], [-112.2111276, 36.0619362], [-112.2110735, 36.061979]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000058e36c3a820d5cc0f70489edee074240539f9a81800d5cc00dc51d6ff2074240dbf236db810d5cc0300b92e3f3074240101a660d830d5cc054fb1983f3074240e04d12a6830d5cc019fd0d7ff20742404bd356db830d5cc0c588e9e7f207424045550218850d5cc04fbae303f10742401c52561d830d5cc021b88086ed07424058e36c3a820d5cc0f70489edee074240",-112.21111101,36.06205117)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    def porch(a,b,side,depth,roofh,kind='shed',posts=5,deck=0.25,rail=True):
        # attached legible porch on front wall (+v): deck, posts at outer edge, roof back to wall
        pu0,pu1=U0+a*W,U0+b*W; pv0,pv1=V1-0.18,V1+depth
        s.box(pu0,pu1,pv0,pv1,deck-0.22,deck,mat='trim')
        for i in range(posts):
            u=pu0+(pu1-pu0)*(i/(posts-1) if posts>1 else 0.5)
            s.column(u,pv1-0.20,deck,roofh,0.17,mat='trim')
        if kind=='gable': s.roof_gable(pu0,pu1,pv0,pv1,roofh,roofh+1.15,axis='v',over=0.22)
        elif kind=='flat': s.box(pu0,pu1,pv0,pv1,roofh,roofh+0.18,mat='roof')
        else: s.roof_shed_v(pu0,pu1,pv0,pv1,roofh+0.55,roofh,over=0.22)
        if rail: s.rail(((pu0,pv1-0.12),(pu1,pv1-0.12)),deck,deck+0.85,n=max(5,int((pu1-pu0)/0.8)))
    def aporch(pu0,pu1,pvw,depth,roofh,kind='shed',posts=5,deck=0.25,rail=True,r=0.17):
        # porch/canopy ATTACHED to wall at pvw (roof/deck overlap wall 0.18m)
        pv0,pv1=pvw-0.18,pvw+depth
        s.box(pu0,pu1,pv0,pv1,deck-0.22,deck,mat='trim')
        for i in range(posts):
            u=pu0+(pu1-pu0)*(i/(posts-1) if posts>1 else 0.5)
            s.column(u,pv1-0.20,deck,roofh,r,mat='trim')
        if kind=='gable': s.roof_gable(pu0,pu1,pv0,pv1,roofh,roofh+1.15,axis='v',over=0.18)
        elif kind=='flat': s.box(pu0,pu1,pv0,pv1,roofh,roofh+0.16,mat='roof')
        elif kind=='none': pass
        else: s.roof_shed_v(pu0,pu1,pv0,pv1,roofh+0.5,roofh,over=0.18)
        if rail: s.rail(((pu0,pv1-0.12),(pu1,pv1-0.12)),deck,deck+0.85,n=max(5,int((pu1-pu0)/0.8)))
    def letters(text,pu0,pu1,pv,h0,h1):
        # legible block-letter sign: light board on wall + dark raised letters
        GL={'A':['.##.','#..#','####','#..#','#..#'],'B':['###.','#..#','###.','#..#','###.'],
        'C':['.###','#...','#...','#...','.###'],'D':['###.','#..#','#..#','#..#','###.'],
        'E':['####','#...','###.','#...','####'],'G':['.###','#...','#.##','#..#','.##.'],
        'H':['#..#','#..#','####','#..#','#..#'],'I':['####','.##.','.##.','.##.','####'],
        'K':['#..#','#.#.','##..','#.#.','#..#'],'L':['#...','#...','#...','#...','####'],
        'N':['#..#','##.#','#.##','#..#','#..#'],'O':['.##.','#..#','#..#','#..#','.##.'],
        'R':['###.','#..#','###.','#.#.','#..#'],'T':['####','.##.','.##.','.##.','.##.'],
        'Y':['#..#','#..#','.##.','.##.','.##.'],' ':['....']*5}
        s.box(pu0,pu1,pv-0.04,pv+0.14,h0-0.12,h1+0.12,mat='trim')
        cw=(pu1-pu0)/len(text)
        for i,ch in enumerate(text):
            for r,row in enumerate(GL[ch]):
                for c,bit in enumerate(row):
                    if bit=='#':
                        u=pu0+cw*i+cw*(c+0.5)/4; h=h1-(h1-h0)*(r+0.5)/5
                        s.box(u-cw/9,u+cw/9,pv+0.14,pv+0.23,h-(h1-h0)/11,h+(h1-h0)/11,mat='accent')
    # Stage 1 (stage-5 fix round az6-0): footprint lock + massing (explicit blocks/roofs)
    s.walls(-9.05,1.95,-7.72,8.00,0,3.6)
    s.roof_gable(-9.05,1.95,-7.72,8.00,3.6,5.6,axis='u',over=0.35)
    # Stage 2: openings/bays on modelled walls
    for t in [0.167, 0.5, 0.833]: s.win(((-9.05,8.00),(1.95,8.00)),t,0.85,0.9,2.6); s.win(((1.95,-7.72),(-9.05,-7.72)),t,0.85,0.9,2.6)
    for t in [0.167, 0.5, 0.833]: s.win(((-9.05,-7.72),(-9.05,8.00)),t,0.8,0.9,2.6); s.win(((1.95,8.00),(1.95,-7.72)),t,0.8,0.9,2.6)
    s.win(F,0.5,1.25,0.05,2.45,'door')
    # Stage 3: materials/refinement + defining features
    aporch(-8.7,1.7,8.00,3.2,3.25,'shed',posts=6,rail=False,r=0.2)  # rim porch attached, within wall width, log posts
    s.cyl(-1.0,8.0,2.45,0,4.35,mat='trim',seg=18); s.cone(-1.0,8.0,2.7,4.35,5.65,mat='wall',seg=18)  # gigantic half-dome fireplace protruding from front wall
    s.win(((-3.45,10.42),(1.45,10.42)),0.5,2.3,0.15,3.25,'arch')  # fireplace opening
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.6m from nomination stories/dimensions + photo proportion; Overture height None noted not adopted blindly.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
