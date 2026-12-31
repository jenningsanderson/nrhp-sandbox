#!/usr/bin/env python3
"""Grand Canyon Railroad Station (74000337), Grand Canyon National Park Rte. 8A, Grand Canyon.
Evidence: Grand Canyon Depot: log/wood-frame, central 2.5-story section gable N-S intersecting 1.5-story east/west wings gables E-W (cross-gable kept legible), green asbestos shingles, dark-brown logs/shingles, south gable Santa Fe logo + GRAND CANYON letters, projecting log bay under small gable, paired casements with 6-light transoms, passenger platform canopy on paired log posts. Text+photo viewed.
MATCH: GERS 7e07b28e-09f2-4884-b14b-f00ec8afeb44 v2 score 29.6 dist 74.9m area 373.2m2 name='Grand Canyon' evidence=["name-sim 0.59 'Grand Canyon'", 'house-number in building name']. identity by station name/size despite 74.9m point offset; identity_held.
Frame: footprint PCA u at 18.5deg, modelled rect 22.8x14.7m (scale 0.7794932073195383 of footprint ranges), front facade at +v, openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="74000337"; NAME="Grand Canyon Railroad Station"; GERS="7e07b28e-09f2-4884-b14b-f00ec8afeb44"
ANG=18.45; EAVE=5.2; TOTAL=8.6; W=22.84; D=14.74
U0=-10.75; U1=12.09; V0=-6.81; V1=7.94
WALL=[0.3, 0.2, 0.13, 1]; ROOF=[0.25, 0.38, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-112.13668363,36.05678641)
FOOTPRINTS=[{'gersId': '7e07b28e-09f2-4884-b14b-f00ec8afeb44', 'version': 2, 'outline': [[-112.1365422, 36.0568792], [-112.1368478, 36.0568374], [-112.1368263, 36.0567348], [-112.1368081, 36.0567373], [-112.1366969, 36.0567525], [-112.1366908, 36.0567234], [-112.1365147, 36.0567475], [-112.1365422, 36.0568792]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000800000087e17e1bbd085cc04ce94fd147074240e461461dc2085cc04718ab7246074240e4ee18c3c1085cc0c645ff1543074240fcd4c276c1085cc04ffbf72a43074240bcbd5aa4bf085cc0aebb79aa4307424080eac48abf085cc07ff55db64207424017fb26a8bc085cc09c5088804307424087e17e1bbd085cc04ce94fd147074240",-112.13668363,36.05678641)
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
    s.walls(-2.53,3.87,-6.81,7.94,0,5.6)
    s.roof_gable(-2.53,3.87,-6.81,7.94,5.6,8.6,axis='v',over=0.35)
    s.walls(-10.75,-2.07,-4.15,5.28,0,3.6)
    s.roof_gable(-10.75,-2.07,-4.15,5.28,3.6,5.6,axis='u',over=0.35)
    s.walls(3.41,12.09,-4.15,5.28,0,3.6)
    s.roof_gable(3.41,12.09,-4.15,5.28,3.6,5.6,axis='u',over=0.35)
    # Stage 2: openings/bays on modelled walls
    for t in [0.167, 0.5, 0.833]: s.win(((-2.53,7.94),(3.87,7.94)),t,0.85,0.9,2.7); s.win(((3.87,-6.81),(-2.53,-6.81)),t,0.85,0.9,2.7)
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((-2.53,-6.81),(-2.53,7.94)),t,0.8,0.9,2.7); s.win(((3.87,7.94),(3.87,-6.81)),t,0.8,0.9,2.7)
    for t in [0.167, 0.5, 0.833]: s.win(((-2.53,7.94),(3.87,7.94)),t,0.85,3.8,5.2); s.win(((3.87,-6.81),(-2.53,-6.81)),t,0.85,3.8,5.2)
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((-2.53,-6.81),(-2.53,7.94)),t,0.8,3.8,5.2); s.win(((3.87,7.94),(3.87,-6.81)),t,0.8,3.8,5.2)
    for t in [0.167, 0.5, 0.833]: s.win(((-10.75,5.28),(-2.07,5.28)),t,0.85,0.9,2.7); s.win(((-2.07,-4.15),(-10.75,-4.15)),t,0.85,0.9,2.7)
    for t in [0.167, 0.5, 0.833]: s.win(((-10.75,-4.15),(-10.75,5.28)),t,0.8,0.9,2.7); s.win(((-2.07,5.28),(-2.07,-4.15)),t,0.8,0.9,2.7)
    for t in [0.167, 0.5, 0.833]: s.win(((3.41,5.28),(12.09,5.28)),t,0.85,0.9,2.7); s.win(((12.09,-4.15),(3.41,-4.15)),t,0.85,0.9,2.7)
    for t in [0.167, 0.5, 0.833]: s.win(((3.41,-4.15),(3.41,5.28)),t,0.8,0.9,2.7); s.win(((12.09,5.28),(12.09,-4.15)),t,0.8,0.9,2.7)
    s.win(F,0.5,1.25,0.05,2.45,'door')
    # Stage 3: materials/refinement + defining features
    aporch(-10.55,-2.25,5.28,2.7,3.3,'shed',posts=5,rail=False,r=0.16)  # platform canopy attached to west wing
    aporch(3.6,11.9,5.28,2.7,3.3,'shed',posts=5,rail=False,r=0.16)  # east wing canopy, outer edges aligned
    aporch(-2.35,3.7,7.94,0.95,3.3,'shed',posts=3,rail=False,r=0.16)  # shallow canopy on protruding centre
    letters('GRAND CANYON',-2.45,3.8,7.94,5.95,6.95)  # GRAND CANYON sign band, block letters on gable front
    s.win(F,0.5,1.0,7.45,8.15,'disc')  # Santa Fe logo disc
    s.box(U0+W*0.44,U0+W*0.56,V1,V1+1.1,0,3.0,mat='wall'); s.roof_gable(U0+W*0.44,U0+W*0.56,V1,V1+1.1,3.0,3.9,axis='v',over=0.15)  # log bay
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.6m from nomination stories/dimensions + photo proportion; Overture height 4.716572284698486 noted not adopted blindly.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
