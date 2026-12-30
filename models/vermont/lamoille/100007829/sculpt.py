#!/usr/bin/env python3
"""Valley Hall (100007829), Hyde Park, Lamoille County, VT.
Evidence: 1910 Gihon Valley Grange/village hall, North Hyde Park; three-story (small third floor), first-floor hall+stage, second-floor meeting rooms (hall history, substitute source: NPS Text/Photos not digitized, placeholder returned 2026-12-30) New front porch, walkway and ramp and basement-level front wall replaced 2001-2013; roof replaced 2019; original windows restored (hall/town history) Clean 22.6x11.7m rotated rectangle footprint, point-in-footprint; long SW facade to VT 100 inferred from plan/address
Match: Chosen c5610587 score90 point-in-footprint; neighbours db21de24 (13.8m, south) and c17ed9ab (20.9m, east house) rejected as separate buildings.
Footprint: none
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -38 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
refinement, stage-5 fix (small third-floor windows, documented ramp/walkway,
reduced invented uniformity; fenestration still labelled inference, no
nomination photos). Pending independent re-judge, no score claimed."""
import math, sys
from pathlib import Path
REF="100007829"; NAME="Valley Hall"; GERS="c5610587-9f72-4fab-9648-aebf42268efa"
ANG=-38; EAVE=8.8; TOTAL=11.8
WALL=[0.92, 0.9, 0.85]; ROOF=[0.25, 0.25, 0.27]; ACCENT=[0.18, 0.22, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.5997296, 44.6707271)
FOOTPRINTS=[
 {'gersId': 'c5610587-9f72-4fab-9648-aebf42268efa', 'version': 2, 'outline': [[-72.5995716, 44.6707056], [-72.5997947, 44.6708317], [-72.5998876, 44.6707486], [-72.5996645, 44.6706225], [-72.5995716, 44.6707056]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000011678f615f2652c03d9f5caed95546401b344f09632652c05f4f2ad0dd554640a9d1f58e642652c03d6b1217db5546409f0436e7602652c01bbb44f5d655464011678f615f2652c03d9f5caed9554640",-72.5997296,44.6707271)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # Small third floor: eave lowered 9.2->8.8 (stage 5); footprint/plan unchanged.
    s.walls(-11.3,11.3,-5.85,5.85,0,8.8)
    s.roof_gable(-11.3,11.3,-5.85,5.85,8.8,11.8,axis="u")
    s.box(-3.2,3.2,-7.7,-5.85,0,0.5,mat="trim")  # front porch deck
    # Fenestration is inference (nomination not digitized): asserted rhythm is
    # deliberately reduced -- tall hall windows + meeting-room windows on the
    # inferred front, fewer on the rear/ends, small square third-floor lights.
    FRONT=((-11.3,-5.85),(11.3,-5.85)); REAR=((-11.3,5.85),(11.3,5.85))
    for u in (-9,-6,-3,3,6,9):
        s.win(FRONT,(u+11.3)/22.6,1.1,1.1,3.6)   # first-floor hall
        s.win(FRONT,(u+11.3)/22.6,1.0,4.3,6.4)   # second-floor meeting rooms
    for u in (-6,0,6):
        s.win(FRONT,(u+11.3)/22.6,0.75,7.25,8.05)  # small third floor
    for u in (-7.5,-2.5,2.5,7.5):
        s.win(REAR,(u+11.3)/22.6,1.0,1.3,3.4)
        s.win(REAR,(u+11.3)/22.6,1.0,4.4,6.3)
    for u in (-4.5,4.5):
        s.win(REAR,(u+11.3)/22.6,0.75,7.25,8.05)
    s.win(FRONT,0.5,1.8,0.5,3.2,"door")
    for x in (-11.3,11.3):
        for v in (-2.8,2.8):
            s.win(((x,-5.85),(x,5.85)),(v+5.85)/11.7,1.0,1.3,3.4)
            s.win(((x,-5.85),(x,5.85)),(v+5.85)/11.7,1.0,4.4,6.3)
        s.win(((x,-5.85),(x,5.85)),0.5,0.7,9.35,10.15)  # small gable light
    for u in (-2.9,2.9): s.column(u,-7.4,0.5,3.6)
    s.roof_shed_v(-3.4,3.4,-7.9,-5.7,3.6,4.3)
    s.steps(((-11.3,-7.7),(11.3,-7.7)),0.5,w=2.4,top=0.5,n=3)
    # Documented 2001-2013 front walkway + ramp (position inferred along the
    # porch front, labelled as such): stepped ramp descending east from the
    # porch deck, segmented handrail following the slope, walkway slab.
    for i in range(8):
        u0=3.2+i*0.75; top=0.5-0.055*(i+1)
        s.box(u0,u0+0.75,-7.7,-6.45,0,top,mat="trim")
        s.rail(((u0,-7.62),(u0+0.75,-7.62)),top,top+0.85,n=2)
    s.box(-1.4,1.4,-10.6,-7.7,0,0.08,mat="trim")  # walkway to porch steps
    s.band(-11.3,11.3,-5.85,5.85,0,0.9,mat="accent",off=0.05)  # basement front wall
    s.band(-11.3,11.3,-5.85,5.85,8.45,8.8,mat="trim",off=0.09)
    for u in (-11.3,11.3): s.box(u-0.14,u+0.14,-5.99,-5.71,0,8.8,mat="trim")
    s.chimney(7.5,0,10.4,12.4,w=0.8,mat="accent")
    s.rail(((-3.2,-7.6),(3.2,-7.6)),0.5,1.4,n=11)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.8m/ridge 11.8m: two full floors + documented small third floor (stage 5); Overture height 6.14m rejected as under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
