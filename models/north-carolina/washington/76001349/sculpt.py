#!/usr/bin/env python3
"""Rehoboth Methodist Church (76001349), Skinnersville.
Evidence: NPS PDFs not digitized. Substitute: SAH Archipedia detailed text --
1850-53 one-story temple-form Greek Revival frame church, weatherboard,
front-gable pedimented facade with dentil course, two bays wide x three deep,
pair of double French-door entrances with matching five-step stairs, two 6/6
windows above entrances, three tall 16/16 windows each side, low brick piers,
faces southwest. Roof covering/colour inferred.
MATCH: named exactly, score 50.7, dist 14.3 m, area 140.5 m2, margin 50.7.
Frame: ANG=172.7 derived from footprint polygon edges (172.4-173.0 / 82.2-83.6
deg, 11.6x12.4 m); u WNW along facade, v SSW, front (south gable end) at +v.
Stage-5 fix (judge J3): rotated from 135 deg (literal 'faces southwest') to the
polygon axis, widened 9.6->11.4 m to fill footprint, brick-toned foundation."""
import sys
from pathlib import Path
REF="76001349"; NAME="Rehoboth Methodist Church"; GERS="d6a3269d-7c2f-4b23-a3e2-a399c55af44a"
ANG=172.7; EAVE=5.4; TOTAL=8.0; W=11.4; D=12.2
WALL=[0.95,0.94,0.90,1]; ROOF=[0.38,0.36,0.34,1]; ACCENT=[0.20,0.24,0.22,1]; TEXTURE="wood"
ANCHOR=(-76.52263082,35.93941562)
FOOTPRINTS=[{'gersId':GERS,'version':2,'outline':[[-76.5225606, 35.9394638], [-76.5226843, 35.9394773], [-76.5227027, 35.9393671], [-76.5225757, 35.9393543], [-76.5225606, 35.9394638]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000067cb03a2712153c050638c5940f841407da8d9a8732153c0cd6acbca40f84140fa8106f6732153c01cb85e2e3df84140cc4b59e1712153c0b1edfec23cf8414067cb03a2712153c050638c5940f84140",*ANCHOR)
T,_th=uv_transform(ANG); W2,D2=W/2,D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def massing(s):
    s.walls(-W2,W2,-D2,D2,0,0.55,mat='roof')           # low brick piers (brown)
    s.walls(-W2,W2,-D2,D2,0.55,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.45)
def openings(s):
    for t in (0.28,0.72):                              # paired double doors + 6/6 above
        s.win(F,t,1.7,0.6,3.15,'door'); s.win(F,t,1.0,3.75,5.05)
    for seg in (Lf,Rt):                                # three 16/16 each side
        for t in (0.22,0.5,0.78): s.win(seg,t,1.15,1.25,4.55)
    s.win(Bk,0.5,1.15,1.6,4.4)
def refine(s):
    s.band(-W2,W2,-D2,D2,5.02,5.4,mat='trim',off=0.09)  # dentil/cornice band
    s.band(-W2,W2,-D2,D2,0.55,0.8,mat='trim',off=0.06)
    for t in (0.28,0.72):
        s.steps(F,t,w=2.0,top=0.6,n=5)
    s.win(F,0.5,0.8,6.15,7.15)                          # pediment vent (inferred)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 5.4m/total 8.0m inferred from temple form + tall side windows; Overture height 3.21m rejected as too low.",
 photo_credit="NPS PDFs not digitized; SAH Archipedia text")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
