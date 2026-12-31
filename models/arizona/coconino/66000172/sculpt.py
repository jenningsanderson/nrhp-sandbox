#!/usr/bin/env python3
"""Lowell Observatory (66000172), 1 mi. W of Flagstaff on Mars Hill, Flagstaff.
Evidence: Complex principal modelled: Clark 24-inch refractor housing, circular Ponderosa-pine structure 40ft diameter/25ft tall, moveable top like inverted bucket with flattish conical metal-covered lid opening from centre. Mausoleum/library/admin not modelled. Text+photos viewed (gate photo).
MATCH: GERS 41c72028-823f-4b2f-ae37-ad40ca51049e v3 score 34.9 dist 35.1m area 149.2m2 name='Clark Dome' evidence=['polygon-overlap 1.00 of footprint']. complex: 5 contributing buildings; Clark Dome chosen by name/size, mausoleum candidate rejected.
Frame: footprint PCA u at -81.2deg, modelled rect 12.6x9.6m (scale 0.7375136541033912 of footprint ranges), front facade at +v, openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="66000172"; NAME="Lowell Observatory"; GERS="41c72028-823f-4b2f-ae37-ad40ca51049e"
ANG=-81.25; EAVE=3.8; TOTAL=7.6; W=12.56; D=9.62
U0=-6.89; U1=5.67; V0=-4.88; V1=4.74
WALL=[0.45, 0.32, 0.2, 1]; ROOF=[0.55, 0.58, 0.6, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.66402485,35.20233743)
FOOTPRINTS=[{'gersId': '41c72028-823f-4b2f-ae37-ad40ca51049e', 'version': 3, 'outline': [[-111.6640192, 35.2023827], [-111.6640262, 35.2024193], [-111.6640442, 35.2024176], [-111.6640732, 35.2024148], [-111.6640642, 35.2023722], [-111.6640832, 35.2023568], [-111.6640952, 35.2023214], [-111.6640922, 35.2023052], [-111.6640782, 35.2022856], [-111.6640572, 35.2022716], [-111.6640282, 35.2022646], [-111.6640042, 35.2022683], [-111.6639912, 35.2022704], [-111.6639722, 35.2022819], [-111.6639562, 35.2023001], [-111.6639512, 35.2023271], [-111.6639622, 35.2023554], [-111.6639802, 35.2023712], [-111.6639992, 35.2023796], [-111.6640192, 35.2023827]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000014000000a1fa624a7fea5bc05ae322ade7994140fa2bbf677fea5bc024ca28e0e89941404e863eb37fea5bc04111e6d1e89941409b09e12c80ea5bc0fa1c69bae8994140715c210780ea5bc04e4f0e55e7994140ac74d25680ea5bc0c50fdfd3e69941408f5b278980ea5bc0f623eaaae5994140d621927c80ea5bc0c6e70423e599414024bfd94180ea5bc0d3399a7ee4994140182bc5e97fea5bc06e742909e4994140cba722707fea5bc0bb1171cee399414006da780b7fea5bc03ec27aede39941403c35f2d47eea5bc0747918ffe3994140011d41857eea5bc05089905fe49941407e3e25427eea5bc020bd3cf8e4994140f5882c2d7eea5bc019ccbadae5994140efb14f5b7eea5bc0a29520c8e6994140420ccfa67eea5bc07ed3aa4ce79941407e2480f67eea5bc054b02193e7994140a1fa624a7fea5bc05ae322ade7994140",-111.66402485,35.20233743)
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
    # Clark housing dominant: circular pine structure, documented 40ft dia/25ft tall
    # (r=5.6m fitted to footprint depth, total height 7.6m=25ft), centred in footprint
    cu,cv=(U0+U1)/2,(V0+V1)/2
    s.cyl(cu,cv,5.6,0,5.2,mat='wall',seg=24)
    s.cyl(cu,cv,5.85,5.05,5.45,mat='trim',seg=24)  # lid rim / bucket edge
    s.cone(cu,cv,5.9,5.4,7.6,mat='roof',seg=24)    # flattish inverted-bucket lid
    # observing slit flush with lid slope (stepped thin panels, no hanging slab)
    s.box(cu-0.36,cu+0.36,cv+3.4,cv+5.55,5.55,6.05,mat='accent')
    s.box(cu-0.36,cu+0.36,cv+1.6,cv+3.5,6.05,6.6,mat='accent')
    s.box(cu-0.36,cu+0.36,cv-0.1,cv+1.7,6.6,7.15,mat='accent')
    # small attached entry vestibule only (rectangular annex removed)
    s.walls(cu-1.4,cu+1.4,cv+5.0,cv+6.9,0,2.9); s.roof_gable(cu-1.4,cu+1.4,cv+5.0,cv+6.9,2.9,3.7,axis='v',over=0.2)
    s.win(((cu-1.4,cv+6.9),(cu+1.4,cv+6.9)),0.5,1.1,0.05,2.4,'door')
    for t in (0.22,0.78): s.win(((cu-5.6,cv+1.2),(cu+5.6,cv+1.2)),t,0.7,1.4,2.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 7.6m from nomination stories/dimensions + photo proportion; Overture height 6.879406452178955 noted not adopted blindly.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
