#!/usr/bin/env python3
"""Abbott's Mill (SW of Milford, Milford).
Evidence: NPS Text Section 7 (p.2) + Photos exterior p.3 (form p.2: view from west, Dec 1964), interior machinery p.5 not modelled. 'rambling frame structure... main building is 2-1/2 stories high, with wings on three sides. The foundations are faced with concrete; the roof and walls are now sheathed in metal.' Photo: main gable block 2 bays on gable end (basement+2 floors+attic pair), long side upper windows, 1-storey shed wing along road side, 2-storey gable wing on far side, large dormer/cross-gable on rear roof slope, wheel/chute at gable base.
MATCH REASSIGNED: top 30354f87 (36.3, 3.7 m, 37.0 m2, 7.4x5.0 m, h1.50) rejected as main block - too small/low for 2.5-storey mill, likely a shed wing. Chosen 718ba1b1 (28.8, 11.2 m, 103.6 m2, 11.2x9.2 m, h3.79) as main block. Western 0e8d1bf0 (0.1, 39.9 m, 160.5 m2, h6.06) rejected: Delaware history summary places miller's house just west of mill buildings; that footprint is the likely house. Identity provisional - ML footprints split the rambling complex, wings extend beyond chosen rectangle and are compressed inside it.
Frame u at 69.1 deg (NNE along ridge), v WNW (+v). Anchor footprint ring vertex-mean.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72000300"; NAME="Abbott's Mill"; GERS="718ba1b1-35ae-4aca-9a8f-ade922827f51"
ANG=69.1; EAVE=7.0; TOTAL=10.2
WALL=[0.52, 0.5, 0.47, 1]; ROOF=[0.66, 0.67, 0.65, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="metal"  # plain sheet-metal (stucco texture was wrong per judge)
ANCHOR=(-75.47621385, 38.8860739)
FOOTPRINTS=[
 {'gersId': '718ba1b1-35ae-4aca-9a8f-ade922827f51', 'version': 4, 'outline': [[-75.4762868, 38.8860412], [-75.4761872, 38.8860117], [-75.4761409, 38.8861066], [-75.4762405, 38.8861361], [-75.4762868, 38.8860412]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000e61a17b7bde52c04d744ccc6971434086b1e0d979de52c0caafd5d4687143406f72ae1779de52c087e2e9f06b714340f7216fb97ade52c00aa760e86c7143400e61a17b7bde52c04d744ccc69714340",-75.47621385,38.8860739)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.box(-5.8,5.8,-4.8,4.8,0,0.7,mat='trim')  # concrete-faced foundation/basement
    s.walls(-5.0,4.2,-3.4,4.3,0.7,7.0)  # main 2.5-storey block, inset for shed wing
    s.roof_gable(-5.0,4.2,-3.4,4.3,7.0,10.2,axis='u',over=0.35)
    # Stage-5: wings at full photo size beyond the too-small ML rectangle (judge largest discrepancy)
    s.box(-5.0,5.4,-6.7,-3.3,0,0.7,mat='trim'); s.box(4.1,8.3,-1.9,3.9,0,0.7,mat='trim')
    s.walls(-5.0,5.4,-6.6,-3.4,0.7,3.4)  # 1-storey shed wing, road/ESE side, 3.2 m deep
    s.roof_shed_v(-5.0,5.4,-6.6,-3.4,3.0,4.1,over=0.2)
    s.walls(4.2,8.2,-1.8,3.8,0.7,5.2)  # 2-storey far wing, full depth beyond footprint
    s.roof_gable(4.2,8.2,-1.8,3.8,5.2,7.0,axis='v',over=0.25)
    def W(p,q,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    for u in (-5.0,4.2):
        W((u,-3.4),(u,4.3),[0.3,0.7],0.95,1.6,3.3); W((u,-3.4),(u,4.3),[0.3,0.7],0.95,4.3,6.0)
        W((u,-3.4),(u,4.3),[0.32,0.68],0.7,7.7,8.7); W((u,-3.4),(u,4.3),[0.3,0.7],0.85,0.15,1.05)
    W((-5.0,4.3),(4.2,4.3),[0.2,0.5,0.8],0.95,4.3,6.0); W((-5.0,4.3),(4.2,4.3),[0.2,0.5,0.8],0.95,1.6,3.3)
    W((-5.0,-3.4),(4.2,-3.4),[0.2,0.5,0.8],0.95,4.6,6.2)
    W((-5.0,-6.6),(5.4,-6.6),[0.16],1.45,1.25,2.95); W((-5.0,-6.6),(5.4,-6.6),[0.46],0.6,1.25,2.95)
    W((-5.0,-6.6),(5.4,-6.6),[0.78,0.91],0.55,1.7,2.8)  # shed wing per photo: large + narrow + small far-end windows
    W((5.4,-6.6),(5.4,-3.4),[0.5],1.0,0.7,2.8,'door')
    W((8.2,-1.8),(8.2,3.8),[0.3,0.7],0.9,1.6,3.3); W((8.2,-1.8),(8.2,3.8),[0.3,0.7],0.85,3.7,5.0)
    W((4.2,-1.8),(8.2,-1.8),[0.3,0.7],0.9,1.6,3.3); W((4.2,-1.8),(8.2,-1.8),[0.3,0.7],0.85,3.7,5.0)
    s.dormer(-0.4,3.55,'N',6.6,w=3.6,h=1.4,depth=2.8)  # top below main ridge  # single large rear-roof cross dormer (monitor removed)
    s.box(-5.5,-5.0,-0.15,0.7,1.9,4.3,mat='accent')  # mill chute on gable, photo height/width
    W((-5.0,-3.4),(-5.0,4.3),[0.24],2.3,0.15,2.45,'disc')  # large spoked mill wheel at gable base
    s.box(-5.45,-5.05,-1.75,-1.25,1.05,1.55,mat='accent')  # wheel hub
    s.band(-5.0,4.2,-3.4,4.3,6.78,7.0,mat='trim',off=0.06)
    for h in (2.0,3.6,5.2): s.band(-5.0,4.2,-3.4,4.3,h,h+0.08,mat='trim',off=0.03)  # pressed-metal siding seams
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0/ridge 10.2 m from 2.5-storey+basement photo proportion; Overture height 3.79 m is ML roof estimate, not total, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
