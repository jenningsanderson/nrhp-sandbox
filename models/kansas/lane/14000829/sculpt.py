#!/usr/bin/env python3
"""Schwartz, Alexander & Anna, Farm (14000829), 57 E. Rd. 70, Dighton, Kansas.
Evidence: NPS nomination Section 7 + photographs embedded in Text PDF viewed
(east/south elevations); separate Photos PDF not digitized. Models the c.1928
contributing residence only (smokehouse, barn, windmill are separate resources,
flagged complex). Rectangular one-story Craftsman/Bungalow dwelling, hipped
corrugated-metal roof with exposed rafter tails, hollow-clay-tile walls clad in
ochre stucco over gray-stucco foundation band with exposed tile strip, faces
south; three-bay south facade, centered single-bay gable-roof entry porch
(tin roof, shingled temple pediment, paired tapered columns on stucco plinths),
tri-partite center arrangement flanking wood door, symmetrical 3/1 double-hung
windows; east facade enclosed gable porch + off-center door + undersized sash;
west facade two symmetrical 3/1 windows; north facade three bays (single,
paired, paired).
MATCH: chosen GERS score 90.0 point-in-footprint, dist 0.0 m, area 128.3 m2,
bbox 13.5x10.3 m, margin 84.8 over 62.4 m2 smokehouse-scale neighbour at
34.8 m (rejected: separate resource). Anchor = footprint ring vertex-mean,
never the NRHP point.
Frame: u east-ish (13.1 m) at -2.4 deg, v north (9.9 m), front facade at -v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="14000829"; NAME="Schwartz, Alexander & Anna, Farm"; GERS="aebd5b6d-22d0-432b-b793-6b0d8cbb045b"
ANG=-2.4; EAVE=3.4; TOTAL=5.5; W=13.1; D=9.9  # stage-5 lower hip ridge
WALL=[0.78,0.66,0.48,1]; ROOF=[0.62,0.64,0.65,1]; ACCENT=[0.30,0.24,0.18,1]; TEXTURE="stucco"
ANCHOR=(-100.3590751,38.3657898)
FOOTPRINTS=[
 {'gersId':'aebd5b6d-22d0-432b-b793-6b0d8cbb045b','version':4,'outline':[[-100.3591477,38.3658363],[-100.3591524,38.3657482],[-100.3590025,38.3657433],[-100.3589978,38.3658314],[-100.3591477,38.3658363]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c07ba246fc1659c0461850b9d32e4340ea11595afc1659c012c946d6d02e4340aa2b9fe5f91659c0951d2cadd02e43408095e8d1f91659c0c96c3590d32e4340c07ba246fc1659c0461850b9d32e4340",-100.3590751,38.3657898)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (one-story block, hipped metal roof)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=3.1,over=0.55)
    # STAGE2
    # Stage 2: openings -- documented 3/1 rhythm on all four facades
    s.win(F,0.5,1.05,0.12,2.35,"door")
    for t in (0.42,0.58): s.win(F,t,0.62,1.05,2.35)   # tri-partite narrow sash
    for t in (0.16,0.84): s.win(F,t,0.95,1.0,2.45)    # outer south windows
    for t in (0.3,0.7): s.win(Lf,t,0.95,1.0,2.45)     # west pair
    s.win(Bk,0.18,0.95,1.0,2.45)                      # north single
    for t in (0.44,0.56,0.78,0.9): s.win(Bk,t,0.8,1.0,2.45)  # north paired bays
    s.win(Rt,0.22,0.8,1.1,2.3); s.win(Rt,0.85,0.95,1.0,2.45)  # east sash
    s.win(Rt,0.62,1.0,0.12,2.3,"door")                # east off-center door
    # STAGE3
    # Stage 3: materials/refinement -- porches, foundation band, rafter tails
    s.band(-W2,W2,-D2,D2,0,0.5,mat="trim",off=0.07)  # stage-5 gray stucco foundation (not dark accent)
    # south entry porch: gable roof, temple pediment, paired columns on plinths
    # stage-5: large gabled porch rising above main eave on tall plinths
    s.box(-2.35,2.35,-D2-2.15,-D2,0,0.22,mat="trim")
    s.roof_gable(-2.35,2.35,-D2-2.15,-D2,3.55,4.7,axis="v",over=0.2,gable="trim")
    for u in (-2.0,-1.55,1.55,2.0):
        s.box(u-0.21,u+0.21,-D2-2.1,-D2-1.68,0.22,1.4,mat="wall")  # tall stucco plinth
        s.column(u,-D2-1.89,1.4,3.55,0.12,mat="trim")               # paired tapered columns
    # east enclosed porch (deteriorated in nomination; modelled enclosed)
    s.box(W2,W2+1.9,-2.7,1.5,0,2.9,mat="wall")  # stage-5 full east enclosed porch
    s.roof_gable(W2,W2+1.9,-2.7,1.5,2.9,3.95,axis="u",over=0.18)
    for t in (0.28,0.72): s.win(((W2+1.9,1.5),(W2+1.9,-2.7)),t,0.9,1.0,2.35)
    s.win(((W2,-2.7),(W2+1.9,-2.7)),0.5,0.85,1.0,2.35)
    s.brackets(F,EAVE-0.05,n=15); s.brackets(Bk,EAVE-0.05,n=15)
    s.brackets(Lf,EAVE-0.05,n=11); s.brackets(Rt,EAVE-0.05,n=11)  # rafter tails all elevations
    s.steps(F,0.5,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.0m from one-story bungalow photo proportion vs 13.1m facade; no Overture height.",photo_credit="NRHP nomination Text PDF photographs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
