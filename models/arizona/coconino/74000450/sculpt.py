#!/usr/bin/env python3
"""Superintendent's Residence (74000450), Off Rte. 8A, in Grand Canyon National Park, Grand Canyon.
Evidence: Superintendent's Residence: originally small L-shaped two-story, stone bottom floor, wood upper, 1931 enlarged in NPS/Swiss-chalet style, cross-gabled masses, porch/enclosed entrance to living room, stone fireplaces, garage in lower level. Text+photo viewed. Nearest 1025m2 candidate rejected for exact-name 408m2 footprint.
MATCH: GERS 3ac0f44f-deda-4c4d-bcc8-49310ae23307 v1 score 25.0 dist 82.1m area 407.8m2 name="Superintendent's Residence" evidence=["name-sim 1.00 'Superintendent's Residence'"]. identity by exact name convergence despite 82.1m point offset; identity_held.
Frame: footprint PCA u at -5.0deg, modelled rect 24.7x13.9m (scale 0.6989212695348063 of footprint ranges), front facade at +v, openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="74000450"; NAME="Superintendent's Residence"; GERS="3ac0f44f-deda-4c4d-bcc8-49310ae23307"
ANG=-4.97; EAVE=5.6; TOTAL=8.4; W=24.75; D=13.95
U0=-13.53; U1=11.22; V0=-8.13; V1=5.82
WALL=[0.35, 0.26, 0.18, 1]; ROOF=[0.32, 0.28, 0.24, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-112.13542622,36.05693835)
FOOTPRINTS=[{'gersId': '3ac0f44f-deda-4c4d-bcc8-49310ae23307', 'version': 1, 'outline': [[-112.13529, 36.0569602], [-112.135293, 36.057009], [-112.1353674, 36.0570052], [-112.1353674, 36.0569852], [-112.135547, 36.0569739], [-112.1355485, 36.0569965], [-112.1356027, 36.0569927], [-112.1355996, 36.0569664], [-112.1356337, 36.0569652], [-112.1356275, 36.0569113], [-112.135547, 36.0569113], [-112.1355501, 36.0568713], [-112.1353859, 36.0568775], [-112.1353767, 36.0568337], [-112.1352838, 36.0568425], [-112.1352946, 36.0569026], [-112.1352451, 36.0569063], [-112.1352481, 36.0569576], [-112.13529, 36.0569602]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000745e6397a8085cc03916ca784a0742402d98f8a3a8085cc0f14927124c07424074fc06dca9085cc0d9d946f24b07424074fc06dca9085cc0922d814a4b0742408a0453cdac085cc0e09cb6eb4a07424066a19dd3ac085cc044be4ba94b074240f56ff2b6ad085cc02d4e6b894b07424072d6f1a9ad085cc0457cccac4a074240126ff838ae085cc04b81bba24a0742400c3cf71eae085cc0ed2296de480742408a0453cdac085cc0ed2296de480742400d9e53daac085cc05eca0a8f47074240bb359f29aa085cc06a300dc347074240fcc80803aa085cc0c467a153460742406e2b627da8085cc0ee42739d46074240d394aeaaa8085cc058079b95480742406f5c10dba7085cc0dbb7a4b4480742402796a5e7a7085cc01ba1fa624a074240745e6397a8085cc03916ca784a074240",-112.13542622,36.05693835)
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
    s.walls(-13.53,1.81,-6.74,4.42,0,5.6)
    s.roof_gable(-13.53,1.81,-6.74,4.42,5.6,8.4,axis='u',over=0.35)
    s.walls(0.82,11.22,-8.13,1.91,0,5.2)
    s.roof_gable(0.82,11.22,-8.13,1.91,5.2,7.8,axis='v',over=0.35)
    # Stage 2: openings/bays on modelled walls
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((-13.53,4.42),(1.81,4.42)),t,0.85,0.8,2.4); s.win(((1.81,-6.74),(-13.53,-6.74)),t,0.85,0.8,2.4)
    for t in [0.167, 0.5, 0.833]: s.win(((-13.53,-6.74),(-13.53,4.42)),t,0.8,0.8,2.4); s.win(((1.81,4.42),(1.81,-6.74)),t,0.8,0.8,2.4)
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((-13.53,4.42),(1.81,4.42)),t,0.85,3.6,5.2); s.win(((1.81,-6.74),(-13.53,-6.74)),t,0.85,3.6,5.2)
    for t in [0.167, 0.5, 0.833]: s.win(((-13.53,-6.74),(-13.53,4.42)),t,0.8,3.6,5.2); s.win(((1.81,4.42),(1.81,-6.74)),t,0.8,3.6,5.2)
    for t in [0.167, 0.5, 0.833]: s.win(((0.82,1.91),(11.22,1.91)),t,0.85,0.8,2.4); s.win(((11.22,-8.13),(0.82,-8.13)),t,0.85,0.8,2.4)
    for t in [0.167, 0.5, 0.833]: s.win(((0.82,-8.13),(0.82,1.91)),t,0.8,0.8,2.4); s.win(((11.22,1.91),(11.22,-8.13)),t,0.8,0.8,2.4)
    s.win(F,0.5,1.25,0.05,2.45,'door')
    # Stage 3: materials/refinement + defining features
    s.band(-13.53,1.81,-6.74,4.42,0,2.7,mat='trim',off=0.07); s.band(0.82,11.22,-8.13,1.91,0,2.7,mat='trim',off=0.07)  # stone lower storey, full height, on each mass
    for t in [0.125,0.375,0.625,0.875]: s.win(((-13.53,4.49),(1.81,4.49)),t,0.85,0.8,2.4)  # lower windows redrawn over stone
    for t in [0.167,0.5,0.833]: s.win(((0.82,1.98),(11.22,1.98)),t,0.85,0.8,2.4)
    aporch(-9.5,-4.5,4.42,2.2,3.15,'gable',posts=4,r=0.2)  # enclosed-entrance porch attached
    s.box(-9.5,-8.7,6.0,6.62,0,3.15,mat='trim'); s.box(-5.3,-4.5,6.0,6.62,0,3.15,mat='trim')  # stone porch piers
    s.chimney(-6.0,-1.16,6.8,9.2,0.9,mat='trim'); s.chimney(6.0,-3.11,6.2,8.6,0.9,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.4m from nomination stories/dimensions + photo proportion; Overture height None noted not adopted blindly.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
