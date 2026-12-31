#!/usr/bin/env python3
"""Eby, Tom, Storage Building (88000514), W of NM 61 and N of Eby Ranch Rd., Dwyer.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Rectangular stuccoed adobe single-file storage building (orig. house), corrugated metal hipped roof with gablets over original flat earthen roofs, windows bricked in 1972, 4 single doors each room, deep rooms. Photo 64 viewed: long blank facade, dark base band.
MATCH: Nearest 0.1m score 39.9 but 637m2 footprint is merged/oversize vs 40x60ft boundary; model at photo scale centred anchor, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 24m at 135deg, v depth 11m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88000514"; NAME='Eby, Tom, Storage Building'; GERS="315c1bee-2ee6-460f-94ed-f19af5adb5ec"
ANG=135; EAVE=3.6; TOTAL=5.0; W=18.5; D=12; CU=0; CV=0
WALL=[0.91, 0.88, 0.8, 1]; ROOF=[0.5, 0.48, 0.46, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE='stucco'
ANCHOR=(-107.86720094, 32.62872982)
FOOTPRINTS=[
 {'gersId': '315c1bee-2ee6-460f-94ed-f19af5adb5ec', 'version': 2, 'outline': [[-107.8672772, 32.6285268], [-107.8670761, 32.628687], [-107.867139, 32.628743], [-107.8670611, 32.6288051], [-107.8670818, 32.6288235], [-107.8670478, 32.6288505], [-107.8671021, 32.6288989], [-107.8672168, 32.6288076], [-107.8672402, 32.6288284], [-107.8673861, 32.6287122], [-107.8673272, 32.6286598], [-107.8673796, 32.628618], [-107.8672772, 32.6285268]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d00000041a43a7881f75ac06c54f190735040402b29c12c7ef75ac0ce35ccd078504040838593347ff75ac0624b8fa67a5040409008d7ed7df75ac06d077eaf7c5040403c7da9447ef75ac067bad7497d50404066440eb67df75ac060c9552c7e504040bf72ce997ef75ac0c5fe57c27f504040aca2e47a80f75ac0f6bc76c47c504040b2310add80f75ac0e465f2727d5040405220fd4083f75ac051cc30a4795040409abbf14982f75ac0aba7a0ec77504040edcdb92583f75ac0a6d6fb8d7650404041a43a7881f75ac06c54f19073504040',-107.86720094,32.62872982)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
W2=W/2; D2=D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.2,over=0.35)
    # Stage 2: openings/features
    for t in (0.25,0.5,0.75): s.win(F,t,0.95,1.35,2.45,'rect',mat='trim')  # bricked-in windows, faint on blank facade
    # Stage 6: documented 40x60 ft proportions; side/rear openings are
    # bricked-in panels only (no invented glazed windows).
    for t in (0.3, 0.7): s.win(Lf,t,1.0,1.25,2.5,'rect',mat='trim'); s.win(Rt,t,1.0,1.25,2.5,'rect',mat='trim')
    for t in (0.2, 0.5, 0.8): s.win(Bk,t,1.0,1.25,2.5,'rect',mat='trim')  # bricked-in rear panels
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0,0.55,mat='accent',off=0.05)  # dark base band in photo
    for t in (0.125,0.375,0.625,0.875): s.win(F,t,1.25,0.08,2.95,'door')  # four tall doors, EVENLY spaced (identity rhythm)
    s.dormer(0,D2-0.9,'S',4.15,w=0.8,h=0.72,depth=0.65)  # small roof gablet
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.6m from nomination form, photo proportion and footprint scale; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
