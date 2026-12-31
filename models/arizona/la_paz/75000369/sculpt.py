#!/usr/bin/env python3
"""Parker Jail (75000369), N side of Agency Rd. in Pop Harvey Park, Parker.
Evidence: 1914 cement-block jail 24x30 ft, two cells + office, blocks moulded to resemble rough stone, gabled-hip wood-shingle roof, barred cell windows (two per cell), three office windows, plain lintels, one cement step to only door, originally grey (white paint 1940s). Photo viewed.
MATCH: score 38.9, dist 1.1 m, area 80.4 m2, margin 17.9; footprint 10.3x7.8 m fits documented 9.1x7.3 m. Identity high.
Frame: u width 9.6 m at 26.0 deg, v depth 7.6 m, centre offset (0,0) from footprint anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75000369"; NAME="Parker Jail"; GERS="452c4fdd-f0ff-4c4d-aa0c-58a8d88b758b"
ANG=26.0; EAVE=3.4; TOTAL=5.2; W=9.6; D=7.6; OU=0; OV=0
WALL=[0.78, 0.76, 0.72, 1]; ROOF=[0.32, 0.27, 0.24, 1]; ACCENT=[0.22, 0.22, 0.24, 1]; TEXTURE="ashlar"
ANCHOR=(-114.29499193,34.14850562)
FOOTPRINTS=[
 {'gersId': '452c4fdd-f0ff-4c4d-aa0c-58a8d88b758b', 'version': 1, 'outline': [[-114.2950608, 34.1485171], [-114.2950232, 34.1484535], [-114.294923, 34.1484942], [-114.2949607, 34.1485577], [-114.2950608, 34.1485171]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003995b146e2925cc0c9b2bb9b02134140ece3fca8e1925cc006bd378600134140a5f5b704e0925cc0a652a2db01134140bd06d8a2e0925cc0d4884ff0031341403995b146e2925cc0c9b2bb9b02134140",-114.29499193,34.14850562)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((OU-W2,OV+D2),(OU+W2,OV+D2)); Bk=((OU+W2,OV-D2),(OU-W2,OV-D2))
Lf=((OU-W2,OV-D2),(OU-W2,OV+D2)); Rt=((OU+W2,OV+D2),(OU+W2,OV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=2.4,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.5,1.1,0.2,2.6,'door'); s.win(F,0.22,0.85,1.2,2.7); s.win(F,0.78,0.85,1.2,2.7)
    for t in (0.2,0.5,0.8): s.win(Bk,t,0.8,1.3,2.6)
    s.win(Lf,0.35,0.7,1.5,2.5); s.win(Lf,0.7,0.7,1.5,2.5)
    s.win(Rt,0.5,0.8,1.3,2.6)
    # Stage 3: materials/refinement
    s.chimney(-1.8,0,4.4,6.1,0.55)
    s.band(-W2,W2,-D2,D2,3.15,3.4,mat='trim',off=0.05)
    s.steps(F,0.5,w=1.6,top=0.25,n=1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4 m/total 5.2 m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
