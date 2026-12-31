#!/usr/bin/env python3
"""Ranger's Dormitory (75000219), Off AZ 64 in Grand Canyon National Park, Grand Canyon.
Evidence: Ranger's Dormitory: approx 55x25ft large stones in cement, wood gable ends, wood shingle roof with log rafters, off-centre front door at grade, east door with steps, stone fireplace/chimney west end, small rear cement-block addition. Text+photo viewed.
MATCH: GERS 2b7a1141-6527-47e2-b41c-7be041cf14cb v2 score 26.1 dist 13.9m area 465.1m2 name=None evidence=['dist 13.9m']. identity_held assumptive nearest 13.9m; footprint 465m2 merged/oversize vs 55x25ft building, modelled at documented size within it.
Frame: footprint PCA u at 22.5deg, modelled rect 15.0x8.4m (scale 0.4482393206774771 of footprint ranges), front facade at +v, openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="75000219"; NAME="Ranger's Dormitory"; GERS="2b7a1141-6527-47e2-b41c-7be041cf14cb"
ANG=22.51; EAVE=3.1; TOTAL=5.0; W=15.02; D=8.37
U0=-4.00; U1=11.02; V0=-5.49; V1=2.88
WALL=[0.6, 0.54, 0.46, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-112.13687934,36.05534417)
FOOTPRINTS=[{'gersId': '2b7a1141-6527-47e2-b41c-7be041cf14cb', 'version': 2, 'outline': [[-112.1369773, 36.0552237], [-112.1366322, 36.0553233], [-112.1366795, 36.0554304], [-112.136846, 36.0553824], [-112.136864, 36.0554232], [-112.1369631, 36.0553946], [-112.1369476, 36.0553596], [-112.1370271, 36.0553366], [-112.1369773, 36.0552237]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d7f26f3cc4085cc068bbf8911107424027a5fb94be085cc0781a7ad51407424027a25f5bbf085cc0239ae55718074240a9a5b915c2085cc012633ec516074240fcff3861c2085cc047b87f1b1807424090d0e000c4085cc000b0952b1707424001d1ddbfc3085cc084c2fb05160742409b4a500dc5085cc0cba20b4515074240d7f26f3cc4085cc068bbf89111074240",-112.13687934,36.05534417)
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
    # documented 55x25ft = 16.76x7.62m, centred in merged footprint (u=3.51,v=-1.30)
    s.walls(-4.87,11.89,-5.11,2.51,0,3.1); s.roof_gable(-4.87,11.89,-5.11,2.51,3.1,5.0,axis='u',over=0.3,gable='trim')
    for t in [0.1,0.3,0.62,0.82]: s.win(((-4.87,2.51),(11.89,2.51)),t,0.8,0.9,2.5)
    for t in [0.15,0.4,0.65,0.88]: s.win(((11.89,-5.11),(-4.87,-5.11)),t,0.8,0.9,2.5)
    s.win(((-4.87,-5.11),(-4.87,2.51)),0.5,0.8,0.9,2.5)
    s.win(((-4.87,2.51),(11.89,2.51)),0.46,1.1,0.05,2.4,'door')  # off-centre front door at grade
    s.win(((11.89,2.51),(11.89,-5.11)),0.5,1.05,0.35,2.5,'door'); s.steps(((11.89,2.51),(11.89,-5.11)),0.5,w=1.5,top=0.35,n=2)  # east door + steps
    s.chimney(-4.35,-1.30,2.6,5.9,1.05,mat='trim')  # west stone chimney
    s.walls(6.5,10.5,-6.7,-5.11,0,2.5); s.roof_shed_v(6.5,10.5,-6.7,-5.11,2.5,2.95,over=0.12)  # small rear addition, attached
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1m/total 5.0m from nomination stories/dimensions + photo proportion; Overture height 6.446254253387451 noted not adopted blindly.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
