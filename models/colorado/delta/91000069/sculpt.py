#!/usr/bin/env python3
"""First Methodist Episcopal Church of Delta (91000069), 199 E. Fifth St., Delta, Colorado.
Evidence: NPS Section 7 + Photos viewed: light Delta brick + Windgate sandstone foundation/trim, rectangular sanctuary, three corner towers (SW/SE/NE), steep pyramid roof with gables N/E/S, low hip over west apse, crenelated semicircular east bay, arched stained glass, bell tower buttresses.
MATCH: score37.2 dist2.8 margin20.0 but footprint merged church+parsonage+wings (1537m2); church portion modelled within it, flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -2.5deg, W=26.0m D=24.0m centred CU=11.0 CV=2.0 (footprint extents); front facade E side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="91000069"; NAME='First Methodist Episcopal Church of Delta'; GERS="1c0e97dd-7a78-4278-adb1-df34bd199129"
ANG=-2.5; EAVE=7.5; TOTAL=13.5; W=26.0; D=24.0; CU=11.0; CV=2.0
WALL=[0.72, 0.58, 0.45, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.85, 0.78, 0.65, 1]; TEXTURE="brick"
ANCHOR=(-108.06987445454546,38.74074909090909)
FOOTPRINTS=[
 {'gersId': '1c0e97dd-7a78-4278-adb1-df34bd199129', 'version': 4, 'outline': [[-108.069897, 38.74066], [-108.069896, 38.740689], [-108.069608, 38.740679], [-108.0696, 38.740823], [-108.069643, 38.740824], [-108.06964, 38.740868], [-108.069795, 38.740874], [-108.069799, 38.740815], [-108.069909, 38.740819], [-108.069897, 38.741023], [-108.070001, 38.741027], [-108.07001, 38.740877], [-108.070003, 38.740877], [-108.070007, 38.740811], [-108.070135, 38.740815], [-108.070144, 38.740666], [-108.069994, 38.740661], [-108.070002, 38.740519], [-108.069958, 38.740517], [-108.069959, 38.740497], [-108.069675, 38.740487], [-108.069666, 38.740652], [-108.069897, 38.74066]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000017000000aa45443179045bc049ba66f2cd5e4340c287122d79045bc0e4c0abe5ce5e43408fe21c7574045bc0c0eac891ce5e43404df38e5374045bc0f38fbe49d35e43404dd9e90775045bc0c40b2252d35e4340959f54fb74045bc093533bc3d45e4340289b728577045bc0753a90f5d45e4340c992399677045bc070b1a206d35e43408c2c996379045bc0b2a03028d35e4340aa45443179045bc0ba4a77d7d95e4340fd6b79e57a045bc0fc3905f9d95e43402619390b7b045bc0e6adba0ed55e4340cde7dced7a045bc0e6adba0ed55e43406edfa3fe7a045bc02fc214e5d25e434084d382177d045bc070b1a206d35e4340ae80423d7d045bc02ba1bb24ce5e4340a33a1dc87a045bc01a36cafacd5e4340e529abe97a045bc087889b53c95e4340fd851e317a045bc0e690d442c95e4340e54350357a045bc09fe40e9bc85e43405396218e75045bc07c0e2c47c85e434029e9616875045bc0c6db4aafcd5e4340aa45443179045bc049ba66f2cd5e4340",-108.06987445454546,38.74074909090909)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Bk=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Lf=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Rt=((W2+CU,D2+CV),(-W2+CU,D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,8.0,over=0.35)
    for (tu,tv,th) in ((CU+W2-2.2,CV-D2+2.2,13.5),(CU+W2-2.2,CV+D2-2.2,11.0),(CU-W2+2.2,CV-D2+2.2,10.0)):
        s.walls(tu-2.2,tu+2.2,tv-2.2,tv+2.2,0,th-1.6)
        s.pyramid(tu,tv,2.5,2.5,th-1.6,th)
    # STAGE2 openings/features
    for t in (0.3,0.5,0.7):
        s.win(F,t,1.8,2.2,6.4,'gothic')
    s.win(F,0.12,1.5,0.4,3.4,'door'); s.win(F,0.88,1.5,0.4,3.4,'door')
    for seg in (Lf,Rt):
        for t in (0.3,0.55,0.8):
            s.win(seg,t,1.7,2.2,6.2,'gothic')
    for t in (0.35,0.65):
        s.win(Bk,t,1.6,2.4,5.8,'gothic')
    # STAGE3 materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,1.5,mat='trim',off=0.1)
    s.cyl(CU+W2+0.6,CV,3.2,0,3.6,mat='wall',seg=10)
    s.box(CU+W2-0.4,CU+W2+3.4,CV-3.4,CV+3.4,3.6,4.0,mat='trim')
    for dv in (-4.4,4.4):
        s.box(CU+W2-4.6,CU+W2-0.2,CV-D2-0.3,CV-D2+0.4,0,5.5,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.5m/total 13.5m (tower) from photo proportion; Overture height 4.67m is merged-outline artefact, not used.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
