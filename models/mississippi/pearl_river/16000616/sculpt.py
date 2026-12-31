#!/usr/bin/env python3
"""Hermitage, The (16000616), 1 River Rd., Picayune.
Evidence: One-story Colonial Revival estate house, U-plan: 1858 hipped-slate-roof west block with full-width undercut gallery on eight square Tuscan posts, five bays of 6/9 shuttered windows; 1917 east wings forming courtyard with octagonal rooms/conical slate bay roofs at junctions; clapboard walls, brick foundation, wide cornice, pedimented courtyard gallery, brick chimney. Section 7 + embedded exterior Photos 1-4 viewed (Photos PDF placeholder). Pool house/gate/cemetery excluded.
MATCH: Score 45.4 dist 24.6m polygon-overlap 1.00, margin 43.0; 756.8m2 U-shaped footprint matches house+ wings. NRHP point is in courtyard/garden south of footprint, hence distance.
Frame: u width 44m at 0deg, v depth 34m, front facade at +v (unless build() notes otherwise).
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Stage-5 fix round addressing independent-judge largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF="16000616"; NAME='Hermitage, The'; GERS="5d9ae317-2aa9-4f7a-939b-a02710a212cb"
ANG=0; EAVE=4.4; TOTAL=7.0; W=38; D=27  # compact U inside footprint (was 44x34 m bars)
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.28, 0.3, 0.34, 1]; ACCENT=[0.45, 0.28, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-89.6931011,30.5427429)
FOOTPRINTS=[
 {'gersId': '5d9ae317-2aa9-4f7a-939b-a02710a212cb', 'version': 4, 'outline': [[-89.6930786, 30.5428533], [-89.6932854, 30.5429052], [-89.6933447, 30.5427297], [-89.6932359, 30.5427024], [-89.6932321, 30.5427139], [-89.6931564, 30.5426949], [-89.6931736, 30.5426438], [-89.6929808, 30.5425954], [-89.6929606, 30.542655], [-89.6930744, 30.5426836], [-89.6930398, 30.5427858], [-89.6929013, 30.542751], [-89.6928783, 30.5428191], [-89.6930736, 30.5428682], [-89.6930786, 30.5428533]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000ae2358665b6c56c09306126ff88a3e40d5f2b9c95e6c56c00ed4ced5fb8a3e40b7d672c25f6c56c061116855f08a3e4071ba1bfa5d6c56c0f175638bee8a3e4065822bea5d6c56c0a995534cef8a3e40d740a9ac5c6c56c0bc348f0dee8a3e40d69ccdf45c6c56c08e603eb4ea8a3e40613024cc596c56c0c5f53988e78a3e40a99a6a77596c56c0c9022670eb8a3e40786cba545b6c56c05713fa4fed8a3e40e3f49ac35a6c56c0b3bb9b02f48a3e40c7b6b17e586c56c00ddfc2baf18a3e40eba6391e586c56c0e7244a31f68a3e40256e5f515b6c56c0d4090d69f98a3e40ae2358665b6c56c09306126ff88a3e40",-89.6931011,30.5427429)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: compact U, octagons at courtyard junctions, undercut gallery hip.
    s.box(-20,-9,-13,13,0,0.5,mat='accent')                   # brick foundation under block/wings only
    s.box(-9,15,5,13,0,0.5,mat='accent'); s.box(-9,15,-13,-5,0,0.5,mat='accent')
    s.walls(-20,-9,-13,13,0.5,EAVE)                          # west main block 11x26 m
    s.roof_hip(-22.3,-9,-13.3,13.3,3.75,TOTAL,5,over=0.0)    # undercut gallery = hip continuation
    s.walls(-9,15,5,13,0.5,EAVE)                             # north wing 24x8 m
    s.roof_hip(-9,15,5,13,EAVE,6.4,3.5,over=0.35)
    s.walls(-9,15,-13,-5,0.5,EAVE)                           # south wing
    s.roof_hip(-9,15,-13,-5,EAVE,6.4,3.5,over=0.35)
    Fw=((-20,-13),(-20,13))
    for t in (0.12,0.31,0.5,0.69,0.88): s.win(Fw,t,1.25,0.9,3.7)
    for t in (0.25,0.5,0.75): s.win(((-9,13),(15,13)),t,1.15,1.0,3.6)       # north outer: three
    for t in (0.18,0.4,0.62,0.84): s.win(((-9,-13),(15,-13)),t,1.15,1.0,3.6) # south outer: four
    for seg in (((-9,5),(15,5)),((15,-5),(-9,-5))):          # courtyard faces: three each (documented)
        for t in (0.25,0.5,0.75): s.win(seg,t,1.15,1.0,3.6)
    for seg in (((15,13),(15,5)),((15,-13),(15,-5))):        # east wing ends: two each (documented)
        for t in (0.3,0.7): s.win(seg,t,1.15,1.0,3.6)
    s.win(((-9,-2),(-9,2)),0.5,1.5,0.2,3.4,'door')           # courtyard back-wall door
    for v in (-11.5,-8.2,-4.9,-1.6,1.6,4.9,8.2,11.5):       # eight square Tuscan gallery posts
        s.box(-22.05,-21.7,v-0.17,v+0.17,0,3.8,mat='trim')
    for sgn in (1,-1):                                       # octagonal junction rooms
        s.cyl(-7,sgn*10,3.6,0.5,EAVE,mat='wall',seg=8)
        s.cone(-7,sgn*10,3.95,EAVE,6.7,mat='roof',seg=8)     # conical slate bay roof
        s.column(-7,sgn*10,6.7,7.35,0.07,mat='accent')
        s.win(((-8.6,sgn*13.45),(-5.4,sgn*13.45)),0.5,1.2,1.0,3.6)
    s.roof_gable(-9,-6.3,-4,4,3.6,4.75,axis='u',over=0.12,mat='roof',gable='trim')  # pedimented courtyard gallery
    for v in (-3.2,3.2): s.column(-6.6,v,0,3.6,0.16)
    s.band(-20,-9,-13,13,4.05,4.4,mat='trim',off=0.07)       # wide cornice
    s.chimney(-11,9,5.6,7.4,0.8,mat='accent')
    for t in (0.12,0.31,0.5,0.69,0.88):                      # louvered shutters, west front
        s.box(-20.14,-20.02,-13+26*t-1.05,-13+26*t-0.68,0.9,3.7,mat='roof')
        s.box(-20.14,-20.02,-13+26*t+0.68,-13+26*t+1.05,0.9,3.7,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 7.0m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
