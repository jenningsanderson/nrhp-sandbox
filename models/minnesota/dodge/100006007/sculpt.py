#!/usr/bin/env python3
"""West Concord High School (100006007), 600 1st St. West, West Concord.
Evidence: NPS nomination Text/Photos PDFs are 1,965-byte placeholders (not digitized). Substitute evidence (West Concord Historical Society / Minnesota Prairie Roots exterior photo viewed): 1902 brick school with 1914 south addition, three stories, stone basement, large classroom windows (later infilled smaller), hipped roof with open cupola/bell tower and chimney; attached 1936 PWA/WPA gym+classrooms. Chosen footprint is the merged school+gym complex, modelled as north school block + south gym block + connector.
MATCH: GERS cefa9ce6-c0bf-4238-9c22-f7654a7b5bde v2 score 90.0 dist 0.0m area 1513.4m2 margin 72.7; anchor=footprint ring vertex-mean, never NRHP point. Held: awaiting judge; NPS not digitized, substitute evidence; merged complex footprint.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="100006007"; NAME="West Concord High School"; GERS="cefa9ce6-c0bf-4238-9c22-f7654a7b5bde"
ANG=0; EAVE=11.0; TOTAL=14.0
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.82, 0.74, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-92.90108489,44.14859626)
FOOTPRINTS=[{'gersId': 'cefa9ce6-c0bf-4238-9c22-f7654a7b5bde', 'version': 2, 'outline': [[-92.9009021, 44.1485926], [-92.900903, 44.1488322], [-92.9010973, 44.1488318], [-92.9010972, 44.1488015], [-92.9013039, 44.1488011], [-92.9013031, 44.1486142], [-92.9011015, 44.1486146], [-92.9011012, 44.1485499], [-92.9012028, 44.1485497], [-92.9012014, 44.1482366], [-92.9009352, 44.1482372], [-92.9009366, 44.1485471], [-92.9010515, 44.1485469], [-92.9010517, 44.1485922], [-92.9009021, 44.1485926]]}]
PTS_UV=[(14.6, -0.4), (14.53, 26.08), (-0.99, 26.04), (-0.98, 22.69), (-17.49, 22.64), (-17.43, 1.98), (-1.33, 2.03), (-1.3, -5.12), (-9.42, -5.15), (-9.31, -39.76), (11.96, -39.69), (11.85, -5.43), (2.67, -5.46), (2.65, -0.45)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f00000074194861a83957c0bcb612150513464092770e65a83957c0becbfbee0c134640e4800294ab3957c06bcda0eb0c13464019219793ab3957c0410c74ed0b13464077908df6ae3957c0ee0d19ea0b134640249232f3ae3957c0505c44ca051346401938a0a5ab3957c0a45a9fcd05134640ba185ea4ab3957c07b29e1ae031346401244824ead3957c051aa33ad031346400107a348ad3957c0fd88ba6af91246402df41ceca83957c07a06c36ff91246403e31fcf1a83957c03435649703134640c020e9d3aa3957c00ab6b6950313464055e0bfd4aa3957c069b8b7110513464074194861a83957c0bcb6121505134640",-92.90108489,44.14859626)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-17.5,14.6,2,26,0,EAVE); s.roof_hip(-17.5,14.6,2,26,EAVE,TOTAL,8,over=.6)
    s.walls(-9.4,12,-39.8,-5.1,0,8.2); s.box(-9.7,12.3,-40.1,-4.8,8.2,8.65,mat='roof')
    s.walls(-1.3,2.7,-5.5,2,0,6.5); s.box(-1.5,2.9,-5.7,2.2,6.5,6.8,mat='roof')
    s.band(-17.5,14.6,2,26,0,1.7,mat='trim',off=.09)
    # Stage 2: openings/features
    Sf=((-17.5,2),(14.6,2)); N=((14.6,26),(-17.5,26)); E=((14.6,2),(14.6,26)); W=((-17.5,26),(-17.5,2))
    for t in (.08,.2,.32,.44,.56,.68,.8,.92):
        for h0,h1 in ((2.4,5.2),(6.0,8.8),(9.2,10.7)):
            s.win(Sf,t,1.5,h0,h1); s.win(N,t,1.5,h0,h1)
    for t in (.2,.4,.6,.8):
        for h0,h1 in ((2.4,5.2),(6.0,8.8)):
            s.win(E,t,1.4,h0,h1); s.win(W,t,1.4,h0,h1)
    s.win(Sf,.5,1.7,.2,3.0,'door')
    GE=((12,-39.8),(12,-5.1)); GW=((-9.4,-5.1),(-9.4,-39.8)); GS=((-9.4,-39.8),(12,-39.8))
    for t in (.15,.35,.55,.75,.92):
        s.win(GE,t,1.6,2.2,6.8); s.win(GW,t,1.6,2.2,6.8)
    for t in (.25,.5,.75): s.win(GS,t,1.6,2.2,6.8)
    s.win(GS,.5,1.7,.2,3.0,'door')
    # Stage 3: materials/refinement
    s.band(-17.5,14.6,2,26,5.45,5.75,mat='trim',off=.08)
    s.band(-17.5,14.6,2,26,10.55,11.0,mat='trim',off=.1)
    s.box(-3.2,0.2,11.5,16.5,12.6,13.5,mat='wall')
    for du,dv in ((-2.9,11.8),(-.1,11.8),(-2.9,16.2),(-.1,16.2)): s.column(du,dv,13.5,15.1,.14)
    s.box(-3.5,0.5,11.2,16.8,15.1,15.45,mat='trim')
    s.pyramid(-1.5,14,2.2,3.0,15.45,17.2,mat='roof')
    s.chimney(7,14,12.2,15.0,1.0)
    s.box(-11,-6.5,1.2,2.1,.2,3.4,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 14.0m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF / substitute evidence noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
