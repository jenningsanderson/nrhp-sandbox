#!/usr/bin/env python3
"""Riordan Estate (79000416), 2 Kinlichi Knoll, Flagstaff.
Evidence: Riordan Estate/Mansion: twin two-story wings angled from central core, log first floor, shingle/plank second, stone foundations and massive stone porch columns/arches, steep gabled roofs, stone chimneys, varied windows. Text+photo viewed; gate house not modelled.
MATCH: GERS 7d43d1cb-f6c6-4cbe-b88e-c77b390119d7 v2 score 78.8 dist 6.7m area 931.3m2 name='Riordan Mansion' evidence=['dist 6.7m', 'polygon-overlap 1.00 of footprint', "name-sim 0.62 'Riordan Mansion'"]. complex: 2 contributing buildings; mansion modelled, gate house excluded.
Frame: footprint PCA u at 5.3deg, modelled rect 44.8x19.1m (scale 0.6991239531634822 of footprint ranges), front facade at +v, openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79000416"; NAME="Riordan Estate"; GERS="7d43d1cb-f6c6-4cbe-b88e-c77b390119d7"
ANG=5.32; EAVE=6.4; TOTAL=11.6; W=44.84; D=19.14
U0=-23.70; U1=21.13; V0=-7.25; V1=11.89
WALL=[0.34, 0.24, 0.17, 1]; ROOF=[0.3, 0.26, 0.22, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.65960723,35.18731671)
FOOTPRINTS=[{'gersId': '7d43d1cb-f6c6-4cbe-b88e-c77b390119d7', 'version': 2, 'outline': [[-111.6593605, 35.1872599], [-111.6592784, 35.1874136], [-111.6594474, 35.1874744], [-111.6594849, 35.1874044], [-111.6595621, 35.1873871], [-111.6595642, 35.1874022], [-111.6597148, 35.1873898], [-111.6597132, 35.1873747], [-111.6597534, 35.1873713], [-111.6598174, 35.1874446], [-111.6599791, 35.1873495], [-111.6598524, 35.1872046], [-111.6598086, 35.1872306], [-111.6597819, 35.1872], [-111.6597103, 35.1872421], [-111.6597382, 35.1872744], [-111.6597087, 35.1872919], [-111.6596467, 35.1872966], [-111.6596435, 35.1872694], [-111.6595786, 35.1872745], [-111.6595817, 35.1873002], [-111.6595047, 35.1873066], [-111.6594675, 35.1872931], [-111.6594731, 35.1872825], [-111.6594357, 35.1872693], [-111.6594278, 35.1872841], [-111.6593605, 35.1872599]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001b0000008df161f632ea5bc0162de521f897414064bd079e31ea5bc0ae69392bfd974140aa1bde6234ea5bc02a6b4029ff9741402c6d270035ea5bc031900cdefc974140974bf44336ea5bc09d18ed4cfc9741403227c34c36ea5bc0671998cbfc974140fbab6cc438ea5bc04f4d9363fc97414054afb6bd38ea5bc0854ce8e4fb974140301b536639ea5bc0c1da62c8fb9741403b95c2723aea5bc0e967452ffe974140c9a2fa183dea5bc003b68311fb974140fa8b8f053bea5bc094540152f6974140a7a7d94d3aea5bc0bde71b2cf797414089bfdcdd39ea5bc0d5e76a2bf697414066d58cb138ea5bc099f7938cf7974140013b922639ea5bc063b0879bf8974140bfd8d6aa38ea5bc021a7542ef997414084dacaa637ea5bc075d3c155f997414037e15e9937ea5bc051459671f89741400e09298936ea5bc0f86f5e9cf897414091a2299636ea5bc063c4f473f9974140bb83335335ea5bc098a9a4a9f997414098512cb734ea5bc01ba26538f9974140df45a9ce34ea5bc07b4e7adff89741402754cb3134ea5bc0bc85bf70f8974140b0c4a81034ea5bc0c847e6ecf89741408df161f632ea5bc0162de521f8974140",-111.65960723,35.18731671)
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
    s.walls(-23.70,-4.87,-5.72,10.36,0,6.4)
    s.roof_gable(-23.70,-4.87,-5.72,10.36,6.4,11.6,axis='v',over=0.35)  # steep gable
    s.walls(2.30,21.13,-5.72,10.36,0,6.4)
    s.roof_gable(2.30,21.13,-5.72,10.36,6.4,11.6,axis='v',over=0.35)  # steep gable
    s.walls(-5.77,3.20,-1.51,6.15,0,3.6)
    s.roof_gable(-5.77,3.20,-1.51,6.15,3.6,5.4,axis='u',over=0.35)
    # Stage 2: openings/bays on modelled walls
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((-23.70,10.36),(-4.87,10.36)),t,0.85,0.9,2.9); s.win(((-4.87,-5.72),(-23.70,-5.72)),t,0.85,0.9,2.9)
    for t in [0.167, 0.5, 0.833]: s.win(((-23.70,-5.72),(-23.70,10.36)),t,0.8,0.9,2.9); s.win(((-4.87,10.36),(-4.87,-5.72)),t,0.8,0.9,2.9)
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((-23.70,10.36),(-4.87,10.36)),t,0.85,4.0,5.9); s.win(((-4.87,-5.72),(-23.70,-5.72)),t,0.85,4.0,5.9)
    for t in [0.167, 0.5, 0.833]: s.win(((-23.70,-5.72),(-23.70,10.36)),t,0.8,4.0,5.9); s.win(((-4.87,10.36),(-4.87,-5.72)),t,0.8,4.0,5.9)
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((2.30,10.36),(21.13,10.36)),t,0.85,0.9,2.9); s.win(((21.13,-5.72),(2.30,-5.72)),t,0.85,0.9,2.9)
    for t in [0.167, 0.5, 0.833]: s.win(((2.30,-5.72),(2.30,10.36)),t,0.8,0.9,2.9); s.win(((21.13,10.36),(21.13,-5.72)),t,0.8,0.9,2.9)
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((2.30,10.36),(21.13,10.36)),t,0.85,4.0,5.9); s.win(((21.13,-5.72),(2.30,-5.72)),t,0.85,4.0,5.9)
    for t in [0.167, 0.5, 0.833]: s.win(((2.30,-5.72),(2.30,10.36)),t,0.8,4.0,5.9); s.win(((21.13,10.36),(21.13,-5.72)),t,0.8,4.0,5.9)
    for t in [0.25, 0.75]: s.win(((-5.77,6.15),(3.20,6.15)),t,0.85,0.9,2.9); s.win(((3.20,-1.51),(-5.77,-1.51)),t,0.85,0.9,2.9)
    for t in [0.25, 0.75]: s.win(((-5.77,-1.51),(-5.77,6.15)),t,0.8,0.9,2.9); s.win(((3.20,6.15),(3.20,-1.51)),t,0.8,0.9,2.9)
    s.win(F,0.5,1.25,0.05,2.45,'door')
    # Stage 3: materials/refinement + defining features
    aporch(-23.2,-5.4,10.36,2.5,3.35,'shed',posts=5,rail=False,r=0.16); aporch(2.8,20.6,10.36,2.5,3.35,'shed',posts=5,rail=False,r=0.16)  # porches attached to wing fronts
    for pu0,pu1 in ((-23.2,-5.4),(2.8,20.6)):
        for i in range(5):
            u=pu0+(pu1-pu0)*i/4; s.box(u-0.48,u+0.48,12.15,12.86,0,3.35,mat='trim')  # massive stone porch columns
        for i in range(4): s.win(((pu0,12.5),(pu1,12.5)),(i+0.5)/4,2.5,0.25,3.05,'arch')  # stone porch arches between columns
    s.chimney(-14.3,2.32,10.2,12.6,1.05,mat='trim'); s.chimney(11.7,2.32,10.2,12.6,1.05,mat='trim')
    s.band(-23.70,-4.87,-5.72,10.36,0,0.95,mat='trim',off=0.06); s.band(2.30,21.13,-5.72,10.36,0,0.95,mat='trim',off=0.06)  # stone foundations on wings
    s.band(-23.70,-4.87,-5.72,10.36,3.25,3.5,mat='trim',off=0.05); s.band(2.30,21.13,-5.72,10.36,3.25,3.5,mat='trim',off=0.05)  # log/shingle storey divide
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.8m from nomination stories/dimensions + photo proportion; Overture height 6.141028881072998 noted not adopted blindly.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
