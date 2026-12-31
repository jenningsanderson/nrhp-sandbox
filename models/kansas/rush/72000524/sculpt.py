#!/usr/bin/env python3
"""Rush County Courthouse (72000524), 715 Elm St., La Crosse.
Evidence read/viewed: NPS nomination Section 7 + photos embedded in Text PDF / Photos PDF (see README). 1888-era two-story reddish-brown face-brick courthouse, full basement, 4-ft rough limestone water table, generally rectangular plan; SE semicircular tower to roof line with steep cone roof + ornamental spire; NE square tower above roof line, now flat-topped (steep hip removed), arched openings + recessed circular decorations at top; projecting central-east entrance above roof line ending in gable, stone stairs, semicircular ornamental stone arch; hip roof with two ridge heights, shingle covered; wide multi-pane semicircular-arched windows on entrance wall + NE tower second floor, other windows rectangular with stone sills/lintels integrated in stone belt line. Photos: east facade + north side viewed.
MATCH: Chosen score 58.8, dist 6.2 m, area 471.3 m2, name-sim 1.00 'Rush County Courthouse', margin 55.0 over 161.4 m2 neighbour. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 27.4m at 0.0deg, v depth 20.1m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72000524"; NAME="Rush County Courthouse"; GERS="01ec16d0-d414-4531-b9ba-48521a6195c1"
ANG=0.0; EAVE=8.5; TOTAL=11.5; W=27.4; D=20.1
WALL=[0.55,0.32,0.26,1]; ROOF=[0.45,0.42,0.40,1]; ACCENT=[0.78,0.72,0.62,1]; TEXTURE="brick"
ANCHOR=(-99.31138478571428,38.53023674999999)
FOOTPRINTS=[
 {'gersId': '01ec16d0-d414-4531-b9ba-48521a6195c1', 'version': 2, 'outline': [[-99.3114997, 38.5303121], [-99.3115731, 38.5303121], [-99.311573, 38.5301358], [-99.3114769, 38.5301358], [-99.3114769, 38.5301484], [-99.3112736, 38.5301485], [-99.3112736, 38.5301961], [-99.311259, 38.5301961], [-99.311259, 38.5302485], [-99.3112783, 38.5302485], [-99.3112784, 38.5303178], [-99.3113329, 38.5303178], [-99.3113329, 38.5302985], [-99.3114997, 38.5302985], [-99.3114997, 38.5303121]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000af0d709cefd358c028165344e14343400eb44cd0f0d358c028165344e14343404354e1cff0d358c02ab8697ddb43434068bdce3cefd358c02ab8697ddb43434068bdce3cefd358c06c031ce7db434340ed061be8ebd358c001c3f2e7db434340ed061be8ebd358c0befb3e77dd4343407c65deaaebd358c0befb3e77dd4343407c65deaaebd358c06420cf2edf434340169dd1fbebd358c06420cf2edf434340e1fc3cfcebd358c04bbe2374e1434340ceead3e0ecd358c04bbe2374e1434340ceead3e0ecd358c0164f3dd2e0434340af0d709cefd358c0164f3dd2e0434340af0d709cefd358c028165344e1434340",-99.31138478571428,38.53023674999999)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-14.0,9.0,-9.0,7.0,0,8.5); s.roof_hip(-14.0,9.0,-9.0,7.0,8.5,11.0,inset=5.0,over=0.35)
    s.walls(9.0,11.2,-4.0,1.0,0,9.5); s.roof_gable(9.0,11.2,-4.0,1.0,9.5,12.0,axis='u',over=0.3)
    s.walls(4.5,9.5,5.0,9.2,0,11.0); s.box(4.3,9.7,4.8,9.4,11.0,11.3,mat='roof')  # NE tower, flat top as now
    s.cyl(9.0,-7.0,3.0,0,8.5); s.cone(9.0,-7.0,3.4,8.5,11.5)  # SE semicircular tower + cone
    # Stage 2: openings/features
    E=((11.2,-4.0),(11.2,1.0)); E2=((9.0,1.0),(9.0,5.0)); NE=((9.5,5.0),(9.5,9.2)); NN=((9.5,9.2),(4.5,9.2))
    N=((4.5,7.0),(-14.0,7.0)); S=((-14.0,-9.0),(6.0,-9.0)); Wd=((-14.0,7.0),(-14.0,-9.0))
    s.win(E,0.5,1.8,1.2,4.2,'arch'); s.win(E,0.5,1.6,5.2,7.8,'arch')
    for t in (0.3,0.7): s.win(E2,t,1.1,1.6,4.0,'arch'); s.win(E2,t,1.1,5.0,7.6,'arch')
    for t in (0.25,0.5,0.75): s.win(NE,t,0.9,5.0,7.6,'arch'); s.win(NE,t,0.8,8.8,10.5,'arch')
    for t in (0.3,0.7): s.win(NN,t,0.8,8.8,10.5,'arch')
    for t in (0.12,0.3,0.48,0.66,0.84):
        s.win(N,t,1.0,1.8,4.2); s.win(N,t,1.0,5.2,7.6)
        s.win(S,t,1.0,1.8,4.2); s.win(S,t,1.0,5.2,7.6)
    for t in (0.25,0.5,0.75): s.win(Wd,t,1.0,1.8,4.2); s.win(Wd,t,1.0,5.2,7.6)
    # Stage 3: materials/refinement
    s.band(-14.0,9.0,-9.0,7.0,0,1.2,mat='accent',off=0.1)  # limestone water table
    s.band(-14.0,9.0,-9.0,7.0,4.55,4.85,mat='accent',off=0.08)  # stone belt line
    s.band(4.5,9.5,5.0,9.2,10.55,10.9,mat='accent',off=0.08)
    s.win(NE,0.5,0.7,9.6,10.3,'disc')  # circular tower decoration
    s.column(9.0,-7.0,11.5,12.6,0.06,mat='accent')  # SE spire finial
    s.steps(E,0.5,w=2.6,top=1.2,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main hip-roofed brick block + projecting gabled east entrance + flat-topped NE square tower + SE round tower with cone/spire. Eave 8.5 m (basement+2 stories, Overture height 8.90 m), total 11.5 m cone (entrance gable 12.0).",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
