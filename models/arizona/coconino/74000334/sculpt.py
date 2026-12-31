#!/usr/bin/env python3
"""El Tovar Hotel (74000334), Grand Canyon National Park, Rte. 8A, Grand Canyon.
Evidence: El Tovar: dark log-slab siding, stone foundations/masonry, central hip roof with bracketed eaves under shingle-wrapped wood turret (defining silhouette), three-story north/south wings with mansard roofs pierced by dormers stepping to terraces, east entrance porch with gable/hipped roof and L-shaped stone walls, canyon porches on peeled log posts, paired casements with transoms, stone chimneys. Text+photo viewed.
MATCH: GERS 42188571-0564-41fc-89e9-ee15b2eac60d v2 score 115.0 dist 0.0m area 3541.9m2 name='El Tovar Hotel' evidence=['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'El Tovar Hotel'"]. awaiting judge.
Frame: footprint PCA u at 84.7deg, modelled rect 61.6x53.0m (scale 0.6463493843041572 of footprint ranges), front facade at +v, openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="74000334"; NAME="El Tovar Hotel"; GERS="42188571-0564-41fc-89e9-ee15b2eac60d"
ANG=84.69; EAVE=10.5; TOTAL=17.6; W=61.59; D=53.00
U0=-31.73; U1=29.87; V0=-20.89; V1=32.11
WALL=[0.32, 0.22, 0.15, 1]; ROOF=[0.38, 0.3, 0.24, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-112.13753862,36.05747334)
FOOTPRINTS=[{'gersId': '42188571-0564-41fc-89e9-ee15b2eac60d', 'version': 2, 'outline': [[-112.1376149, 36.0575671], [-112.1380577, 36.0574825], [-112.1379445, 36.0570627], [-112.1378271, 36.0570925], [-112.1378526, 36.0571702], [-112.137796, 36.0571828], [-112.13782, 36.0572903], [-112.1377266, 36.0573086], [-112.1377068, 36.0572492], [-112.1375116, 36.0572892], [-112.1373347, 36.0570318], [-112.1372668, 36.0570204], [-112.1372032, 36.0570433], [-112.1371876, 36.057089], [-112.1373729, 36.057359], [-112.1371876, 36.0573921], [-112.1372357, 36.0575843], [-112.1374055, 36.0575546], [-112.1373927, 36.0577879], [-112.1373192, 36.0577867], [-112.1373178, 36.0578428], [-112.137414, 36.0578485], [-112.1374621, 36.057892], [-112.1375314, 36.0578966], [-112.1375809, 36.0578588], [-112.1376616, 36.0578657], [-112.1376715, 36.0578073], [-112.1376021, 36.0578039], [-112.1376149, 36.0575671]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001d0000004fbcb9aece085cc0ace9d55b5e074240819df6efd5085cc0d1cb28965b074240700a2b15d4085cc026299fd44d07424029c0c128d2085cc0672c9ace4e074240ca2ab693d2085cc024a7655a51074240416150a6d1085cc065f217c451074240062ffa0ad2085cc06370de495507424083b23a83d0085cc0c86361e355074240f59b2e30d0085cc070dc18f153074240853474fdcc085cc0fe34a44055074240c8467b17ca085cc07fea69d14c074240e734b0fac8085cc0389ac8714c074240053aeeefc7085cc05bfae1314d074240acda7faec7085cc00dfb3db14e074240d436b4b7ca085cc0cd902a8a57074240acda7faec7085cc03e46d49f58074240ffd53e78c8085cc0aca11eec5e07424098327040cb085cc0005efaf25d074240634dc00acb085cc0614d0a9865074240394778d6c9085cc06752f98d65074240280a99d0c9085cc09027936467074240ce001764cb085cc0b3cf63946707424020fcd52dcc085cc09b594b0169074240144b8050cd085cc059c6e1276907424079831e20ce085cc095e4caea67074240907a9972cf085cc0b387ac2468074240d7851f9ccf085cc02b7cc73a6607424019d70979ce085cc0670a421e660742404fbcb9aece085cc0ace9d55b5e074240",-112.13753862,36.05747334)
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
    s.walls(-7.09,5.23,-18.24,29.46,0,10.5)
    s.roof_hip(-7.09,5.23,-18.24,29.46,10.5,13.2,inset=3.94,over=0.35)
    s.walls(-31.73,-5.86,-9.23,20.45,0,9.6)
    s.roof_hip(-31.73,-5.86,-9.23,20.45,9.6,12.2,inset=8.28,over=0.35)
    s.walls(4.00,29.87,-9.23,20.45,0,9.6)
    s.roof_hip(4.00,29.87,-9.23,20.45,9.6,12.2,inset=8.28,over=0.35)
    # Stage 2: openings/bays on modelled walls
    for t in [0.25, 0.75]: s.win(((-7.09,29.46),(5.23,29.46)),t,0.85,1.0,3.0); s.win(((5.23,-18.24),(-7.09,-18.24)),t,0.85,1.0,3.0)
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((-7.09,-18.24),(-7.09,29.46)),t,0.8,1.0,3.0); s.win(((5.23,29.46),(5.23,-18.24)),t,0.8,1.0,3.0)
    for t in [0.25, 0.75]: s.win(((-7.09,29.46),(5.23,29.46)),t,0.85,4.0,6.2); s.win(((5.23,-18.24),(-7.09,-18.24)),t,0.85,4.0,6.2)
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((-7.09,-18.24),(-7.09,29.46)),t,0.8,4.0,6.2); s.win(((5.23,29.46),(5.23,-18.24)),t,0.8,4.0,6.2)
    for t in [0.25, 0.75]: s.win(((-7.09,29.46),(5.23,29.46)),t,0.85,7.2,9.2); s.win(((5.23,-18.24),(-7.09,-18.24)),t,0.85,7.2,9.2)
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((-7.09,-18.24),(-7.09,29.46)),t,0.8,7.2,9.2); s.win(((5.23,29.46),(5.23,-18.24)),t,0.8,7.2,9.2)
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((-31.73,20.45),(-5.86,20.45)),t,0.85,1.0,3.0); s.win(((-5.86,-9.23),(-31.73,-9.23)),t,0.85,1.0,3.0)
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((-31.73,-9.23),(-31.73,20.45)),t,0.8,1.0,3.0); s.win(((-5.86,20.45),(-5.86,-9.23)),t,0.8,1.0,3.0)
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((-31.73,20.45),(-5.86,20.45)),t,0.85,4.0,6.2); s.win(((-5.86,-9.23),(-31.73,-9.23)),t,0.85,4.0,6.2)
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((-31.73,-9.23),(-31.73,20.45)),t,0.8,4.0,6.2); s.win(((-5.86,20.45),(-5.86,-9.23)),t,0.8,4.0,6.2)
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((-31.73,20.45),(-5.86,20.45)),t,0.85,7.2,9.2); s.win(((-5.86,-9.23),(-31.73,-9.23)),t,0.85,7.2,9.2)
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((-31.73,-9.23),(-31.73,20.45)),t,0.8,7.2,9.2); s.win(((-5.86,20.45),(-5.86,-9.23)),t,0.8,7.2,9.2)
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((4.00,20.45),(29.87,20.45)),t,0.85,1.0,3.0); s.win(((29.87,-9.23),(4.00,-9.23)),t,0.85,1.0,3.0)
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((4.00,-9.23),(4.00,20.45)),t,0.8,1.0,3.0); s.win(((29.87,20.45),(29.87,-9.23)),t,0.8,1.0,3.0)
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((4.00,20.45),(29.87,20.45)),t,0.85,4.0,6.2); s.win(((29.87,-9.23),(4.00,-9.23)),t,0.85,4.0,6.2)
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((4.00,-9.23),(4.00,20.45)),t,0.8,4.0,6.2); s.win(((29.87,20.45),(29.87,-9.23)),t,0.8,4.0,6.2)
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((4.00,20.45),(29.87,20.45)),t,0.85,7.2,9.2); s.win(((29.87,-9.23),(4.00,-9.23)),t,0.85,7.2,9.2)
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((4.00,-9.23),(4.00,20.45)),t,0.8,7.2,9.2); s.win(((29.87,20.45),(29.87,-9.23)),t,0.8,7.2,9.2)
    s.win(F,0.5,1.25,0.05,2.45,'door')
    # Stage 3: materials/refinement + defining features
    cx,cy=-0.93,5.61; s.cyl(cx,cy,3.9,11.4,15.3,mat='wall',seg=12); s.cone(cx,cy,4.6,15.3,17.6,mat='roof',seg=12)  # shingle turret, base embedded in central hip roof
    for t in (0.35,0.5,0.65): s.win(((cx-3.4,cy+3.35),(cx+3.4,cy+3.35)),t,0.8,12.6,14.0)
    [s.dormer(u,19.55,'N',9.35,w=1.15,h=1.45,depth=1.7) for u in (-26,-19,-12,9,16,23)]  # dormers seated in wing front roof slopes (were floating)
    aporch(-4.2,2.4,29.46,3.2,4.6,'gable',posts=5,r=0.2)  # entrance porch attached to central front, log posts
    s.chimney(-20,5.61,10.8,13.2,1.0,mat='trim'); s.chimney(17,5.61,10.8,13.2,1.0,mat='trim')
    s.band(-7.09,5.23,-18.24,29.46,0,1.1,mat='trim',off=0.06); s.band(-31.73,-5.86,-9.23,20.45,0,1.1,mat='trim',off=0.06); s.band(4.00,29.87,-9.23,20.45,0,1.1,mat='trim',off=0.06)  # stone base on each mass (detached perimeter ring removed)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 15.5m from nomination stories/dimensions + photo proportion; Overture height 6.183670520782471 noted not adopted blindly.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
