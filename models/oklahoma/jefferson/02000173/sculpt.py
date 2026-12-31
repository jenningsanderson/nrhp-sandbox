#!/usr/bin/env python3
"""Rock Island Passenger Station (02000173), 105 S. Meridian, Waurika.
Evidence: Rock Island passenger station: one-story red brick, side-gabled red clay tile roof of varying heights, central bay about 49x30 ft taller with steeply pitched parapets and arched triple upper windows, longer south bay about 91x26 ft, cast stone sills/keystones/stringcourse, green eaves/gutters, freight doors in baggage area, multiple track-side entries, painted logo/name plates. Photo viewed (long track/street elevation). Frame u along NW-SE length, +v track side.
MATCH: Chosen candidate 0 score 50.8 dist 3.4m area 506.9m2 name-sim Rock Island Depot Museum, margin 48; rotated footprint length fits central+south bays. Anchor = footprint ring vertex-mean, never NRHP point.
Frame angle -54.2 deg; explicit dimensions/features from evidence; no procedural generator."""
import math, sys
from pathlib import Path
REF="02000173"; NAME='Rock Island Passenger Station'; GERS="ec4c1a05-2575-4aae-bc98-3d0ac96a47ec"
ANG=-54.2; EAVE=5.4; TOTAL=7.4
WALL=[0.55, 0.32, 0.27, 1]; ROOF=[0.62, 0.3, 0.22, 1]; ACCENT=[0.25, 0.35, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-97.99931183,34.16281463)
FOOTPRINTS=[{'gersId': 'ec4c1a05-2575-4aae-bc98-3d0ac96a47ec', 'version': 2, 'outline': [[-97.9993316, 34.1630156], [-97.9994536, 34.1629803], [-97.999291, 34.1626153], [-97.9991711, 34.1626473], [-97.9993316, 34.1630156]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000000f7860cf57f58c0715ef7b1dd144140a5773b0cf77f58c03632d989dc144140fa0b3d62f47f58c024aa0194d0144140ef66576bf27f58c0302471a0d114414000f7860cf57f58c0715ef7b1dd144140",-97.99931183,34.16281463)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5: documented widths central 49x30ft (15x9.2m), south bay 91x26ft (28x8m); lower roof pitch
    s.walls(-22,-7,-4.6,4.6,0,5.4); s.roof_gable(-22,-7,-4.6,4.6,5.4,7.4,axis='u',over=0.4)
    s.walls(-7,21,-4,4,0,4.0); s.roof_gable(-7,21,-4,4,4.0,5.6,axis='u',over=0.4)
#STAGE2
    Tf=((-22,4.6),(21,4)); Sf=((21,-4),(-22,-4.6))
    for t in (0.08,0.16,0.24): s.win(Tf,t,1.6,3.4,5.0,'arch'); s.win(Tf,t,1.4,1.0,3.0)
    for t in (0.36,0.48,0.62,0.78,0.9): s.win(Tf,t,1.2,1.1,3.0)
    for t in (0.42,0.58,0.74): s.win(Tf,t,1.5,0.15,2.9,'door')
    for t in (0.1,0.2,0.4,0.55,0.72,0.88): s.win(Sf,t,1.2,1.1,3.0)
    s.win(Sf,0.3,1.4,0.15,2.9,'door')
    Ef=((21,4),(21,-4)); s.win(Ef,0.5,2.2,1.2,3.2)
#STAGE3
    for u in (-22,-7): s.box(u-0.35,u+0.35,-4.8,4.8,4.6,6.4,mat='wall')  # stepped parapets at narrowed width
    s.band(-22,-7,-4.6,4.6,3.25,3.5,mat='trim',off=0.07)
    s.chimney(2,0,4.6,6.4,0.8)
    s.box(-15,-13.5,4.6,4.72,4.2,4.9,mat='trim')  # name plate, lettering not modelled

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 7.4m from stories in nomination + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
