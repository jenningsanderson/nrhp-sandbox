#!/usr/bin/env python3
"""Mount Rose Elementary School (77000841), 915 Lander St., Reno.
Evidence read/viewed: Mount Rose School 1912 Mission Revival Y plan small south wing, axes E-W+NW, faces Lander east, symmetrical wings raised entry deck 10 risers fountain, stucco brick, gable main wings shed entry arcade, 160x172ft 1 story, arcade round/elliptical arches string course, medallions, bell towers dome roofs, 1938 south addition. Photo1 entry arcade towers sign panel.
MATCH: Top 77c504d7 score39.3 dist0.7m area2035m2 score>=34; Y plan approx inside footprint, flagged.
Frame: u at 0deg from east, u -26..26m, v -39..39m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.81582226666667, 39.515334145833336), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix applied, held pending independent re-judge (sculptor a558ba99-df9a-4c6c-af6d-d579749e8a49); same-agent self-check only.
"""
import math, sys
from pathlib import Path
REF="77000841"; NAME='Mount Rose Elementary School'; GERS="77c504d7-89c4-4a22-adaa-1231a3d3a06f"
ANG=0; EAVE=5.6; TOTAL=8.6
U0,U1,V0,V1=-26,26,-39,39
WALL=[0.86, 0.8, 0.7, 1]; ROOF=[0.48, 0.34, 0.26, 1]; ACCENT=[0.7, 0.58, 0.46, 1]; TEXTURE="stucco"
ANCHOR=(-119.81582226666667,39.515334145833336)
FOOTPRINTS=[
 {'gersId': '77c504d7-89c4-4a22-adaa-1231a3d3a06f', 'version': 3, 'outline': [[-119.8158469, 39.515607], [-119.8159582, 39.5156059], [-119.8159556, 39.5154487], [-119.8162416, 39.5154459], [-119.8162393, 39.515306], [-119.8159487, 39.5153088], [-119.8159463, 39.5151597], [-119.8158159, 39.515161], [-119.8158149, 39.515096], [-119.8159341, 39.5150949], [-119.8159328, 39.515021], [-119.815625, 39.515024], [-119.8156263, 39.5151003], [-119.8157403, 39.5150992], [-119.8157413, 39.515155], [-119.8156272, 39.5151561], [-119.81563, 39.5153231], [-119.8157739, 39.5153216], [-119.8157758, 39.5154384], [-119.8156249, 39.5154398], [-119.8156277, 39.5156103], [-119.8157281, 39.5156093], [-119.8157304, 39.5157443], [-119.8158492, 39.5157432], [-119.8158469, 39.515607]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000c082ead536f45dc05a4b0169ffc14340cbf9bda838f45dc0f40fc75fffc143403c3fd69d38f45dc003a21639fac143409f68684d3df45dc0bcad9921fac1434070cdc2433df45dc05fb7088cf5c14340ae6de58038f45dc0a6ab85a3f5c14340b372d47638f45dc0ccdbc7c0f0c14340a383e45336f45dc05b96afcbf0c14340bbc5b24f36f45dc074266daaeec143403dcca84338f45dc00feb32a1eec14340f5ee343e38f45dc069e04735ecc143403333333333f45dc0da53724eecc143407b10a73833f45dc074547fceeec14340dfa1cd1635f45dc00f1945c5eec14340c75fff1a35f45dc079af5a99f0c14340986e6d3c33f45dc0deea94a2f0c14340bce82b4833f45dc0caaf7a1bf6c143408b5bbba335f45dc01176e50ef6c143409177b3ab35f45dc0218dafe2f9c1434069d3c73233f45dc045076eeef9c143408c4d863e33f45dc089fdaf84ffc1434068fba1e334f45dc0b9814c7cffc14340989647ed34f45dc099ccc2e803c24340f01d90df36f45dc0349188df03c24340c082ead536f45dc05a4b0169ffc14340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
# Stage-5 fix (5772031a-b432-4d3e-9e80-e8765ca1ca58): Y junction filled (no gap windows), symmetrical wings, entry arcade arches/columns, medallions, string courses, sign panel, 10-riser steps.

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,k='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,k)

    # symmetrical Y: entry block east + NW/SW wings + 1938 south wing, all joined
    s.walls(8,26,-9,9,0,EAVE); s.roof_gable(8,26,-9,9,EAVE,TOTAL,axis='u',over=.55)
    s.walls(-24,10,4,20,0,EAVE); s.roof_gable(-24,10,4,20,EAVE,TOTAL,axis='u',over=.55)
    s.walls(-24,10,-20,-4,0,EAVE); s.roof_gable(-24,10,-20,-4,EAVE,TOTAL,axis='u',over=.55)
    s.walls(-24,10,-4,4,0,EAVE); s.roof_gable(-24,10,-4,4,EAVE,7.8,axis='u',over=.4)  # Y junction, no floating fragments
    s.walls(-8,14,-39,-20,0,5.0); s.roof_gable(-8,14,-39,-20,5.0,7.6,axis='v',over=.5)
    for sy in (-1,1):
        s.walls(21,26,sy*9-2.6,sy*9+2.6,0,9.6); s.cone(23.5,sy*9,3.3,9.6,12.4,mat='roof',seg=12)
        W((26,sy*9-2.6),(26,sy*9+2.6),[.5],1.5,6.2,8.8,'arch')
        W((26,sy*9-2.6),(26,sy*9+2.6),[.5],.8,3.4,5.2,'disc')  # medallion
    s.box(26,29.5,-7,7,0,1.5,mat='trim'); s.roof_shed_u(25.8,29.8,-7,7,5.4,4.8,over=.2)  # entry arcade
    for v in (-6,-3,0,3,6): s.column(29.2,v,1.5,4.8,.22)
    for v in (-4.5,-1.5,1.5,4.5): W((29.35,v-1.4),(29.35,v+1.4),[.5],2.2,1.6,4.6,'arch')  # arcade arches
    W(Rt[0],Rt[1],[.5],2.4,1.5,4.4,'door'); s.box(25.9,26.3,-4.5,4.5,6.0,7.3,mat='trim')  # sign panel
    s.band(8,26,-9,9,4.9,5.15,mat='trim',off=.07); s.band(-24,10,4,20,4.9,5.15,mat='trim',off=.07); s.band(-24,10,-20,-4,4.9,5.15,mat='trim',off=.07)  # string course
    for vv in (20,-20):
        seg=((-24,vv),(10,vv)) if vv>0 else ((10,vv),(-24,vv))
        W(seg[0],seg[1],[.12,.3,.48,.66,.84],1.7,1.5,4.4,'arch')
    W((-24,20),(-24,4),[.3,.7],1.6,1.5,4.4,'arch'); W((-24,-4),(-24,-20),[.3,.7],1.6,1.5,4.4,'arch')  # wing ends only, none in gap
    W((-8,-39),(14,-39),[.25,.5,.75],1.6,1.4,4.0,'arch')
    s.steps(Rt,.5,w=6,top=1.5,n=10)  # 10 risers

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 5.6m/total 8.6m from nomination form, photo proportion and Overture height 7.980194091796875.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge","judgeScores":[3, 2.5, 3, 3, 3.5],"stage":5}))
if __name__=="__main__":
    main()
