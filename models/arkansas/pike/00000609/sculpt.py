#!/usr/bin/env python3
"""Jones General Store and Esso Station (00000609), AR 84 W., Langley.
Evidence: 1939 one-story fieldstone-clad Jones General Store/Esso Station, rectangular plan original rear projection, cast-concrete foundation, hipped asphalt-shingle roof, front (NE) car porch on three large square fieldstone columns concrete capitals, two symmetrically placed doors separated by pair of 2/2 double-hung windows flanked by window pairs, concrete lintels/sills, blank side elevations, rear two-light door, round millstone embedded near east corner of front. Section 7 read, rear/millstone photos viewed; no front photo in Text PDF (Photos PDF placeholder).
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 196.2m2, margin 87.4; irregular ML outline along NE-SW axis includes car porch/rear projection. Identity confident, outline simplified to body+porch.
Frame: u at -38deg from east, v=u+90. Anchor=footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="00000609"; NAME="Jones General Store and Esso Station"; GERS="cc7bb907-be43-4ecd-9dd5-93f7d5d26344"
ANG=-38; EAVE=3.5; TOTAL=5.4
WALL=[0.55, 0.48, 0.4, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.75, 0.72, 0.66, 1]; TEXTURE="stone"
ANCHOR=(-93.85092043333333, 34.311746533333334)
FOOTPRINTS=[{'gersId': 'cc7bb907-be43-4ecd-9dd5-93f7d5d26344', 'version': 4, 'outline': [[-93.8508225, 34.311814], [-93.8509619, 34.3118367], [-93.8509828, 34.3117493], [-93.8509402, 34.3117424], [-93.850956, 34.3116763], [-93.8508592, 34.3116605], [-93.8508225, 34.311814]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000dd0c37e0737657c0ac376a85e927414017a9e628767657c0a618d643ea27414058dd8f80767657c08406ac66e72741408276e2cd757657c06663ca2ce727414070952710767657c01ab84d02e52741400c60257a747657c03e7ac37de4274140dd0c37e0737657c0ac376a85e9274140",-93.85092043333333,34.311746533333334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-8,8,-6,4.5,0,3.5); s.roof_hip(-8,8,-6,4.5,3.5,5.4,5,over=0.55)
    s.walls(-3,3,-8.5,-6,0,3.0); s.roof_hip(-3,3,-8.5,-6,3.0,4.1,2,over=0.4)
    s.roof_hip(-8.5,8.5,4.5,9.0,3.6,4.6,5,over=0.3)
    # Stage 2: openings/features
    F=((-8,4.5),(8,4.5))
    s.win(F,0.30,1.1,0.1,2.6,'door'); s.win(F,0.70,1.1,0.1,2.6,'door')
    for t in (0.10,0.18,0.45,0.55,0.82,0.90): s.win(F,t,0.95,1.0,2.6)
    s.win(((-3,-8.5),(3,-8.5)),0.5,1.0,0.1,2.5,'door')
    # Stage 3: materials/refinement
    for u in (-7.6,0,7.6): s.box(u-0.45,u+0.45,8.2,9.1,0,3.6,mat='wall'); s.box(u-0.6,u+0.6,8.05,9.25,3.35,3.65,mat='accent')
    s.win(((-8,4.55),(8,4.55)),0.94,1.15,0.7,1.85,'disc')
    s.band(-8,8,-6,4.5,0.25,0.5,mat='accent',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 5.4m from nomination form, photo proportion and footprint scale; Overture height 3.044719934463501 not directly used.",photo_credit="NRHP nomination Text PDF photo pages")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
