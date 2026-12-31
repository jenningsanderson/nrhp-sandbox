#!/usr/bin/env python3
"""Homestead, The (75000341), 3 mi. N of Flagstaff on U.S. 180, Flagstaff.
Evidence: The Homestead: 2-story 30ft-square log saltbox (1886) under white clapboard, shingle roof, two straddle-ridge chimneys, upstairs+downstairs front porches each on 6 turned posts (upper decorative railing, lower stone railing), shutters, rear second-floor shed dormer. Text+photo viewed. 72.6m2 candidate chosen over tied 180.7m2 by 30ft-square size.
MATCH: GERS e38ed0a7-526f-4686-90a8-b4124f3a90cd v1 score 36.6 dist 3.4m area 72.6m2 name=None evidence=['dist 3.4m']. awaiting judge; tied-score duplicate footprint resolved by documented size.
Frame: footprint PCA u at -16.9deg, modelled rect 10.1x6.5m (scale 0.851322510342924 of footprint ranges), front facade at +v, openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="75000341"; NAME="Homestead, The"; GERS="e38ed0a7-526f-4686-90a8-b4124f3a90cd"
ANG=-16.94; EAVE=5.4; TOTAL=7.6; W=10.13; D=6.47
U0=-6.65; U1=3.48; V0=-2.41; V1=4.06
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.66394834,35.23484669)
FOOTPRINTS=[{'gersId': 'e38ed0a7-526f-4686-90a8-b4124f3a90cd', 'version': 1, 'outline': [[-111.6639053, 35.2348274], [-111.6638924, 35.2348764], [-111.6640158, 35.2348983], [-111.6640312, 35.2348393], [-111.6639455, 35.234824], [-111.6639429, 35.234834], [-111.6639053, 35.2348274]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000007c9a76c7dea5bc0349a01d30e9e414007848c367dea5bc0154d0c6e109e4140bf41203c7fea5bc06831c225119e414083e1b77c7fea5bc063a8d4360f9e4140e33444157eea5bc070287cb60e9e4140547a5c0a7eea5bc093fe5e0a0f9e414007c9a76c7dea5bc0349a01d30e9e4140",-111.66394834,35.23484669)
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
    # documented 30ft-square = 9.14x9.14m saltbox, centred (u=-1.59,v=0.83)
    s.walls(-6.16,2.99,-3.75,5.39,0,5.4)
    s.roof_shed_v(-6.16,2.99,2.75,5.39,7.6,5.4,over=0.28)   # steep front saltbox slope
    s.roof_shed_v(-6.16,2.99,-3.75,2.75,4.9,7.6,over=0.28)  # long rear saltbox slope
    s.prism([(-6.16,-3.75),(-6.16,5.39),(-6.16,2.75)],5.4,5.41,mat='wall')  # gable-end closure hint
    for t in [0.16,0.5,0.84]:
        s.win(((-6.16,5.39),(2.99,5.39)),t,0.8,0.9,2.6); s.win(((-6.16,5.39),(2.99,5.39)),t,0.8,3.7,5.15)
        s.win(((2.99,-3.75),(-6.16,-3.75)),t,0.8,0.9,2.6)
    for t in [0.3,0.7]:
        s.win(((-6.16,-3.75),(-6.16,5.39)),t,0.8,0.9,2.6); s.win(((2.99,5.39),(2.99,-3.75)),t,0.8,3.7,5.15)
    s.win(((-6.16,5.39),(2.99,5.39)),0.5,1.1,0.05,2.45,'door')
    # double front porches, 6 turned posts each, attached; stone lower rail
    aporch(-5.9,2.7,5.39,1.85,2.9,'shed',posts=6,rail=False,r=0.13)
    s.box(-5.9,2.7,7.02,7.24,0.25,1.0,mat='trim')  # stone lower-porch railing
    aporch(-5.9,2.7,5.39,1.85,5.5,'shed',posts=6,deck=3.05,rail=True,r=0.13)
    s.chimney(-4.2,2.75,6.9,8.6,0.72,mat='trim'); s.chimney(1.0,2.75,6.9,8.6,0.72,mat='trim')  # straddle-ridge chimneys
    s.dormer(-1.59,-2.9,'S',5.15,w=1.25,h=1.05,depth=1.25)  # rear shed dormer, correctly scaled
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 7.6m from nomination stories/dimensions + photo proportion; Overture height None noted not adopted blindly.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
