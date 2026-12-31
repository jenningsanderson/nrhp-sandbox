#!/usr/bin/env python3
"""Debs School (05000338), 2783 McManus Rd., Pagosa Springs.
Evidence: One-story front-gabled rectangular 32.5x24.5ft, oriented east-west entrance west to McManus Rd; poured concrete foundation, rock-face ornamental concrete block walls, plain-face block lintels; framed gable ends rolled asphalt, corrugated metal roof slight overhang; small square concrete-block chimney north slope; partial-width porch 15x6ft4 half-hipped corrugated roof, four slender square wood posts concrete slab, shelters entrance + two flanking tall narrow 1/1 double-hung west facade; three similar south, north one tall + two small square fixed, east two small infilled.
MATCH: score52.3 dist12.7m name-sim1.00 Debs School area92m2 11.1x8.2m vs text 9.9x7.5m+porch, margin52.3. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 9.9m at 0deg, v depth 7.5m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05000338"; NAME="Debs School"; GERS="6d30bb7a-b0ee-4e9e-9afc-dfe1cfb1c03b"
ANG=0; EAVE=3.6; TOTAL=5.6; W=9.9; D=7.5; CX=0; CY=0
WALL=[0.72, 0.68, 0.62, 1]; ROOF=[0.45, 0.46, 0.47, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="stone"
ANCHOR=(-107.162333,37.437854)
FOOTPRINTS=[
 {'gersId': '6d30bb7a-b0ee-4e9e-9afc-dfe1cfb1c03b', 'version': 1, 'outline': [[-107.162396, 37.437891], [-107.162396, 37.437817], [-107.16227, 37.437817], [-107.16227, 37.437891], [-107.162396, 37.437891]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000144031b264ca5ac03b1bf2cf0cb84240144031b264ca5ac0015130630ab84240cec7b5a162ca5ac0015130630ab84240cec7b5a162ca5ac03b1bf2cf0cb84240144031b264ca5ac03b1bf2cf0cb84240",-107.162333,37.437854)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X0,X1,Y0,Y1,0,3.6)
    s.roof_gable(X0,X1,Y0,Y1,3.6,5.6,axis='u',over=0.35)
    # Stage 2: openings/features
    s.win(Lf,0.5,1.25,0.25,2.75,'door'); s.win(Lf,0.22,0.85,1.0,2.9); s.win(Lf,0.78,0.85,1.0,2.9)
    for t in (0.25,0.5,0.75): s.win(F,t,0.85,1.0,2.9)
    s.win(Bk,0.3,0.85,1.0,2.9); s.win(Bk,0.62,0.7,1.7,2.5); s.win(Bk,0.85,0.7,1.7,2.5)
    s.win(Rt,0.35,0.7,1.9,2.7); s.win(Rt,0.65,0.7,1.9,2.7)
    # Stage 3: materials/refinement
    s.box(X0-1.95,X0,Y0+1.1,Y1-1.1,0.12,0.3,mat='trim')
    s.roof_hip(X0-2.0,X0+0.1,Y0+1.0,Y1-1.0,3.15,3.85,1.4,over=0.15)
    for v in (Y0+1.35,CY-0.8,CY+0.8,Y1-1.35): s.column(X0-1.75,v,0.3,3.15,0.09)
    s.chimney(CX+1.5,CY+1.6,4.2,5.9,0.55)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.6m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "text+photos"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
