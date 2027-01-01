#!/usr/bin/env python3
"""Larson Mill (73000983), CR 39 in Old Mill State Park, Argyle.
Evidence: 1889 unpainted frame grist mill on Middle River, Old Mill State Park; milling room about 25 ft high, 15 ft wide, 25 ft long with gabled hand-split shingle roof; rear portion about 12 ft high where it meets front section sloping to about 7 ft at rear, flat/shed shingle roof; original machinery and 1878 Case steam engine inside; moved to present site 1897. Photo 1 viewed: view from north - long side with horizontal siding, steep shingle gable roof, X-brace plank door, double-hung windows, lower shed rear portion at left with metal stovepipe chimney at junction, small window in gable end.
MATCH: Chosen candidate 0: score 20.5 (below 34), dist 19.5 m (nearest, <=25 m), area 143.1 m2, 15.1x9.4 m rectangle at 44 deg, Overture height 3.64 m, sources OpenStreetMap+Microsoft ML. No road-name match available (park road); identity_held/assumptive: only plausible mill building near point in park, orientation/long north side matches photo, but footprint is larger than nomination room dims (15 ft width vs 9.4 m footprint width) - likely ML footprint includes deck/overhang or is inflated. Next candidates 55.8 m and 82.6 m rejected as farther park structures. Sculpted within footprint with documented two-part massing; judge should check footprint fit (too-big).
Anchor = footprint ring vertex-mean (-96.57140447, 48.36192757), never NRHP point [-96.57107629699999, 48.36180415500007].
Frame angle 44 deg. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="73000983"; NAME="Larson Mill"; GERS="5e090fb2-026f-45a2-8e19-190105452f10"
ANG=44; EAVE=3.6; TOTAL=7.4
WALL=[0.62, 0.58, 0.52, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-96.57140447,48.36192757)
FOOTPRINTS=[
 {'gersId': '5e090fb2-026f-45a2-8e19-190105452f10', 'version': 2, 'outline': [[-96.5712872, 48.3619088], [-96.5714309, 48.3620058], [-96.5715218, 48.3619463], [-96.571378, 48.3618494], [-96.5712872, 48.3619088]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e62730f88f2458c03b110e07532e484020dbe852922458c02dfbbf34562e4840defc2bd0932458c040b4a041542e4840d9e90775912458c0e289c514512e4840e62730f88f2458c03b110e07532e4840",-96.57140447,48.36192757)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-4.7,4.7,-7.5,1.8,0,3.6)  # main milling room (SE portion)
    s.roof_gable(-4.7,4.7,-7.5,1.8,3.6,7.4,axis='v',over=0.35)  # steep shingle gable, ridge along v
    s.walls(-4.7,4.7,1.8,7.5,0,2.6)  # rear/engine portion (NW)
    s.roof_shed_v(-4.7,4.7,1.8,7.5,3.66,2.13,over=0.3)  # slopes 12 ft at junction to 7 ft at rear
    # Stage 2 openings

    NW=((-4.7,-7.5),(-4.7,7.5))  # long north-facing side in photo
    s.win(NW,0.78,1.0,1.1,2.7)  # shed window
    s.win(NW,0.52,1.0,1.1,2.7)  # main-room window
    s.win(NW,0.30,1.35,0.1,2.9,'door')  # X-brace plank door (brace not modelled)
    s.win(NW,0.10,0.7,1.7,2.7)  # small window near SE end
    SE=((4.7,7.5),(4.7,-7.5))
    for t in (0.3,0.55,0.8):
        s.win(SE,t,1.0,1.1,2.7)
    G=(( -4.7,-7.5),(4.7,-7.5))
    s.win(G,0.5,0.9,4.4,6.0)  # gable-end window
    s.win(G,0.5,1.2,0.1,2.7,'door')
    # Stage 3 refinement

    s.column(-3.9,2.4,2.8,6.4,0.16,mat='accent')  # metal stovepipe at shed/main junction
    s.band(-4.7,4.7,-7.5,7.5,0.0,0.35,mat='accent',off=0.05)  # foundation/skirt line
    s.box(-5.15,-4.55,-3.4,-1.9,2.9,3.15,mat='trim')  # door header/eave trim, north side
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF" if "73000983"!="100012386" else "MN SHPO nomination (NPS PDFs not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
