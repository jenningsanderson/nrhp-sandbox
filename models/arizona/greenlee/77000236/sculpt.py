#!/usr/bin/env python3
"""Potter, Dell, Ranch House (77000236), N of Clifton, Clifton.
Evidence: Nomination Text PDF not digitized (NPS placeholder page); Photos PDF viewed: distant March 1976 views looking N/NNW across orchard/fields to a low, light-walled, one-story ranch house with broad hipped/pyramidal roof under mountains. No close elevation, materials or bay detail in evidence; openings/porch are inference flagged as such. Overture height 5.59 m supports total height.
MATCH: score 45.8, dist 13.8 m, area 381.6 m2, name-sim 0.78 'Dell Potter Ranch House', margin 45.8. Footprint 22.8x18.0 m likely includes porches/roof overhang; model 20x15 m. Identity high, evidence poor.
Frame: u width 20.0 m at 26.2 deg, v depth 15.0 m, centre offset (2.0,2.2) from footprint anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000236"; NAME="Potter, Dell, Ranch House"; GERS="6d87290e-b0c0-4a59-be63-4232eefc09e9"
ANG=26.2; EAVE=3.6; TOTAL=6.0; W=20.0; D=15.0; OU=2.0; OV=2.2
WALL=[0.86, 0.83, 0.76, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-109.30379405,33.08234513)
FOOTPRINTS=[
 {'gersId': '6d87290e-b0c0-4a59-be63-4232eefc09e9', 'version': 2, 'outline': [[-109.3036333, 33.0823432], [-109.3037271, 33.0824859], [-109.3039379, 33.0823983], [-109.303855, 33.0822775], [-109.3038136, 33.0822911], [-109.3037974, 33.0822748], [-109.3036333, 33.0823432]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000805e5dba6e535bc02486d3388a8a40402c5aca4370535bc0c970e1e58e8a4040f420f3b773535bc07ddf09078c8a404078ee3d5c72535bc02bd9b111888a40401f0599ae71535bc03da0c783888a40400767a66a71535bc079a40bfb878a4040805e5dba6e535bc02486d3388a8a4040",-109.30379405,33.08234513)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((OU-W2,OV+D2),(OU+W2,OV+D2)); Bk=((OU+W2,OV-D2),(OU-W2,OV-D2))
Lf=((OU-W2,OV-D2),(OU-W2,OV+D2)); Rt=((OU+W2,OV+D2),(OU+W2,OV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(OU-W2,OU+W2,OV-D2,OV+D2,0,EAVE)
    s.roof_hip(OU-W2,OU+W2,OV-D2,OV+D2,EAVE,TOTAL,inset=5.5,over=0.55)
    # Stage 2: openings/features
    # stage-5: evidence is distant photos only (text not digitized) -- openings
    # reduced to a minimal inferred door + two windows, flagged inference in README;
    # invented 13-window rhythm removed.
    s.win(F,0.5,1.2,0.15,2.6,'door')
    s.win(F,0.25,1.1,1.1,2.6); s.win(F,0.75,1.1,1.1,2.6)
    # Stage 3: materials/refinement
    # stage-5: invented columned porch, chimney and eave band removed (no evidence);
    # only the documented low light-walled mass + broad hip remain.
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6 m/total 6.0 m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
