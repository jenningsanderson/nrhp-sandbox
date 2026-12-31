#!/usr/bin/env python3
"""Willard Manufacturing Company Building (06001116), St. Albans, Franklin County, VT.
Evidence: 1896 large flat-roofed two-story timber industrial building, limestone foundation, novelty siding under aluminium (Section 7).
Evidence: Large 3/6/3 and 3/9 sash with transoms, rafter-tail cornice; east entrances/loading door, south elevation 34 bays.
Evidence: West corrugated/garage addition and north steel addition; Photos PDF placeholder, Text photo log only.
Match: confident: point-in footprint. Chosen 71688ec7-8b41-4229-bf3d-7bd488dd21eb score 90.0 dist 0.0m.
Footprint problem: merged/undersize: documented c.200x65ft block plus additions compressed into L footprint; long block + east addition modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 81.4 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 2.40 HELD): dense south bay rhythm, additions distinguished, limestone foundation, rafter-tail cornice, loading door and east entrances, aluminium siding."""
import sys
from pathlib import Path
REF="06001116"; NAME='Willard Manufacturing Company Building'; GERS="71688ec7-8b41-4229-bf3d-7bd488dd21eb"
ANG=81.4; EAVE=7.6; TOTAL=8.0
WALL=[0.72, 0.74, 0.72, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.13, 0.17, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-73.08612905555555, 44.81059981111111)
FOOTPRINTS=[
 {'gersId': '71688ec7-8b41-4229-bf3d-7bd488dd21eb', 'version': 1, 'outline': [[-73.0863071, 44.810532], [-73.0863243, 44.8104514], [-73.0859354, 44.8104095], [-73.0858571, 44.8107815], [-73.0859663, 44.8107917], [-73.0861714, 44.8106809], [-73.0861285, 44.8106377], [-73.0862321, 44.8105859], [-73.0862393, 44.8105277], [-73.0863071, 44.810532]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a00000068fa360e864552c0452e3883bf67464068565b56864552c0abff18dfbc674640652431f77f4552c0116f9d7fbb6746404828c7ae7e4552c0d5592db0c7674640b8c3cb78804552c023afbd05c86746406f360cd5834552c0f57e4864c46746403ab01c21834552c0cc33e5f9c26746406357a4d3844552c0a38c5d47c16746405148d7f1844552c04500265fbf67464068fa360e864552c0452e3883bf674640",-73.08612905555555,44.81059981111111)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-18.5,8.0,-18.3,-2.0,0,7.6)
    s.box(-18.5,8.0,-18.3,-2.0,7.6,8.0,mat='roof')
    s.walls(8.0,23.1,-18.3,-9.6,0,5.8,mat='trim')  # corrugated/steel additions vs main block
    s.box(8.0,23.1,-18.3,-9.6,5.8,6.2,mat='roof')
    W(((-18.5,-18.3),(8.0,-18.3)),[round((i+0.5)/17,3) for i in range(17)],1.0,1.0,3.4,'rect')  # dense south bays (34 documented, compressed plan)
    W(((8.0,-2.0),(-18.5,-2.0)),[0.036, 0.107, 0.179, 0.25, 0.321, 0.393, 0.464, 0.536, 0.607, 0.679, 0.75, 0.821, 0.893, 0.964],1.35,1.0,3.4,'rect')
    W(((-18.5,-2.0),(-18.5,-18.3)),[0.167, 0.5, 0.833],1.35,1.0,3.4,'rect')
    W(((8.0,-18.3),(8.0,-2.0)),[0.167, 0.5, 0.833],1.35,1.0,3.4,'rect')
    W(((-18.5,-18.3),(8.0,-18.3)),[round((i+0.5)/17,3) for i in range(17)],1.0,4.6,7.1,'rect')
    W(((8.0,-2.0),(-18.5,-2.0)),[0.036, 0.107, 0.179, 0.25, 0.321, 0.393, 0.464, 0.536, 0.607, 0.679, 0.75, 0.821, 0.893, 0.964],1.35,4.6,7.1,'rect')
    W(((-18.5,-2.0),(-18.5,-18.3)),[0.167, 0.5, 0.833],1.35,4.6,7.1,'rect')
    W(((8.0,-18.3),(8.0,-2.0)),[0.167, 0.5, 0.833],1.35,4.6,7.1,'rect')
    W(((8.0,-18.3),(23.1,-18.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.35,1.0,3.2,'rect')
    W(((23.1,-9.6),(8.0,-9.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.35,1.0,3.2,'rect')
    W(((8.0,-9.6),(8.0,-18.3)),[0.25, 0.75],1.35,1.0,3.2,'rect')
    W(((23.1,-18.3),(23.1,-9.6)),[0.25, 0.75],1.35,1.0,3.2,'rect')
    s.win(((8.0,-18.3),(8.0,-2.0)),0.5,1.25,0.25,2.85,'door')
    s.win(((23.1,-18.3),(23.1,-9.6)),0.5,3.2,0.25,3.6,'door')  # loading door, east
    s.win(((23.1,-18.3),(23.1,-9.6)),0.16,1.3,0.25,3.0,'door'); s.win(((23.1,-18.3),(23.1,-9.6)),0.84,1.3,0.25,3.0,'door')  # east entrances
    s.band(-18.5,8.0,-18.3,-2.0,7.25,7.6,mat='trim',off=0.09)
    s.band(-18.5,8.0,-18.3,-2.0,0,0.85,mat='trim',off=0.06)  # limestone foundation
    s.brackets(((-18.5,-18.3),(8.0,-18.3)),7.55,n=20); s.brackets(((8.0,-2.0),(-18.5,-2.0)),7.55,n=20)  # rafter-tail cornice
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/flat 8.0m; Overture height 9.5m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
