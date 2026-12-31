#!/usr/bin/env python3
"""O'Neill, Buckey, Cabin (75000227), Off AZ 64 in Grand Canyon National Park, Grand Canyon.
Evidence: Buckey O'Neill Cabin: approx 35x20ft round-log cabin, fieldstone chimney west end, board-and-batten gable ends, cement chinking, two original front entrances to two rooms, later cabin row attached to south wall (Buckey O'Neill Lodge). Text+photo viewed.
MATCH: GERS 77afcd34-9369-497f-aa30-f843324fe235 v1 score 53.9 dist 2.4m area 656.0m2 name="Buckey O'Neill Cabin" evidence=['dist 2.4m', "name-sim 0.65 'Buckey O'Neill Cabin'"]. merged footprint 656m2 includes attached lodge row; cabin modelled at documented 35x20ft scale within named footprint, identity_held.
Frame: footprint PCA u at 14.2deg, modelled rect 11.7x9.9m (scale 0.2945400016556634 of footprint ranges), front facade at +v, openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="75000227"; NAME="O'Neill, Buckey, Cabin"; GERS="77afcd34-9369-497f-aa30-f843324fe235"
ANG=14.16; EAVE=2.9; TOTAL=4.8; W=11.70; D=9.89
U0=-5.43; U1=6.27; V0=-6.27; V1=3.62
WALL=[0.42, 0.3, 0.2, 1]; ROOF=[0.45, 0.4, 0.36, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-112.14138469,36.05724884)
FOOTPRINTS=[{'gersId': '77afcd34-9369-497f-aa30-f843324fe235', 'version': 1, 'outline': [[-112.1413107, 36.0572455], [-112.1412632, 36.0573136], [-112.1412188, 36.0572934], [-112.1411823, 36.0573457], [-112.1413169, 36.057407], [-112.1414012, 36.0572859], [-112.1414991, 36.0573305], [-112.1415186, 36.0573024], [-112.1415375, 36.057311], [-112.1415993, 36.0572223], [-112.1415534, 36.0572014], [-112.1415735, 36.0571725], [-112.1413744, 36.0570819], [-112.1413363, 36.0571366], [-112.1413038, 36.0571217], [-112.14124, 36.0572133], [-112.1413107, 36.0572455]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000cbc4083c0b095cc0ed2b0fd2530742403608ce740a095cc0dace520d5607424025e593ba09095cc069a3df63550742408a517c2109095cc07a08991a57074240d1f709560b095cc0dec7d11c590742405f679eb70c095cc0ce82f5245507424076ba3d520e095cc01b48179b56074240a5b107a40e095cc0bcfd5eaf55074240166a4df30e095cc0bc5983f755074240bca882f60f095cc00b8d710f53074240cfe8fd350f095cc088241f6052074240bd1e4c8a0f095cc083ddb06d51074240771f36470c095cc0c6d8ae754e074240368f68a70b095cc0cb338a40500742403cf3171f0b095cc02bb28cc34f074240c5387f130a095cc0b832f2c352074240cbc4083c0b095cc0ed2b0fd253074240",-112.14138469,36.05724884)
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
    # documented 35x20ft = 10.67x6.10m cabin, centred in merged footprint (u=0.42,v=-1.33)
    s.walls(-4.91,5.75,-4.38,1.73,0,2.9); s.roof_gable(-4.91,5.75,-4.38,1.73,2.9,4.8,axis='u',over=0.3,gable='trim')  # board-and-batten gable ends
    s.win(((-4.91,1.73),(5.75,1.73)),0.5,0.8,0.9,2.3)
    for t in [0.18,0.5,0.82]: s.win(((5.75,-4.38),(-4.91,-4.38)),t,0.8,0.9,2.3)
    s.win(((5.75,1.73),(5.75,-4.38)),0.5,0.8,0.9,2.3)
    s.win(((-4.91,1.73),(5.75,1.73)),0.26,1.05,0.05,2.3,'door')  # two original front entrances
    s.win(((-4.91,1.73),(5.75,1.73)),0.74,1.05,0.05,2.3,'door')
    s.chimney(-4.45,-1.33,2.4,5.7,1.0,mat='trim')  # west fieldstone chimney
    for i in range(5): s.band(-4.91,5.75,-4.38,1.73,0.45+i*0.55,0.55+i*0.55,mat='trim',off=0.03)  # log/chinking courses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/total 4.8m from nomination stories/dimensions + photo proportion; Overture height None noted not adopted blindly.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
