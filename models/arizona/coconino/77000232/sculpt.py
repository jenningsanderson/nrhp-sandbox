#!/usr/bin/env python3
"""Bank Hotel (77000232), Santa Fe and Leroux St., Flagstaff.
Evidence: Bank Hotel / McMillan Building (photo caption confirms same): two-story stone corner commercial block, arched ground-floor openings, tall upper windows with pedimented heads, wraparound balcony on corner, bracketed cornice with triangular pediment blocks, flat roof behind parapet, bank sign band. Photos viewed; Text PDF not digitized (1p placeholder).
MATCH: GERS 66a48f7f-c790-4945-a2b5-e1fa709487b1 v3 score 34.0 dist 6.0m area 591.7m2 name='McMillan Building' evidence=['dist 6.0m']. awaiting judge; text not digitized, photo evidence only.
Frame: footprint PCA u at -83.1deg, modelled rect 25.9x20.2m (scale 0.678302033371581 of footprint ranges), front facade at +v, openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="77000232"; NAME="Bank Hotel"; GERS="66a48f7f-c790-4945-a2b5-e1fa709487b1"
ANG=-83.13; EAVE=7.6; TOTAL=8.6; W=25.89; D=20.20
U0=-7.27; U1=18.62; V0=-11.97; V1=8.22
WALL=[0.68, 0.6, 0.5, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-111.64926094,35.19787606)
FOOTPRINTS=[{'gersId': '66a48f7f-c790-4945-a2b5-e1fa709487b1', 'version': 3, 'outline': [[-111.6491544, 35.1978624], [-111.6491241, 35.1979257], [-111.6493276, 35.1979916], [-111.649342, 35.1979585], [-111.6493241, 35.1979528], [-111.6493341, 35.1979318], [-111.649321, 35.1979276], [-111.6494229, 35.1977146], [-111.6492313, 35.1976534], [-111.6491344, 35.1978559], [-111.6491544, 35.1978624]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000007d83e5be8be95bc0d58d1c8e53994140e822cf3f8be95bc0da441ca155994140f99859958ee95bc0fd70ebc957994140d57abfd18ee95bc08cbb41b4569941404c80ab868ee95bc069137184569941405eeb9cb08ee95bc051eb47d455994140c9e6aa798ee95bc0e67c0cb1559941408131112590e95bc08a7846b64e994140884270018de95bc0bb78e4b44c99414059ad026b8be95bc00be99557539941407d83e5be8be95bc0d58d1c8e53994140",-111.64926094,35.19787606)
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
    s.walls(-7.27,18.62,-11.97,8.22,0,7.6)
    s.box(-7.27,18.62,-11.97,8.22,7.35,7.6,mat='roof')
    # Stage 2: openings/bays on modelled walls
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]: s.win(((-7.27,8.22),(18.62,8.22)),t,1.45,0.3,3.3,'arch'); s.win(((18.62,-11.97),(-7.27,-11.97)),t,1.45,0.3,3.3,'arch')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((-7.27,-11.97),(-7.27,8.22)),t,1.4,0.3,3.3,'arch'); s.win(((18.62,8.22),(18.62,-11.97)),t,1.4,0.3,3.3,'arch')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]: s.win(((-7.27,8.22),(18.62,8.22)),t,0.85,4.4,6.9); s.win(((18.62,-11.97),(-7.27,-11.97)),t,0.85,4.4,6.9)
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((-7.27,-11.97),(-7.27,8.22)),t,0.8,4.4,6.9); s.win(((18.62,8.22),(18.62,-11.97)),t,0.8,4.4,6.9)
    s.win(F,0.5,1.25,0.05,2.45,'door')
    # Stage 3: materials/refinement + defining features
    s.band(U0,U1,V0,V1,7.6,8.15,mat='trim',off=0.09)  # bracketed cornice
    for i in range(7):  # pedimented heads over upper front windows
        u=-7.27+25.89*(0.071+i*0.143); s.box(u-0.62,u+0.62,8.22,8.42,6.95,7.12,mat='trim'); s.pyramid(u,8.32,0.62,0.16,7.12,7.5,mat='trim')
    aporch(-6.9,18.3,8.22,1.75,3.95,'none',posts=7,deck=3.85,rail=True,r=0.11)  # wraparound balcony, front leg attached
    s.box(18.44,20.37,-11.6,9.97,3.63,3.85,mat='trim')  # balcony side leg deck
    s.rail(((20.25,-11.6),(20.25,9.85)),3.85,4.7,n=18)
    for v in (-10,-5,0,5,9.5): s.column(20.2,v,0,3.85,0.11,mat='trim')
    letters('BANK HOTEL',-2.5,13.9,8.22,4.95,5.75)  # bank sign band between floors (clear of balcony)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.6m from nomination stories/dimensions + photo proportion; Overture height 5.403555393218994 noted not adopted blindly.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
