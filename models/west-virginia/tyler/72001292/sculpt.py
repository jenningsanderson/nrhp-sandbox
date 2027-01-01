#!/usr/bin/env python3
"""Sistersville City Hall (City Sq., Main and Diamond Sts., Sistersville).
Evidence: Sistersville City Hall: 2-story red brick+stone on circular plot, square each side centrally 3-sided bay window, symmetrical polygonal figure-in-circle, doors/windows symmetrical stone podiums, stone belt course between stories, subdued Classical cornice, low pitched slate roof, small open cupola formerly, iron fence. Photos PDF not digitized - text-only.
MATCH: REASSIGNED: top score 90 point-in-footprint is plain 89.6 m2 rectangle; chosen 2nd candidate ff53db59 score 47.1 dist 32.9 m name-sim 1.00 'Sistersville City Hall', 247.1 m2, 24-vertex polygonal outline matching documented square-with-bays geometry uniquely. NRHP point evidently offset. Flagged reassignment; judge verify.
Frame u at 29 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="72001292"; NAME='Sistersville City Hall'; GERS="ff53db59-703a-4702-ae06-b6cfbb6a735b"
ANG=29; EAVE=7.6; TOTAL=9.5  # cupola formerly present, omitted stage-5; hip top
WALL=[0.55, 0.29, 0.21, 1]; ROOF=[0.4, 0.42, 0.44, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-80.99640530416667, 39.56477840833333)
FOOTPRINTS=[
 {'gersId': 'ff53db59-703a-4702-ae06-b6cfbb6a735b', 'version': 2, 'outline': [[-80.996448, 39.5647172], [-80.9964289, 39.5646953], [-80.9963993, 39.5647106], [-80.9963664, 39.564702], [-80.9963454, 39.5647108], [-80.9963242, 39.5647198], [-80.9963233, 39.5647447], [-80.9962929, 39.56476], [-80.9963128, 39.5647835], [-80.9963067, 39.5648095], [-80.9963168, 39.5648237], [-80.9963299, 39.5648421], [-80.9963651, 39.5648469], [-80.9963848, 39.5648687], [-80.9964126, 39.5648538], [-80.996443, 39.5648549], [-80.9964667, 39.5648444], [-80.9964848, 39.5648363], [-80.9964943, 39.5648113], [-80.9965259, 39.5647941], [-80.9965032, 39.5647694], [-80.9965054, 39.5647451], [-80.9964826, 39.5647194], [-80.9964643, 39.5647183], [-80.996448, 39.5647172]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000890ad5cdc53f54c08dbe38a748c843408392b87dc53f54c03ada82ef47c8434077d09101c53f54c02e5adb6f48c8434054b59377c43f54c02efeb62748c8434048217f1fc43f54c058d9887148c84340a8cd93c6c33f54c0ab3308bd48c843408a6fcdc2c33f54c06f8be88d49c843402baf4b43c33f54c0630b410e4ac843408425c396c33f54c003e962d34ac8434049522d7dc33f54c02d7c7dad4bc84340251d8aa7c33f54c0bbc09b244cc84340ba217cdec33f54c0b573f5be4cc843400dd81f72c43f54c09d5f39e74cc84340d18ec0c4c43f54c05b84189e4dc84340a1945a39c53f54c0bb021b214dc843400055dcb8c53f54c0203e552a4dc843406503441cc63f54c014aa40d24cc8434083bd2e68c63f54c0fd0b4e8e4cc84340a0490790c63f54c0a4f496bc4bc843407c879114c73f54c0a43c4e2c4bc8434000975bb5c63f54c00a641b5d4ac8434065d295bec63f54c0c389439149c843401d82f45ec63f54c05835adb948c843406b083312c63f54c0f3f972b048c84340890ad5cdc53f54c08dbe38a748c84340",-80.99640530416667,39.56477840833333)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing: square core + 3-sided bay each side (prisms), low hip slate roof, cupola
    s.walls(-6.8,6.8,-6.8,6.8,0,7.6)
    s.roof_hip(-6.8,6.8,-6.8,6.8,7.6,9.5,inset=5.2)
    s.prism([(-2.9,6.8),(2.9,6.8),(1.9,9.3),(-1.9,9.3)],0,7.6,mat='wall')
    s.prism([(2.9,-6.8),(-2.9,-6.8),(-1.9,-9.3),(1.9,-9.3)],0,7.6,mat='wall')
    s.prism([(6.8,-2.9),(6.8,2.9),(9.3,1.9),(9.3,-1.9)],0,7.6,mat='wall')
    s.prism([(-6.8,2.9),(-6.8,-2.9),(-9.3,-1.9),(-9.3,1.9)],0,7.6,mat='wall')
    # Stage-5: hipped polygonal cap over each bay tying into main low slate roof (no flat bay tops)
    s.roof_hip(-2.9,2.9,6.8,9.3,7.6,8.75,inset=1.7)
    s.roof_hip(-2.9,2.9,-9.3,-6.8,7.6,8.75,inset=1.7)
    s.roof_hip(6.8,9.3,-2.9,2.9,7.6,8.75,inset=1.7)
    s.roof_hip(-9.3,-6.8,-2.9,2.9,7.6,8.75,inset=1.7)
    # cupola omitted: text says 'small open cupola formerly' (removed/former), text-only evidence
    # openings/features
    # symmetrical doors each side (text); centre ground bay window suppressed behind each door
    for seg in [((-1.9,9.3),(1.9,9.3)),((1.9,-9.3),(-1.9,-9.3)),((9.3,-1.9),(9.3,1.9)),((-9.3,1.9),(-9.3,-1.9))]:
        W(seg,[0.24,0.76],0.62,1.3,3.4); W(seg,[0.24,0.5,0.76],0.62,4.7,6.9)
        W(seg,[0.5],1.35,0,3.3,'door')
    for seg in [((-6.8,6.8),(-2.9,6.8)),((2.9,6.8),(6.8,6.8)),((6.8,-6.8),(2.9,-6.8)),((-2.9,-6.8),(-6.8,-6.8))]:
        W(seg,[0.5],1.0,1.3,3.4); W(seg,[0.5],1.0,4.7,6.9)
    # materials/refinement
    s.band(-6.8,6.8,-6.8,6.8,3.85,4.2,mat='trim',off=0.1)  # stone belt course
    s.band(-6.8,6.8,-6.8,6.8,7.25,7.6,mat='trim',off=0.1)  # Classical cornice
    s.band(-6.8,6.8,-6.8,6.8,0,0.65,mat='trim',off=0.08)
    # carry belt/cornice/base around bays: expanded bay prisms in trim at each band height
    BAYS=[ [(-3.02,6.7),(3.02,6.7),(2.02,9.42),(-2.02,9.42)],
           [(3.02,-6.7),(-3.02,-6.7),(-2.02,-9.42),(2.02,-9.42)],
           [(6.7,-3.02),(6.7,3.02),(9.42,2.02),(9.42,-2.02)],
           [(-6.7,3.02),(-6.7,-3.02),(-9.42,-2.02),(-9.42,2.02)] ]
    for pts in BAYS:
        for (h0,h1) in [(0,0.65),(3.85,4.2),(7.25,7.6)]:
            s.prism(pts,h0,h1,mat='trim')
    # stone podiums + steps at each symmetrical door
    for seg in [((-1.9,9.3),(1.9,9.3)),((1.9,-9.3),(-1.9,-9.3)),((9.3,-1.9),(9.3,1.9)),((-9.3,1.9),(-9.3,-1.9))]:
        s.steps(seg,0.5,w=2.2,top=0.45,n=3)
    s.box(-1.6,1.6,9.3,10.1,0,0.45,mat='trim'); s.box(-1.6,1.6,-10.1,-9.3,0,0.45,mat='trim')
    s.box(9.3,10.1,-1.6,1.6,0,0.45,mat='trim'); s.box(-10.1,-9.3,-1.6,1.6,0,0.45,mat='trim')
    # iron fence on circular plot (text): octagonal rail
    for k in range(8):
        a1=math.radians(45*k+22.5); a2=math.radians(45*(k+1)+22.5)
        s.rail(((10.6*math.cos(a1),10.6*math.sin(a1)),(10.6*math.cos(a2),10.6*math.sin(a2))),0.05,1.05,n=7)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6/total 9.5 (low hip; former cupola omitted) from 2 stories+low slate roof, text-only; Overture height of top candidate not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
