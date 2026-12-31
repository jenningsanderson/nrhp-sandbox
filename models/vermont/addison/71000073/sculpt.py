#!/usr/bin/env python3
"""Chimney Point Tavern (71000073), Addison, Addison County, VT.
Evidence: Chimney Point Tavern: brick construction, slate roof, two interior chimneys, original brick wing extended with mid-19th-century frame addition, exterior porch (Sec.7).
Evidence: Now Chimney Point Museum complex; footprint 668m2 merges tavern, wing/addition and museum volumes.
Evidence: Modelled as brick main block + wing/addition masses within merged footprint, partition inferred and flagged.
Match: matched (named Chimney Point Museum, score 37.4, 21.4m). Chosen 3f657331-0094-4dc5-b7a5-84830632f42a score 37.4 dist 21.4m.
Footprint problem: merged museum complex footprint; tavern/wing partition inferred
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 89.8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="71000073"; NAME='Chimney Point Tavern'; GERS="3f657331-0094-4dc5-b7a5-84830632f42a"
ANG=89.8; EAVE=6.6; TOTAL=9.6
WALL=[0.64, 0.31, 0.21]; ROOF=[0.40, 0.42, 0.45]; ACCENT=[0.32, 0.44, 0.52]; TEXTURE="brick"
ANCHOR=(-73.42101642857142, 44.03489147142857)
FOOTPRINTS=[
 {'gersId': '3f657331-0094-4dc5-b7a5-84830632f42a', 'version': 1, 'outline': [[-73.420832, 44.0350443], [-73.4210174, 44.0350448], [-73.4210183, 44.0348826], [-73.4210615, 44.0348827], [-73.4211758, 44.034883], [-73.4211765, 44.0347519], [-73.4208335, 44.034751], [-73.420832, 44.0350443]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000080000000f4757e9ee5a52c0a334e5547c0446400103f7f2f15a52c08bf216597c0446401f61bdf6f15a52c08819750877044640b306efabf25a52c01cd94b097704464077b7578bf45a52c0db17d00b770446400056478ef45a52c0a8fc10c072044640ebe3a1efee5a52c06c4084b8720446400f4757e9ee5a52c0a334e5547c044640",-73.42101642857142,44.03489147142857)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-15.5,-1.0,-14.7,12.8,0,6.6)
    s.roof_gable(-15.5,-1.0,-14.7,12.8,6.6,9.6,axis='v')
    s.walls(-1.0,16.9,-14.7,0.1,0,5.2)
    s.roof_gable(-1.0,16.9,-14.7,0.1,5.2,8.0,axis='u')
    # identity/openings
    W(((-15.5,-14.7),(-1.0,-14.7)),[0.125, 0.375, 0.625, 0.875],1.22,1.1,3.1,'rect')
    W(((-1.0,12.8),(-15.5,12.8)),[0.125, 0.375, 0.625, 0.875],1.22,1.1,3.1,'rect')
    W(((-15.5,12.8),(-15.5,-14.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,1.1,3.1,'rect')
    W(((-1.0,-14.7),(-1.0,12.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,1.1,3.1,'rect')
    W(((-15.5,-14.7),(-1.0,-14.7)),[0.125, 0.375, 0.625, 0.875],1.22,4.2,6.2,'rect')
    W(((-1.0,12.8),(-15.5,12.8)),[0.125, 0.375, 0.625, 0.875],1.22,4.2,6.2,'rect')
    W(((-15.5,12.8),(-15.5,-14.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,4.2,6.2,'rect')
    W(((-1.0,-14.7),(-1.0,12.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,4.2,6.2,'rect')
    W(((-1.0,-14.7),(16.9,-14.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,1.0,2.9,'rect')
    W(((16.9,0.1),(-1.0,0.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,1.0,2.9,'rect')
    W(((-1.0,0.1),(-1.0,-14.7)),[0.167, 0.5, 0.833],1.22,1.0,2.9,'rect')
    W(((16.9,-14.7),(16.9,0.1)),[0.167, 0.5, 0.833],1.22,1.0,2.9,'rect')
    W(((-1.0,-14.7),(16.9,-14.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,3.8,5.4,'rect')
    W(((16.9,0.1),(-1.0,0.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,3.8,5.4,'rect')
    W(((-1.0,0.1),(-1.0,-14.7)),[0.167, 0.5, 0.833],1.22,3.8,5.4,'rect')
    W(((16.9,-14.7),(16.9,0.1)),[0.167, 0.5, 0.833],1.22,3.8,5.4,'rect')
    s.win(((-15.5,-14.7),(-1.0,-14.7)),0.4,1.35,0.2,2.9,'door')
    s.box(-15.5,-1.0,-16.3,-14.7,0,0.22,mat='trim'); s.box(-15.7,-0.8,-16.5,-14.55,3.0,3.42,mat='roof'); s.box(-17.1,-15.5,-14.7,4.0,3.0,3.42,mat='roof')
    for u in (-15,-12,-9,-6,-3,-1.3): s.column(u,-16.15,0,3.0,r=0.17)
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    for v in (-10,8): s.chimney(-8.2,v,8.5,10.7,w=0.68,mat='wall')
    s.band(-15.5,-1.0,-14.7,12.8,6.2,6.6,mat='trim',off=0.11); s.band(-15.5,-1.0,-14.7,12.8,0,0.6,mat='trim',off=0.07)
    for v in (-13,-9,-5,-1,3): s.column(-16.9,v,0,3.0,r=0.17)
    s.rail(((-15,-16.15),(-1.3,-16.15)),0.15,1.05,n=34); s.rail(((-16.9,-13),(-16.9,3)),0.15,1.05,n=34)
    s.band(-1.0,16.9,-14.7,0.1,4.85,5.2,mat='trim',off=0.11); s.band(-1.0,16.9,-14.7,0.1,0,0.6,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/ridge 9.6m from 2 stories; Overture height 8.4m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
