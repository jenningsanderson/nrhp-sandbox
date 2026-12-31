#!/usr/bin/env python3
"""Pierson, Adrian, House (87001593), E. Sixth St. and US 89, Florence.
Evidence read/viewed: c.1912 Late Transitional house, inventory form in Photos PDF + Section 7: 1 story, 30x24 ft, adobe stucco, hip roof metal, exposed rafters, 1/1 wood double-hung windows, off-center wood-panel entry, no porch, stone foundation. Photo: low hip metal roof, plain stucco, chimney, north facade main.
MATCH: chosen GERS score 15.7 dist 24.3m area 52m2 margin 2.9 over next candidate; awaiting judge; identity_held strongly - score 15.7, nearest 24.3m, footprint 52m2 and only 4.3m deep vs 30x24ft (67m2) inventory, possible wrong/replaced building, assumptive nearest sculpted and flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 89.0deg, modelled extent 12.4x4.2m, front +v.
Openings are placed on modelled sub-rectangle walls, never on a bounding box.
Stage 5 fix (az4-3): remodelled as documented 30x24 ft low-hip house, dense regular 1/1 windows, off-center entry; identity_held strongly retained. Awaiting re-judge; held flags in README retained where identity/footprint remain in doubt.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="87001593"; NAME="Pierson, Adrian, House"; GERS="86b19fd6-d81e-4648-93eb-c478363b37f1"
ANG=89.00; EAVE=3.2; TOTAL=4.9; W=9.1; D=7.3
WALL=[0.85, 0.77, 0.63, 1]; ROOF=[0.62, 0.64, 0.64, 1]; ACCENT=[0.22, 0.26, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-111.3793776,33.0357694)
FOOTPRINTS=[
 {'gersId': '86b19fd6-d81e-4648-93eb-c478363b37f1', 'version': 4, 'outline': [[-111.3794015, 33.0357139], [-111.3793559, 33.0357133], [-111.3793537, 33.0358249], [-111.3793992, 33.0358255], [-111.3794015, 33.0357139]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006aa33a1d48d85bc09d41e84592844040db02f85d47d85bc020c4df409284404076c7bd5447d85bc0f5f00ae9958440403a08951348d85bc0726e13ee958440406aa33a1d48d85bc09d41e84592844040",-111.3793776,33.0357694)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: documented 30x24 ft (9.1x7.3 m) house centred on anchor,
    # not the 12.4x4.2 m shallow strip. Identity_held strongly retained.
    s.box(-4.75,4.75,-3.85,3.85,0,0.35,mat='trim')  # stone foundation
    s.walls(-4.55,4.55,-3.65,3.65,0.25,EAVE)
    s.roof_hip(-4.55,4.55,-3.65,3.65,EAVE,TOTAL,inset=2.7,over=0.55)  # low hip metal roof
    s.brackets(((-4.55,3.65),(4.55,3.65)),3.15,n=10)  # exposed rafters
    for t in (0.16,0.36,0.78): s.win(((-4.55,3.65),(4.55,3.65)),t,1.05,1.05,2.85)
    s.win(((-4.55,3.65),(4.55,3.65)),0.58,1.2,0.25,2.8,'door')  # off-center entry, no porch
    for t in (0.18,0.42,0.66,0.87): s.win(((-4.55,-3.65),(4.55,-3.65)),t,1.05,1.05,2.85)
    for t in (0.22,0.52,0.82):
        s.win(((-4.55,-3.65),(-4.55,3.65)),t,1.05,1.05,2.85)
        s.win(((4.55,-3.65),(4.55,3.65)),t,1.05,1.05,2.85)
    s.chimney(-2.2,-0.8,4.2,5.6,0.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 4.9m from nomination form, photo proportion and Overture height 3.1677615642547607.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
