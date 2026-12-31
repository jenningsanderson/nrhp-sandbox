#!/usr/bin/env python3
"""Harris Palace Store (100004399), 214 E. Ripley St., Byars.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1904 red-orange brick one-part commercial block (reduced from two stories 1913-25, depth expanded), 28 ft wide x 128 ft deep, ~18 ft parapeted north facade, flat asphalt roof, 3-bay storefront: recessed central entry with angled display windows and double doors flanked by wide display bays (now infilled with paired windows), corrugated-metal awning, board-and-batten clerestory band, ghost sign, dentilled brick cornice, corner pillars rising past parapet, west facade 4 bays with shallow-arched headers and stepping parapet. Section 7 + historic photos/maps in Text PDF viewed; Photos PDF not digitized (placeholder).
MATCH: Score 103.8 point-in-footprint, area 310.5 m2, 9.2x33.7 m vs nomination 28x128 ft (8.5x39.0 m, 331 m2); OSM name 'Fowlers General Store' is a later occupant. Margin 90.6 over next candidate. Identity confidence high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 9.28m at -0.42deg, v depth 33.46m, front facade at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100004399"; NAME="Harris Palace Store"; GERS="57be6cff-2426-4b3b-8a4f-5aa7f78668b7"
ANG=-0.42; EAVE=5.5; TOTAL=5.9; W=9.28; D=33.46
WALL=[0.62, 0.32, 0.2, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.16, 0.14, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-97.05334785,34.87415275)
FOOTPRINTS=[
 {'gersId': '57be6cff-2426-4b3b-8a4f-5aa7f78668b7', 'version': 2, 'outline': [[-97.0532957, 34.8743038], [-97.0533973, 34.8743044], [-97.0534, 34.8740017], [-97.0532984, 34.8740011], [-97.0532957, 34.8743038]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001e215e32694358c05fe2d92fe96f4140764c82dc6a4358c0dc5fe234e96f4140cf66d5e76a4358c0ff12a749df6f4140773bb13d694358c082959e44df6f41401e215e32694358c05fe2d92fe96f4140",-97.05334785,34.87415275)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.box(-W2,W2,-D2,D2,EAVE-0.18,EAVE,mat='roof')
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat='wall',off=0.09)
    # Stage 2: openings/features
    s.win(F,0.5,1.9,0.15,2.95,'door')
    for t in (0.18,0.82): s.win(F,t,2.3,0.75,2.95)
    for t in (0.16,0.4,0.64,0.88): s.win(Lf,t,1.0,1.35,3.1,'arch')
    s.win(Lf,0.52,1.15,0.15,2.8,'door')
    for t in (0.25,0.55,0.85): s.win(Rt,t,0.95,1.5,3.0)
    s.win(Bk,0.5,1.4,0.15,2.8,'door'); s.win(Bk,0.2,0.95,1.5,3.0); s.win(Bk,0.8,0.95,1.5,3.0)
    # Stage 3: materials/refinement
    s.roof_shed_v(-W2+0.35,W2-0.35,D2,D2+1.45,3.45,3.05,over=0.08,mat='roof')
    s.box(-W2+0.3,W2-0.3,D2,D2+0.1,3.5,4.15,mat='accent')
    s.box(-W2+0.45,W2-0.45,D2,D2+0.08,4.35,4.95,mat='trim')
    s.band(-W2,W2,-D2,D2,4.98,5.32,mat='wall',off=0.13)
    for u in (-W2+0.35,W2-0.35): s.box(u-0.42,u+0.42,D2-0.42,D2+0.18,0,5.9,mat='wall')
    s.box(-W2-0.08,-W2+0.02,-D2+2,-D2+9,4.55,5.0,mat='wall'); s.box(-W2-0.08,-W2+0.02,D2-9,D2-2,5.0,5.45,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 5.9m from nomination form, story count and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
