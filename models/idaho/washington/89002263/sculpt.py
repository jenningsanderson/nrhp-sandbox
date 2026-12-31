#!/usr/bin/env python3
"""Jewell Building (89002263), 15 N. Superior, Cambridge, Idaho.
Evidence read/viewed: One-story timber commercial building 82x40 ft facing southeast, tall stepped false front two units (taller 26 ft, shorter 17 ft) with decorative brackets under protruding cornice, vertical paneling, transom windows, double door flanked by 80x84in picture windows plus another picture window/single door with transoms, 8/12 front gable roof and 5/12 wing roof corrugated metal painted, shiplap siding, no NE openings, sliding door SW, rear service entrances. Photo front with MUSEUM sign (lettering not modelled).
MATCH: Chosen candidate 0 score 36.9 (>=34) dist 3.1m area 348.8m2 name 'Cambridge Museum' 14.0x25.6m vs documented 12.2x25.0m, margin 15.2. No duplicate GERS.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 48deg (front facade at low v), v inward.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89002263"; NAME='Jewell Building'; GERS="eff5b9f7-b728-4c17-a59b-1aeba0d1c8ef"
ANG=48; EAVE=5.2; TOTAL=7.9
WALL=[0.84, 0.82, 0.78, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="wood"
ANCHOR=(-116.676789175,44.571991425)
FOOTPRINTS=[
 {'gersId': 'eff5b9f7-b728-4c17-a59b-1aeba0d1c8ef', 'version': 1, 'outline': [[-116.6768485, 44.5721145], [-116.6769663, 44.5720236], [-116.6767298, 44.5718683], [-116.6766121, 44.5719593], [-116.6768485, 44.5721145]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000030f65e7c512b5dc0a088450c3b494640a0bf756a532b5dc02545bf1138494640a2ce818a4f2b5dc03f0ffffa32494640fc64d69c4d2b5dc050125cf63549464030f65e7c512b5dc0a088450c3b494640",-116.676789175,44.571991425)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.0,1.5,-12.8,12.8,0,4.6)
    s.roof_gable(-7.0,1.5,-12.8,12.8,4.6,6.9,axis='v',over=0.3)  # roof lowered behind false front
    s.walls(1.5,7.0,-12.8,12.8,0,3.8)
    s.roof_gable(1.5,7.0,-12.8,12.8,3.8,5.0,axis='v',over=0.3)
    s.box(-7.0,1.5,-13.65,-12.8,0,7.92,mat='wall')  # tall stepped false front 26 ft, real depth
    s.box(1.5,7.0,-13.65,-12.8,0,5.18,mat='wall')  # shorter unit 17 ft
    s.win(((-7.0,-13.65),(7.0,-13.65)),0.300,1.8,0.2,3.0,'door')
    s.win(((-7.0,-13.65),(7.0,-13.65)),0.107,2.0,0.7,2.9,'rect')
    s.win(((-7.0,-13.65),(7.0,-13.65)),0.514,2.0,0.7,2.9,'rect')
    s.win(((-7.0,-13.65),(7.0,-13.65)),0.729,2.0,0.7,2.9,'rect')
    s.win(((-7.0,-13.65),(7.0,-13.65)),0.914,1.1,0.2,3.0,'door')
    s.win(((-7.0,-13.65),(7.0,-13.65)),0.300,5.5,3.6,4.5,'rect')
    s.win(((7.0,12.8),(-7.0,12.8)),0.357,1.8,0.2,2.8,'door')
    s.win(((7.0,12.8),(-7.0,12.8)),0.750,1.1,0.2,2.8,'door')
    s.band(-7.0,1.5,-13.65,-12.8,7.45,7.85)
    s.band(1.5,7.0,-13.65,-12.8,4.8,5.15)
    s.brackets(((-7.0,-13.1),(1.5,-13.1)),7.45,n=7)
    s.brackets(((1.5,-13.1),(7.0,-13.1)),4.8,n=5)
    # stage-5 judge fix
    for tt in (0.107,0.514,0.729):  # 80x84in picture windows + transoms, enlarged
        s.win(((-7.0,-13.65),(7.0,-13.65)),tt,2.03,0.45,2.58,'rect'); s.win(((-7.0,-13.65),(7.0,-13.65)),tt,2.03,2.78,3.42,'rect')
    s.win(((-7.0,-13.65),(7.0,-13.65)),0.914,1.15,2.78,3.42,'rect')
    for u in (-6.2,-4.6,-3.0,-1.4,0.2,0.9): s.box(u-0.07,u+0.07,-13.78,-13.65,3.7,7.35,mat='trim')  # vertical paneling
    for u in (2.3,3.9,5.5,6.6): s.box(u-0.07,u+0.07,-13.78,-13.65,3.7,4.75,mat='trim')
    s.band(-7.0,1.5,-13.65,-12.8,7.5,7.92,mat='trim',off=0.18); s.band(1.5,7.0,-13.65,-12.8,4.78,5.18,mat='trim',off=0.18)
    s.brackets(((-7.0,-13.8),(1.5,-13.8)),7.5,n=9); s.brackets(((1.5,-13.8),(7.0,-13.8)),4.78,n=6)
    s.win(((-7.0,-12.8),(-7.0,12.8)),0.35,1.7,0.2,2.8,'door')  # SW sliding door; NE side left blank per nomination
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 7.9m from nomination form, documented dimensions and photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
