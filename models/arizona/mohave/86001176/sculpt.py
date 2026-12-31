#!/usr/bin/env python3
"""White, Dr. Toler R., House (86001176), 509 Spring St., Kingman.
Evidence: 1916 Dr Toler R. White House, Bungalow, 1 story 55x40ft, adobe with stucco sheathing, low-pitch gable asphalt roof open eaves, 2/2 and 1/1 double-hung plus plate-glass concrete triplet windows, single central door offset to west of porch, partial porch on tapered columns, concrete steps/floor; only adobe bungalow in Kingman (inventory pp.1-2, photo NE). Text not digitized.
MATCH: score34.1 d5.9m area257.1 margin15.4; footprint deeper than plan (addition), model main block. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.3m at -14.4deg, v depth 12.2m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001176"; NAME='White, Dr. Toler R., House'; GERS="945c58a2-2e2f-4bfe-9644-f108f9ffb51a"
ANG=-14.36; EAVE=3.3; TOTAL=5.2; W=16.0; D=12.2; CU=0.0; CV=0.0
WALL=[0.78, 0.64, 0.47, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="stucco"
ANCHOR=(-114.05052803,35.19172205)
FOOTPRINTS=[
 {'gersId': '945c58a2-2e2f-4bfe-9644-f108f9ffb51a', 'version': 2, 'outline': [[-114.0504254, 35.1918185], [-114.0505783, 35.1918503], [-114.0506212, 35.1917124], [-114.0505968, 35.1917073], [-114.0506038, 35.1916848], [-114.0505852, 35.1916809], [-114.0505919, 35.1916593], [-114.050514, 35.1916431], [-114.0505072, 35.1916647], [-114.0504955, 35.1916622], [-114.0504699, 35.1917444], [-114.0504498, 35.1917402], [-114.0504254, 35.1918185]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000d0f8742b3a835cc0462234828d984140c918c4ac3c835cc0281df68c8e984140fe9eb3603d835cc06c1e2c088a98414010525cfa3c835cc0c5f363dd899841406a83b8173d835cc0f591a5208998414058eab4c93c835cc04962eeff8898414052fccee53c835cc0b4bcbc4a889841405f7f129f3b835cc08580d7c2879841409a0d8d823b835cc0192609788898414017467a513b835cc09170106388984140ac7b1ae63a835cc077989b148b984140be45cc913a835cc00c2a60f18a984140d0f8742b3a835cc0462234828d984140",-114.05052803,35.19172205)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (gable_u roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features on modelled walls (front bays [0.2, 0.8], door t=0.42, 3 side bays/floor)
    s.win(F,0.2,0.95,1.00,2.70,'rect')
    s.win(F,0.8,0.95,1.00,2.70,'rect')
    s.win(Lf,0.25,0.9,1.00,2.70,'rect')
    s.win(Lf,0.50,0.9,1.00,2.70,'rect')
    s.win(Lf,0.75,0.9,1.00,2.70,'rect')
    s.win(Rt,0.25,0.9,1.00,2.70,'rect')
    s.win(Rt,0.50,0.9,1.00,2.70,'rect')
    s.win(Rt,0.75,0.9,1.00,2.70,'rect')
    s.win(Bk,0.3,0.9,1.00,2.70,'rect'); s.win(Bk,0.7,0.9,1.00,2.70,'rect')
    s.win(F,0.42,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-6.07,0.93,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-5.82,V1+1.75,0.28,3.15,0.13)
    s.column(-3.66,V1+1.75,0.28,3.15,0.13)
    s.column(-1.49,V1+1.75,0.28,3.15,0.13)
    s.column(0.68,V1+1.75,0.28,3.15,0.13)
    s.box(-6.32,1.18,V1-0.2,V1+2.25,3.15,3.4299999999999997,mat='roof')  # porch roof
    s.steps(F,0.42,w=2.2,top=0.35,n=2)
    s.chimney(CU+4,CV,4.4,5.9,0.6)
    s.brackets(F,3.2,n=8)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): width toward 55ft plan, plate-glass triplet windows, tapered columns on pedestals on partial porch
    for _t in (0.66,0.76,0.86): s.win(F,_t,1.15,0.85,2.8,'rect')  # plate-glass concrete triplet windows
    for _u in (0.68,0.76,0.86): pass
    for _u in (-5.82,-3.66,-1.49,0.68):
        s.box(_u-0.4,_u+0.4,V1+1.36,V1+2.14,0.28,1.12,mat='accent'); s.box(_u-0.18,_u+0.18,V1+1.57,V1+1.93,1.12,3.15,mat='trim')  # tapered partial-porch columns
    s.brackets(F,3.22,n=10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 5.2m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
