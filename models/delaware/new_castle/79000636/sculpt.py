#!/usr/bin/env python3
"""79000636 Schoonover, Frank E., Studios (New Castle County, Delaware).
Evidence: NPS Text Sec.7 + Photos 1-2 exterior (3-6 interior) viewed. Rectangular one-story frame building on stone foundation, four equally-sized contiguous studios with individual front entrances, pebble-dash stucco in decorative framing giving medieval half-timber appearance, slate main gable + four cross gables, box cornice continuing up gable inclines, triple double-hung 25-over-6 windows sides/rear (side centrally arched), transom-lit doorways to skylit pavilions with double 6-over-6 windows, studios lit by skylights, brick fireplace/chimney per studio, covered pavilions linking studios 1-2 and 3-4.
Footprint UV (ang 42): main u-4.56..11.76 v-4.26..4.14 plus west end u-7.16..-4.56 v0.13..4.11 (front recessed at west studio - footprint notch, flagged); front v- side, cross gables at four studio centres.
Anchor = footprint ring vertex-mean, never the NRHP point. Bespoke
sculpt.py, no procedural generator; explicit dimensions from evidence.
Stages: massing / openings / refine (stage-1/2/3 in rounds/)."""
import sys
from pathlib import Path
REF="79000636"; NAME="Schoonover, Frank E., Studios"; GERS="7c3ef31e-ff7c-4791-a2c7-54945e9bb24b"
ANG=42; EAVE=3.6; TOTAL=7.4
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.28, 0.3, 0.34, 1]; ACCENT=[0.16, 0.14, 0.12, 1]; TEXTURE="stucco"
ANCHOR=(-75.55945336666666, 39.756401233333335)
FOOTPRINTS=[
 {'gersId': '7c3ef31e-ff7c-4791-a2c7-54945e9bb24b', 'version': 2, 'outline': [[-75.5595477, 39.7563855], [-75.5595163, 39.7563589], [-75.5594943, 39.7563743], [-75.5594596, 39.756345], [-75.5593181, 39.7564439], [-75.5593842, 39.7564998], [-75.5595477, 39.7563855]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000540328a1cfe352c095d5743dd1e043400d85741dcfe352c0efc4515ed0e0434019332ec1cee352c0770481dfd0e04340ba5ba32fcee352c01fbfb7e9cfe04340e5e324decbe352c01de15927d3e043408b3963f3cce352c01c3746fcd4e04340540328a1cfe352c095d5743dd1e04340",-75.55945336666666,39.756401233333335)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-7.3,11.9,-4.4,4.28,0,0.4,mat='trim')  # stone foundation plinth
    s.walls(-4.56,11.76,-4.26,4.14,0,3.6)  # main block, studios 2-4 + part 1
    s.walls(-7.16,-4.56,0.13,4.11,0,3.6)  # west studio, front recessed per footprint notch
    s.roof_gable(-7.16,11.76,-4.26,4.14,3.6,6.8,axis="u",over=0.35)  # slate main gable
    for u in (-5.86,-1.16,3.54,8.24):  # four cross gables, one per studio
        v0=-4.26
        s.walls(u-1.7,u+1.7,v0-0.55,v0+2.6,0,3.6,sides="EW")
        s.roof_gable(u-1.7,u+1.7,v0-0.55,1.8,3.6,6.15,axis="v",over=0.3)
        s.seg((u-1.7,v0-0.55),(u+1.7,v0-0.55),0,3.6)  # cross-gable front wall
def openings(s):
    for u in (-5.86,-1.16,3.54,8.24):
        v0=-4.26
        s.win(((u-0.55,v0-0.55),(u+0.55,v0-0.55)),0.5,1.0,0.35,2.75,"door")  # transom-lit studio door
        s.win(((u-0.5,v0-0.55),(u+0.5,v0-0.55)),0.5,0.9,2.85,3.45)  # transom
        for du in (-1.15,1.15):  # pavilion 6/6 windows flanking door
            s.win(((u+du-0.4,v0-0.55),(u+du+0.4,v0-0.55)),0.5,0.75,0.9,2.7)
        s.win(((u+0.45,v0-0.55),(u-0.45,v0-0.55)),0.5,0.85,4.05,5.05)  # cross-gable window (in gable field approx)
    for u in (-3.5,0.5,4.5,8.5,10.8):  # rear triple 25/6 studio windows
        s.win(((u-1.2,4.14),(u+1.2,4.14)),0.5,2.3,0.9,3.2)
    s.win(((11.76,-1.3),(11.76,1.3)),0.5,2.4,0.9,3.2,"arch")  # east side triple, centrally arched
    s.win(((-7.16,0.9),(-7.16,3.4)),0.5,2.3,0.9,3.2,"arch")  # west side triple
def refine(s):
    s.band(-4.56,11.76,-4.26,4.14,3.35,3.62,mat='trim',off=0.1)  # box cornice
    for u in (-7.0,-4.56,-3.5,-0.1,2.35,5.0,6.55,9.95,11.6):  # half-timber framing uprights, front/rear
        s.box(u-0.11,u+0.11,-4.38,-4.24,0.4,3.6,mat='accent')
        s.box(u-0.11,u+0.11,4.12,4.26,0.4,3.6,mat='accent')
    s.box(-4.56,11.76,-4.38,-4.24,1.85,2.05,mat='accent')  # half-timber mid rail, front
    s.box(-4.56,11.76,4.12,4.26,1.85,2.05,mat='accent')
    for u in (-5.86,-1.16,3.54,8.24):  # brick chimney per studio + skylight
        s.chimney(u+1.15,0.9,5.2,7.4,w=0.85,mat='wall')
        s.box(u-1.25,u+0.35,1.55,3.35,5.05,5.28,mat='accent')  # rear-slope skylight (approx. plane)
    for u in (-3.51,5.89):  # covered pavilion links 1-2 and 3-4: low front canopies
        s.roof_shed_v(u-1.5,u+1.5,-5.35,-4.26,2.95,3.45,over=0.12)
        s.column(u-1.35,-5.2,0.35,2.95,0.09); s.column(u+1.35,-5.2,0.35,2.95,0.09)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One tall studio story: eave 3.6/ridge 6.8 m, brick chimneys 7.4 m from Photo 1 proportions; Overture height 5.94 m sits between eave and ridge.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
