#!/usr/bin/env python3
"""Weatherford Hotel (78000543), 23 N. Leroux St., Flagstaff.
Evidence: Weatherford Hotel: brick faced in coursed rough red sandstone with light foundation stone, three floors (19ft ground/12ft second ceilings originally), pilaster-divided windows, third-floor east-corner oriel with three 1/1 windows topped by round windows and fish-scale shingles, stone labels/arches; balcony and cone cupola removed 1929 and therefore NOT modelled. Text+historic photo viewed.
MATCH: GERS b837448d-af47-4685-b95b-1217dadd5199 v1 score 52.1 dist 12.9m area 541.7m2 name='Weatherford Hotel' evidence=['dist 12.9m', "name-sim 1.00 'Weatherford Hotel'"]. awaiting judge; named footprint chosen over nearer merged 1147m2 candidate.
Frame: footprint PCA u at -12.9deg, modelled rect 29.4x16.3m (scale 0.8294486671278962 of footprint ranges), front facade at +v, openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78000543"; NAME="Weatherford Hotel"; GERS="b837448d-af47-4685-b95b-1217dadd5199"
ANG=-12.87; EAVE=11.0; TOTAL=12.2; W=29.42; D=16.27
U0=-19.43; U1=9.99; V0=-10.65; V1=5.61
WALL=[0.62, 0.34, 0.26, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-111.64901993,35.19844391)
FOOTPRINTS=[{'gersId': 'b837448d-af47-4685-b95b-1217dadd5199', 'version': 1, 'outline': [[-111.6490597, 35.1984996], [-111.6492171, 35.1985486], [-111.6492797, 35.1984205], [-111.6491736, 35.1983896], [-111.6489446, 35.1983175], [-111.6489347, 35.1983135], [-111.6488749, 35.1984377], [-111.6488736, 35.1984547], [-111.6488795, 35.1984622], [-111.6488904, 35.1984673], [-111.6490517, 35.1985161], [-111.6490597, 35.1984996]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000b329b2318ae95bc07122556f689941404120e1c58ce95bc053d55f0a6a9941403a5d71cc8de95bc0902dcbd7659941404d5b6d0f8ce95bc0eaee95d4649941409c7aee4e88e95bc0bc5cc47762994140556f682588e95bc07a6d3656629941407fac962a87e95bc090e513686699414038cf222587e95bc0661eaff666994140dfe2e13d87e95bc0013f9935679941400eac996b87e95bc0a769616067994140723a24108ae95bc05f9dbef968994140b329b2318ae95bc07122556f68994140",-111.64901993,35.19844391)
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
    s.walls(-19.43,9.99,-10.65,5.61,0,11.0)
    s.box(-19.43,9.99,-10.65,5.61,10.75,11.0,mat='roof')
    # Stage 2: openings/bays on modelled walls
    for t in [0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938]: s.win(((-19.43,5.61),(9.99,5.61)),t,0.85,0.5,3.6); s.win(((9.99,-10.65),(-19.43,-10.65)),t,0.85,0.5,3.6)
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((-19.43,-10.65),(-19.43,5.61)),t,0.8,0.5,3.6); s.win(((9.99,5.61),(9.99,-10.65)),t,0.8,0.5,3.6)
    for t in [0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938]: s.win(((-19.43,5.61),(9.99,5.61)),t,0.85,4.6,7.2); s.win(((9.99,-10.65),(-19.43,-10.65)),t,0.85,4.6,7.2)
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((-19.43,-10.65),(-19.43,5.61)),t,0.8,4.6,7.2); s.win(((9.99,5.61),(9.99,-10.65)),t,0.8,4.6,7.2)
    for t in [0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938]: s.win(((-19.43,5.61),(9.99,5.61)),t,0.85,8.2,10.4); s.win(((9.99,-10.65),(-19.43,-10.65)),t,0.85,8.2,10.4)
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((-19.43,-10.65),(-19.43,5.61)),t,0.8,8.2,10.4); s.win(((9.99,5.61),(9.99,-10.65)),t,0.8,8.2,10.4)
    s.win(F,0.5,1.25,0.05,2.45,'door')
    # Stage 3: materials/refinement + defining features
    s.band(U0,U1,V0,V1,11.0,11.65,mat='trim',off=0.09); s.band(U0,U1,V0,V1,0,0.8,mat='trim',off=0.06)  # cornice + light foundation
    for i in range(9): s.box(U0+W*i/8-0.14,U0+W*i/8+0.14,V1,V1+0.13,0.8,11.0,mat='trim')  # pilasters dividing bays
    s.box(U1-3.1,U1+0.95,V1-1.1,V1+0.95,7.35,10.85,mat='wall')  # third-floor east-corner oriel, protruding
    s.box(U1-2.7,U1+0.55,V1-0.7,V1+0.55,6.75,7.35,mat='trim')  # oriel corbel
    s.pyramid(U1-1.07,V1-0.07,2.15,1.15,10.85,11.7,mat='roof')  # fish-scale shingle oriel cap
    for t in (0.25,0.5,0.75): s.win(((U1-3.1,V1+0.95),(U1+0.95,V1+0.95)),t,0.78,9.55,10.33,'disc')  # round windows
    for t in (0.25,0.5,0.75): s.win(((U1-3.1,V1+0.95),(U1+0.95,V1+0.95)),t,0.8,7.9,9.25)  # oriel lights
    s.win(F,0.5,2.4,0.1,3.6,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 12.2m from nomination stories/dimensions + photo proportion; Overture height None noted not adopted blindly.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
