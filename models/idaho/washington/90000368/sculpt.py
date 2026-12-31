#!/usr/bin/env python3
"""Salubria Lodge No. 31 (90000368), 85 W. Central St., Cambridge, Idaho.
Evidence read/viewed: Rectangular two-story front-gabled lodge 76x28 ft, lower stucco poured-concrete story with small square windows four each east/west, centered enclosed gabled entrance porch with wide overhanging steep roof/white bargeboards/struts flanked by small square windows, red-brick upper story, string courses uniting ten tall arched double-hung windows around three sides (front two colored glass with Masonic emblem), steep metal-covered roof, wide flat bargeboard/five diagonal brackets, shingled front gable with white brackets/two louvered vents, one rear opening. Photo from southwest.
MATCH: Chosen candidate 0 score 38.6 (>=34) dist 1.4m area 268.5m2 10.7x25.2m vs documented 8.5x23.2m incl porch, margin 10.2. No duplicate GERS.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -42deg (front facade at low v), v inward.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90000368"; NAME='Salubria Lodge No. 31'; GERS="beb2f3fe-e9a9-487e-9c19-902374b9fa0b"
ANG=-42; EAVE=6.4; TOTAL=10.4
WALL=[0.56, 0.28, 0.21, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.676594800,44.573082850)
FOOTPRINTS=[
 {'gersId': 'beb2f3fe-e9a9-487e-9c19-902374b9fa0b', 'version': 2, 'outline': [[-116.6767509, 44.5730297], [-116.6766498, 44.572966], [-116.6764387, 44.573136], [-116.6765398, 44.5731997], [-116.6767509, 44.5730297]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000078c201e34f2b5dc07f918609594946401476f63a4e2b5dc027dc2bf356494640ec8f8bc54a2b5dc083143c855c49464050dc966d4c2b5dc0dcc9969b5e49464078c201e34f2b5dc07f91860959494640",-116.676594800,44.573082850)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.35,5.35,-11.0,12.6,0,3.3,mat='trim')  # lower stucco storey, distinct
    s.walls(-5.35,5.35,-11.0,12.6,3.3,6.4,mat='wall')  # red-brick upper storey
    s.roof_gable(-5.35,5.35,-11.0,12.6,6.4,10.4,axis='v',over=0.35,gable='roof')  # shingled front gable
    s.walls(-2.2,2.2,-13.6,-10.5,0,3.4,mat='trim')
    s.roof_gable(-2.2,2.2,-13.6,-10.5,3.4,5.2,axis='v',over=0.35)
    s.win(((-2.2,-13.6),(2.2,-13.6)),0.500,1.3,0.2,2.8,'door')
    s.win(((-5.35,-11.0),(5.35,-11.0)),0.164,0.9,1.2,2.2,'rect')
    s.win(((-5.35,-11.0),(5.35,-11.0)),0.836,0.9,1.2,2.2,'rect')
    s.win(((-5.35,-11.0),(5.35,-11.0)),0.276,1.1,3.8,6.1,'arch')
    s.win(((-5.35,-11.0),(5.35,-11.0)),0.724,1.1,3.8,6.1,'arch')
    s.win(((5.35,-11.0),(5.35,12.6)),0.212,1.1,3.8,6.1,'arch')
    s.win(((5.35,-11.0),(5.35,12.6)),0.424,1.1,3.8,6.1,'arch')
    s.win(((5.35,-11.0),(5.35,12.6)),0.636,1.1,3.8,6.1,'arch')
    s.win(((5.35,-11.0),(5.35,12.6)),0.847,1.1,3.8,6.1,'arch')
    s.win(((-5.35,12.6),(-5.35,-11.0)),0.212,1.1,3.8,6.1,'arch')
    s.win(((-5.35,12.6),(-5.35,-11.0)),0.424,1.1,3.8,6.1,'arch')
    s.win(((-5.35,12.6),(-5.35,-11.0)),0.636,1.1,3.8,6.1,'arch')
    s.win(((-5.35,12.6),(-5.35,-11.0)),0.847,1.1,3.8,6.1,'arch')
    s.win(((5.35,-11.0),(5.35,12.6)),0.212,0.8,1.2,2.1,'rect')
    s.win(((5.35,-11.0),(5.35,12.6)),0.424,0.8,1.2,2.1,'rect')
    s.win(((5.35,-11.0),(5.35,12.6)),0.636,0.8,1.2,2.1,'rect')
    s.win(((5.35,-11.0),(5.35,12.6)),0.847,0.8,1.2,2.1,'rect')
    s.win(((-5.35,12.6),(-5.35,-11.0)),0.212,0.8,1.2,2.1,'rect')
    s.win(((-5.35,12.6),(-5.35,-11.0)),0.424,0.8,1.2,2.1,'rect')
    s.win(((-5.35,12.6),(-5.35,-11.0)),0.636,0.8,1.2,2.1,'rect')
    s.win(((-5.35,12.6),(-5.35,-11.0)),0.847,0.8,1.2,2.1,'rect')
    s.band(-5.35,5.35,-11.0,12.6,3.15,3.45)
    s.band(-5.35,5.35,-11.0,12.6,3.65,3.85)
    s.brackets(((-5.35,-11.2),(5.35,-11.2)),6.4,n=5)
    s.steps(((-2.2,-13.6),(2.2,-13.6)),0.500,w=2.4,top=0.3,n=4)
    # stage-5 judge fix
    for u in (-1.5,1.5): s.box(u-0.42,u+0.42,-11.16,-11.0,7.5,8.55,mat='trim')  # louvered gable vents
    for u in (-4.4,-2.2,0,2.2,4.4): s.box(u-0.11,u+0.11,-11.3,-11.0,5.85,6.45,mat='trim')  # diagonal-bracket row / bargeboard
    s.box(-5.5,5.5,-11.22,-11.05,6.35,6.62,mat='trim')  # wide flat bargeboard
    s.band(-5.35,5.35,-11.0,12.6,3.3,3.62,mat='trim',off=0.14)  # string course at stucco/brick break
    s.win(((-5.35,12.6),(5.35,12.6)),0.5,1.0,1.2,2.6,'rect')  # one rear opening
    for u in (-3.4,3.4): s.box(u-0.1,u+0.1,-13.75,-13.6,2.6,3.5,mat='trim')  # porch struts
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 10.4m from nomination form, documented dimensions and photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
