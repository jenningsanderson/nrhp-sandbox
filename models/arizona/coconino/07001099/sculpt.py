#!/usr/bin/env python3
"""Hart Store (07001099), 100 Brewer Rd., Sedona.
Evidence: 1926 one-story wood-frame store; stucco+horizontal clapboard, wide corner boards, moderately pitched side-gable corrugated metal roof, exposed rafter tails/open eaves, elongate 6/6 windows, small front-gable porte-cochere on thick round posts, shed roof over partially enclosed re-entrant front porch. Text+photo1 viewed.
MATCH: GERS 39453887-89e7-4d6a-a745-e6bc65a11e79 v2 score 20.8 dist 19.2m area 142.7m2 name='Hummingbird House Sedona' evidence=['dist 19.2m']. identity_held: assumptive nearest 19.2m, current name Hummingbird House; no road-name score evidence.
Frame: footprint PCA u at -89.2deg, modelled rect 12.6x9.6m (scale 0.778083787677117 of footprint ranges), front facade at +v, openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07001099"; NAME="Hart Store"; GERS="39453887-89e7-4d6a-a745-e6bc65a11e79"
ANG=-89.24; EAVE=3.4; TOTAL=5.2; W=12.59; D=9.59
U0=-4.68; U1=7.91; V0=-5.48; V1=4.11
WALL=[0.82, 0.76, 0.62, 1]; ROOF=[0.45, 0.52, 0.48, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.76491932,34.86437632)
FOOTPRINTS=[{'gersId': '39453887-89e7-4d6a-a745-e6bc65a11e79', 'version': 2, 'outline': [[-111.7648903, 34.8644352], [-111.764995, 34.8644177], [-111.7649628, 34.864288], [-111.7648582, 34.8643055], [-111.7648903, 34.8644352]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c5e171f6f3f05bc070c108d0a56e4140a0a696adf5f05bc0b1ca3b3da56e4140062a8826f5f05bc0a2293bfda06e4140f5c4ce6ff3f05bc060200890a16e4140c5e171f6f3f05bc070c108d0a56e4140",-111.76491932,34.86437632)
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
    s.walls(-4.68,7.91,-5.48,4.11,0,3.4)
    s.roof_gable(-4.68,7.91,-5.48,4.11,3.4,4.95,axis='u',over=0.25)  # moderately pitched SIDE-gable, smaller overhang
    # Stage 2: openings/bays on modelled walls
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((-4.68,4.11),(7.91,4.11)),t,0.85,0.9,2.7); s.win(((7.91,-5.48),(-4.68,-5.48)),t,0.85,0.9,2.7)
    for t in [0.167, 0.5, 0.833]: s.win(((-4.68,-5.48),(-4.68,4.11)),t,0.8,0.9,2.7); s.win(((7.91,4.11),(7.91,-5.48)),t,0.8,0.9,2.7)
    s.win(F,0.5,1.25,0.05,2.45,'door')
    # Stage 3: materials/refinement + defining features
    aporch(-0.9,4.1,4.11,2.6,3.05,'gable',posts=4,rail=False,r=0.26)  # porte-cochere on THICK round posts, attached; black eave/sign band + brackets removed
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.2m from nomination stories/dimensions + photo proportion; Overture height 5.937427520751953 noted not adopted blindly.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
