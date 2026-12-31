#!/usr/bin/env python3
"""Sedona Ranger Station (08000810), Brewer Rd. S. of Hart Rd., Sedona.
Evidence: Main resource residence (barn+pumphouse subsidiary, not modelled): one-story wood-frame Bungalow, horizontal siding, red sandstone/concrete foundation, large moderately pitched hip roof with end gable over east portion and shed sections, screened front porch 14.5x5.75ft with shed roof and 3 red sandstone steps, central brick chimney, multi-pane/1/1 windows in pairs/groups. Text+photo1 viewed.
MATCH: GERS 2b35fb8d-b270-4f91-8e23-308e17e47caf v2 score 58.3 dist 11.7m area 321.3m2 name=None evidence=['dist 11.7m', 'polygon-overlap 1.00 of footprint']. complex: 3 resources; modelled residence only, identity_held among polygon-overlap candidates.
Frame: footprint PCA u at -88.9deg, modelled rect 23.0x10.1m (scale 0.6784106673676293 of footprint ranges), front facade at +v, openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="08000810"; NAME="Sedona Ranger Station"; GERS="2b35fb8d-b270-4f91-8e23-308e17e47caf"
ANG=-88.86; EAVE=3.2; TOTAL=5.4; W=22.98; D=10.10
U0=-10.86; U1=12.13; V0=-5.02; V1=5.09
WALL=[0.55, 0.48, 0.38, 1]; ROOF=[0.35, 0.3, 0.28, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.76627234,34.86458137)
FOOTPRINTS=[{'gersId': '2b35fb8d-b270-4f91-8e23-308e17e47caf', 'version': 2, 'outline': [[-111.7663126, 34.8644359], [-111.7662098, 34.8644234], [-111.766192, 34.8645389], [-111.7662039, 34.8646445], [-111.766192, 34.8646459], [-111.7662353, 34.8647295], [-111.7663561, 34.8646896], [-111.7663312, 34.864638], [-111.7663225, 34.864641], [-111.7663073, 34.8646117], [-111.7662928, 34.8645421], [-111.7663126, 34.8644359]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000d1e000440bf15bc081fee7d5a56e4140fb37d49409f15bc0d5720c6da56e41403d9d2b4a09f15bc056cfee35a96e41405424157c09f15bc04815c5abac6e41403d9d2b4a09f15bc06c8f83b7ac6e41409ca2c8ff09f15bc07731cd74af6e4140c4a574fa0bf15bc07d981826ae6e4140e27904920bf15bc07e703e75ac6e414018ec866d0bf15bc0efe3688eac6e4140e80bc62d0bf15bc0969e9f98ab6e414042caf4f00af15bc0f1c1c650a96e4140d1e000440bf15bc081fee7d5a56e4140",-111.76627234,34.86458137)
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
    # Stage 5 shrink: residence only, centred in footprint (was 23m merged length)
    # main hip block + east end-gable, total 16.8x8.6m centred u=0.64,v=0.04
    s.walls(-7.76,3.24,-4.26,4.34,0,3.2); s.roof_hip(-7.76,3.24,-4.26,4.34,3.2,5.0,inset=2.6,over=0.3)
    s.walls(2.64,9.04,-3.56,3.64,0,3.2); s.roof_gable(2.64,9.04,-3.56,3.64,3.2,5.4,axis='v',over=0.3)
    s.band(-7.76,9.04,-4.26,4.34,0,0.45,mat='roof',off=0.05)  # red sandstone foundation
    for t in [0.14,0.38,0.62,0.86]:
        for d in (-0.45,0.45):  # paired 1/1 windows, dark glass
            s.win(((-7.76,4.34),(3.24,4.34)),t+d/11,0.62,0.9,2.6); s.win(((3.24,-4.26),(-7.76,-4.26)),t+d/11,0.62,0.9,2.6)
    for t in [0.3,0.7]: s.win(((2.64,3.64),(9.04,3.64)),t,0.8,0.9,2.6); s.win(((9.04,-3.56),(2.64,-3.56)),t,0.8,0.9,2.6)
    for t in [0.3,0.7]: s.win(((-7.76,-4.26),(-7.76,4.34)),t,0.8,0.9,2.6); s.win(((9.04,3.64),(9.04,-3.56)),t,0.8,0.9,2.6)
    s.win(((-7.76,4.34),(3.24,4.34)),0.5,1.15,0.05,2.45,'door')
    # documented screened porch 14.5x5.75ft = 4.42x1.75m, attached, solid screen panels
    aporch(-4.5,-0.1,4.34,1.75,2.85,'shed',posts=4,rail=False,r=0.14)
    s.box(-4.5,-0.1,5.92,6.09,0.25,1.15,mat='trim')  # screen lower panel
    s.box(-4.5,-4.33,4.34,6.09,0.25,2.5,mat='trim'); s.box(-0.27,-0.1,4.34,6.09,0.25,2.5,mat='trim')
    s.steps(((-4.5,6.09),(-0.1,6.09)),0.5,w=1.6,top=0.25,n=2)  # sandstone steps
    s.chimney(1.2,0.04,4.4,6.0,0.65,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.4m from nomination stories/dimensions + photo proportion; Overture height 5.209952354431152 noted not adopted blindly.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
