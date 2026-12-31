#!/usr/bin/env python3
"""Albright, Horace M., Training Center (13000784), Albright Ave. & Center Rd., Grand Canyon.
Evidence: Complex principal modelled: Kowski Hall one-story lineal pinkish concrete-block Modernist hall, irregular gabled membrane/standing-seam roof, ganged windows with mullions, concrete-block chimney, low hyphen to office wing; two-story gabled dormitories with continuous porches noted but footprint is merged complex. Text read; Photos not digitized.
MATCH: GERS e1790463-1271-4bc6-8ccf-8e659d0c37d5 v2 score 34.7 dist 129.7m area 1621.9m2 name='Horace M. Albright Training Center' evidence=['polygon-overlap 0.05 of footprint', "name-sim 0.73 'Horace M. Albright Training Center'", 'house-number in building name']. complex/merged: 6 contributing buildings, named footprint 1622m2; modelled hall mass only, identity_held.
Frame: footprint PCA u at 55.3deg, modelled rect 52.7x27.8m (scale 0.7747002689049888 of footprint ranges), front facade at +v, openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="13000784"; NAME="Albright, Horace M., Training Center"; GERS="e1790463-1271-4bc6-8ccf-8e659d0c37d5"
ANG=55.25; EAVE=4.2; TOTAL=6.4; W=52.71; D=27.77
U0=-28.35; U1=24.36; V0=-16.81; V1=10.96
WALL=[0.78, 0.62, 0.55, 1]; ROOF=[0.5, 0.52, 0.5, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-112.13390186,36.05091103)
FOOTPRINTS=[{'gersId': 'e1790463-1271-4bc6-8ccf-8e659d0c37d5', 'version': 2, 'outline': [[-112.1336773, 36.0511006], [-112.1338713, 36.0511849], [-112.1339207, 36.0511106], [-112.1338655, 36.0510866], [-112.1340301, 36.0508391], [-112.1340079, 36.0508295], [-112.1340602, 36.0507508], [-112.1341901, 36.0508072], [-112.1342529, 36.0507128], [-112.1339894, 36.0505983], [-112.1339234, 36.0506976], [-112.1338346, 36.050659], [-112.1335607, 36.0510709], [-112.1336665, 36.0511169], [-112.1336773, 36.0511006]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000eded3b2b8e085cc02ae7e6768a064240dfd7ed5891085cc047c60f3a8d0642407ab0202892085cc04ebdc9ca8a06424003249a4091085cc0c52176018a0642407f0bfcf293085cc0d5ed47e581064240f6f9de9593085cc00516c094810642407eac3b7194085cc0781f91007f0642409bbc129296085cc05f33afd9800642402ab9799997085cc08abeccc17d064240afc0464893085cc0d9dd4d017a064240d3ca733392085cc02bfe4a427d064240b084ffbe90085cc0c11f7efe7b064240faa12d428c085cc07ea3c27d890642408884effd8d085cc0eee2a2ff8a064240eded3b2b8e085cc02ae7e6768a064240",-112.13390186,36.05091103)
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
    # Stage 5 shrink: Kowski Hall only (was 52.7m merged 6-building mass), centred
    # hall 32x12.5m centred u=-2.0,v=-2.9; low hyphen + small office wing east
    s.walls(-18.0,14.0,-9.15,3.35,0,4.2)
    s.roof_gable(-18.0,-2.0,-9.15,3.35,4.2,6.0,axis='u',over=0.3)   # irregular gable, west pitch
    s.roof_gable(-2.0,14.0,-9.15,3.35,4.2,6.6,axis='u',over=0.3)    # east pitch higher
    s.walls(14.0,17.5,-6.4,0.6,0,3.0); s.box(14.0,17.5,-6.4,0.6,2.85,3.05,mat='roof')  # hyphen
    s.walls(17.5,24.0,-7.9,2.1,0,3.6); s.roof_gable(17.5,24.0,-7.9,2.1,3.6,5.2,axis='v',over=0.3)  # office wing
    # ganged mullioned window bands front/back (dark glass + trim mullions)
    for vv in (3.35,-9.15):
        s.box(-16.5,12.5,min(vv,vv+0.14) if vv>0 else vv-0.14,max(vv,vv+0.14) if vv>0 else vv,1.1,3.3,mat='accent')
        for i in range(15): s.box(-16.5+i*2.07-0.06,-16.5+i*2.07+0.06,(vv if vv>0 else vv-0.2),(vv+0.2 if vv>0 else vv),1.1,3.3,mat='trim')
    for t in [0.3,0.7]: s.win(((17.5,2.1),(24.0,2.1)),t,0.85,1.0,3.0)
    s.win(((-18.0,3.35),(14.0,3.35)),0.5,1.6,0.05,2.6,'door')
    aporch(-4.2,0.2,3.35,1.6,3.1,'flat',posts=3,rail=False,r=0.12)  # attached entry canopy (floating roof rail removed)
    s.chimney(6.0,-2.9,5.6,7.4,0.9,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.4m from nomination stories/dimensions + photo proportion; Overture height 5.409402370452881 noted not adopted blindly.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
