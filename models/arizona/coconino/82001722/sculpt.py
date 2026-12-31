#!/usr/bin/env python3
"""Grand Canyon North Rim Headquarters (82001722), North Rim, Grand Canyon.
Evidence: North Rim Headquarters complex principal modelled: North Rim Ranger Station, NPS rustic lap-siding gable-roofed building, shingled roof, gable front porch on peeled log posts with log railing, fieldstone fireplace/chimney. Complex has 22 contributing buildings; residences/dormitory/garages not modelled. Text+photo viewed.
MATCH: GERS 710e36a6-0521-4ab0-a3b0-b297ad952625 v3 score 85.3 dist 24.7m area 155.1m2 name='North Rim Ranger Station' evidence=['dist 24.7m', 'polygon-overlap 1.00 of footprint', 'road-name in building name', 'house-number in building name']. complex/identity_held: 22 buildings; named ranger station chosen as principal over point-in small residence footprint.
Frame: footprint PCA u at -73.8deg, modelled rect 15.6x8.8m (scale 0.8350708916011141 of footprint ranges), front facade at +v, openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001722"; NAME="Grand Canyon North Rim Headquarters"; GERS="710e36a6-0521-4ab0-a3b0-b297ad952625"
ANG=-73.84; EAVE=3.3; TOTAL=5.05; W=15.62; D=8.77
U0=-5.94; U1=9.68; V0=-3.71; V1=5.06
WALL=[0.5, 0.42, 0.34, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-112.06245352,36.21496050)
FOOTPRINTS=[{'gersId': '710e36a6-0521-4ab0-a3b0-b297ad952625', 'version': 3, 'outline': [[-112.0625056, 36.2150187], [-112.0624706, 36.2148596], [-112.0623754, 36.2148732], [-112.0624104, 36.2150323], [-112.0625056, 36.2150187]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000047f47c1700045cc0a44396bb851b424089fdaf84ff035cc0a69df584801b4240cbc463f5fd035cc0b8640bf7801b42408abb3088fe035cc0b50aac2d861b424047f47c1700045cc0a44396bb851b4240",-112.06245352,36.21496050)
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
    s.walls(-5.94,9.68,-3.71,5.06,0,3.3)
    s.roof_gable(-5.94,9.68,-3.71,5.06,3.3,5.05,axis='u',over=0.25)  # gable roof, reduced mass/overhang
    # Stage 2: openings/bays on modelled walls
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((-5.94,5.06),(9.68,5.06)),t,0.85,0.9,2.6); s.win(((9.68,-3.71),(-5.94,-3.71)),t,0.85,0.9,2.6)
    for t in [0.167, 0.5, 0.833]: s.win(((-5.94,-3.71),(-5.94,5.06)),t,0.8,0.9,2.6); s.win(((9.68,5.06),(9.68,-3.71)),t,0.8,0.9,2.6)
    s.win(F,0.5,1.25,0.05,2.45,'door')
    # Stage 3: materials/refinement + defining features
    aporch(-1.2,4.9,5.06,2.3,2.95,'gable',posts=4,rail=True,r=0.22)  # solid gable porch attached, peeled-log posts
    s.rail(((-1.08,5.2),(-1.08,7.24)),0.25,1.1,n=4); s.rail(((4.78,7.24),(4.78,5.2)),0.25,1.1,n=4)  # log side rails
    s.steps(((-1.2,7.36),(4.9,7.36)),0.5,w=1.8,top=0.25,n=2)
    s.chimney(6.25,0.68,4.2,6.1,0.9,mat='trim')  # fieldstone chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 5.4m from nomination stories/dimensions + photo proportion; Overture height None noted not adopted blindly.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
