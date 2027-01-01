#!/usr/bin/env python3
"""First State Bank of LeRoy (86000445), Main St. and Broadway, LeRoy.
Evidence: NPS nomination Section 7 + Photos PDF viewed. Purcell & Elmslie bank 25x61ft facing west, cream Roman brick, symmetrical front: large round brick arch flush above central recessed door/barrel vault, semicircular stained-glass sun window with P&E, two sets of three small square deeply-recessed windows flanking at ~4ft; south facade large high rectangular stained-glass window over eight small square windows; simple chamfered brick cornice, blue metal flashing, soldier courses. Photo viewed.
MATCH: identity_held: nearest OSM candidate score32.2 dist7.8m area214m2 is inflated/merged vs documented 142m2 (adjacent building west in photo); 132m2 candidate south rejected across Broadway. Documented 7.6x18.6m block modelled within merged outline, rotated to street grid.
Frame: u width 7.6m at 53.2deg, v depth 18.6m, front facade at +v, centre offset (0,0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86000445"; NAME='First State Bank of LeRoy'; GERS="e3088013-48e0-417b-9d9d-c3b635e1e738"
ANG=53.2; EAVE=5.6; TOTAL=6.3; W=7.6; D=18.6; CU=0; CV=0
WALL=[0.84, 0.76, 0.6, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.3, 0.45, 0.45, 1]; TEXTURE="brick"
ANCHOR=(-92.504008,43.50995495)
FOOTPRINTS=[{'gersId': 'e3088013-48e0-417b-9d9d-c3b635e1e738', 'version': 1, 'outline': [[-92.5040556, 43.509843], [-92.503874, 43.5100203], [-92.5039604, 43.5100669], [-92.504142, 43.5098896], [-92.5040556, 43.509843]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000067576b72422057c0198c118942c1454080d3bb783f2057c0e7655e5848c14540a91e1fe3402057c0d42247df49c1454090a2cedc432057c00749fa0f44c1454067576b72422057c0198c118942c14540",-92.504008,43.50995495)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame origin to building centre within footprint
_T0=T
def T(u,v): return _T0(u+CU,v+CV)
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.box(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,EAVE,EAVE+0.4,mat='accent')
    # Stage 2: openings/features
    s.win(F,0.5,1.35,0.2,3.0,'door')
    for t in (0.12,0.22,0.32,0.68,0.78,0.88): s.win(F,t,0.62,1.15,1.85)
    s.win(Rt,0.5,3.4,3.1,5.0)
    for t in (0.14,0.25,0.36,0.47,0.58,0.69,0.8,0.91): s.win(Rt,t,0.62,1.15,1.85)
    for t in (0.3,0.6,0.85): s.win(Lf,t,0.8,1.4,3.0)
    # Stage 3: materials/refinement
    s.win(F,0.5,3.6,2.4,5.35,'arch',mat='accent'); s.win(F,0.5,1.5,3.05,4.15,'disc')
    s.band(-W2,W2,-D2,D2,0.55,0.85,mat='trim',off=0.07); s.band(-W2,W2,-D2,D2,5.25,5.6,mat='trim',off=0.09)
    s.steps(F,0.5,w=2.0,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 6.3m from nomination dimensions/storeys + photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
