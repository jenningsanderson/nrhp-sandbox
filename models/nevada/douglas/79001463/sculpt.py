#!/usr/bin/env python3
"""Lake Shore House (Glenbrook Rd, Glenbrook).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
Lake Shore House 29x63ft9 rectangular narrow facade, wood frame shiplap, full front porch 8.5x28ft 5 beveled columns balcony, side porch 12x45ft hip roof, brick chimney front off-center, 6/6 double-hung, 3 front doors (Photo 1, LAKE sign).
MATCH: ASSUMPTIVE <=25m: adcb6cd3 498m2 at 9.8m oversize vs 171m2 text plan (merged porch/deck/adjacent); model text dims within footprint, fit low. Chosen GERS adcb6cd3-86c9-4852-8c8c-6e4db6b145e5 v2, 498.0 m2,
dist 9.8 m, score 30.2, sources ['Esri Community Maps'], evidence ['dist 9.8m'].
Anchor = footprint ring vertex-mean (-119.9394566, 39.088333649999996), never NRHP point.
Frame u at 91 deg (footprint long axis), front -v. Heights eave 6.4 /
total 8.6 m from text/photos/Overture height None.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled."""
import math, sys
from pathlib import Path
REF="79001463"; NAME="Lake Shore House"; GERS="adcb6cd3-86c9-4852-8c8c-6e4db6b145e5"
ANG=91; EAVE=6.4; TOTAL=8.6
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.36, 0.32, 0.28, 1]; ACCENT=[0.4, 0.3, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-119.9394566, 39.088333649999996)
FOOTPRINTS=[
 {'gersId': 'adcb6cd3-86c9-4852-8c8c-6e4db6b145e5', 'version': 2, 'outline': [[-119.9393738, 39.0884832], [-119.9395489, 39.0884798], [-119.9395394, 39.0881841], [-119.9393643, 39.0881875], [-119.9393738, 39.0884832]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000086e49b31efc5dc06a1fe16a538b43408a9fb59121fc5dc0a6ad5b4e538b43406c13dd6921fc5dc07bc3d89d498b4340eae1708b1efc5dc03f355eba498b4340086e49b31efc5dc06a1fe16a538b4340",-119.9394566,39.088333649999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage5: text plan 29x63.75 ft (8.8x19.4 m) narrow facade to front (-v).
    # FOOTPRINT PROBLEM retained: merged 498 m2 footprint, anchor unverified.
    s.box(-4.65,4.65,-9.95,9.95,0,0.35,mat='trim')
    s.walls(-4.40,4.40,-9.70,9.70,0.35,6.40)
    s.roof_gable(-4.40,4.40,-9.70,9.70,6.40,8.60,axis='v',over=0.45)
    for t in [0.2,0.5,0.8]: s.win(((4.40,-9.70),(-4.40,-9.70)),t,1.15,0.35,2.75,'door')  # 3 front doors
    for t in [0.2,0.5,0.8]: s.win(((4.40,-9.70),(-4.40,-9.70)),t,1.1,3.75,5.65,'rect')  # 6/6 sash
    for t in [0.18,0.38,0.62,0.82]:
        s.win(((-4.40,-9.70),(-4.40,9.70)),t,1.1,1.0,2.85,'rect')
        s.win(((-4.40,-9.70),(-4.40,9.70)),t,1.1,3.75,5.65,'rect')
    for t in [0.3,0.7]: s.win(((-4.40,9.70),(4.40,9.70)),t,1.1,1.0,2.85,'rect')
    # full front porch 8.5x28 ft (2.6x8.5 m), 5 beveled columns, balcony
    s.box(-4.40,4.40,-12.30,-9.70,0.30,0.55,mat='trim')
    s.box(-4.55,4.55,-12.45,-9.70,3.45,3.70,mat='trim')  # balcony floor
    for u in [-4.1,-2.05,0.0,2.05,4.1]: s.column(u,-12.05,0.55,3.45,0.16)
    s.rail(((-4.40,-12.20),(4.40,-12.20)),3.70,4.60,n=14)
    s.roof_shed_v(-4.40,4.40,-12.30,-9.70,5.90,6.45,over=0.25)  # upper porch roof
    for u in [-4.1,0.0,4.1]: s.column(u,-12.05,3.70,5.90,0.13)
    s.box(-1.80,1.80,-12.58,-12.38,4.75,5.35,mat='accent')  # LAKE sign board (lettering not modelled)
    # side porch 12x45 ft (3.7x13.7 m), continuous hip roof
    s.box(4.40,8.10,-9.70,4.00,0.30,0.55,mat='trim')
    s.roof_hip(4.40,8.10,-9.70,4.00,3.45,4.55,1.7,over=0.3)
    for v in [-9.3,-5.5,-1.7,2.1,3.7]: s.column(7.85,v,0.55,3.45,0.15)
    s.chimney(1.6,-7.6,6.40,9.70,0.75,mat='accent')  # off-centre front chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4/total 8.6 m from Section 7/photos; Overture height None. Match: ASSUMPTIVE <=25m: adcb6cd3 498m2 at 9.8m oversize vs 171m2 text plan (merged porch/deck/adjacent); model text dims within footprint, fit low",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
