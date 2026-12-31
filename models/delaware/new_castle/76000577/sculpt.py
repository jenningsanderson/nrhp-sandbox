#!/usr/bin/env python3
"""Friends Meetinghouse (4th and West Sts., Wilmington).
Evidence: Section 7: 'six-bay, two-story, brick facade laid in Flemish bond. There are double doors in the second and fifth bays. These doors and the side doors each have porticos with hipped roofs supported by a pair of tapered Ionic columns'; 'two interior end chimneys'; 'north and south three-bay gable ends are pedimented... A double door with pillared portico and a small gallery door are in both ends'; 'windows on the first floor have twelve-over-twelve light sashes while the second-floor and attic windows are eight-over-twelve... four-panelled shutters'; 'one-story, nineteenth-century wing is to the west... In 1951 an annex was added to this wing'; 'heavy tile roof'. Photo p.1 viewed: six-bay east facade, two door porticos, shuttered windows, steep roof.
MATCH: Top candidate chosen: Overture name 'Wilmington Friends Meeting House', score 57.3, dist 1.9 m, area 647.8 m2. Identity confident. Footprint is a single 24x26.7 m rectangle merging main block + west wing/annex; decomposed into main v-10.7..5.5 and one-story west annex v5.5..16.1 (split inferred, flagged).
Frame u at 61.3 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76000577"; NAME="Friends Meetinghouse"; GERS="9bc6df10-ee50-45b5-969e-03a69da92fd8"
ANG=61.3; EAVE=7.6; TOTAL=12.6
WALL=[0.52, 0.31, 0.25, 1]; ROOF=[0.36, 0.27, 0.24, 1]; ACCENT=[0.15, 0.19, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-75.55430146, 39.74216412)
FOOTPRINTS=[
 {'gersId': '9bc6df10-ee50-45b5-969e-03a69da92fd8', 'version': 2, 'outline': [[-75.5541377, 39.7421938], [-75.5544114, 39.7423095], [-75.5545471, 39.7421196], [-75.5542734, 39.7420039], [-75.5541377, 39.7421938]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000c3bef8fd76e352c0a125d93400df4340e5e1f3797be352c04b0169ff03df4340dda51eb37de352c03ddc69c6fdde4340bc82233779e352c09200dafbf9de4340c3bef8fd76e352c0a125d93400df4340",-75.55430146,39.74216412)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-14.6,9.8,-10.9,16.3,0,0.35,mat='trim')
    s.walls(-14.4,9.6,-10.7,5.5,0,7.6); s.roof_gable(-14.4,9.6,-10.7,5.5,7.6,12.2,axis="u",over=0.45)
    s.walls(-13.0,8.0,5.5,16.1,0,3.7); s.roof_gable(-13.0,8.0,5.5,16.1,3.7,5.3,axis="u",over=0.35)

def openings(s):
    bays=[-12.4,-8.4,-4.4,-0.4,3.6,7.6]
    for i,u in enumerate(bays):
        if i in (1,4): s.win(((u-0.95,-10.7),(u+0.95,-10.7)),0.5,1.7,0.15,3.15,"door")
        else: s.win(((u-0.9,-10.7),(u+0.9,-10.7)),0.5,1.25,1.05,3.55)
        s.win(((u-0.9,-10.7),(u+0.9,-10.7)),0.5,1.2,4.55,7.0)
    for u in bays: s.win(((u+0.9,5.5),(u-0.9,5.5)),0.5,1.2,4.55,7.0)
    for ue,sgn in ((-14.4,1),(9.6,-1)):
        for v in (-7.2,2.2):
            s.win(((ue,v-0.9*sgn),(ue,v+0.9*sgn)),0.5,1.2,1.05,3.55); s.win(((ue,v-0.9*sgn),(ue,v+0.9*sgn)),0.5,1.15,4.55,7.0)
        s.win(((ue,-3.45*sgn-2.5),(ue,3.45*sgn-2.5)),0.5,1.65,0.15,3.15,"door")
        s.win(((ue,-2.5-0.6*sgn),(ue,-2.5+0.6*sgn)),0.5,0.85,8.6,10.3)
    for u in (-10,-5,0,5):
        s.win(((u+0.85,16.1),(u-0.85,16.1)),0.5,1.15,0.95,2.95)
    s.win(((6.9,16.1),(5.3,16.1)),0.5,1.3,0.15,2.7,"door")

def refine(s):
    # hipped door porticos on paired columns: facade bays 2/5 + both gable ends
    for u in (-8.4,3.6):
        s.box(u-1.35,u+1.35,-12.35,-10.65,0,0.28,mat='trim')
        for du in (-1.1,1.1): s.column(u+du,-12.05,0.28,3.35,0.13)
        s.pyramid(u,-11.5,1.55,0.95,3.35,4.15,mat='roof')
    for ue,sgn in ((-14.4,-1),(9.6,1)):
        s.box(min(ue,ue+1.7*sgn),max(ue,ue+1.7*sgn),-3.85,-1.15,0,0.28,mat='trim')
        for dv in (-1.1,1.1): s.column(ue+1.45*sgn,-2.5+dv,0.28,3.35,0.13)
        s.pyramid(ue+0.85*sgn,-2.5,0.95,1.55,3.35,4.15,mat='roof')
    # pale four-panel shutters flanking facade windows
    for u in (-12.4,-4.4,-0.4,7.6):
        for du in (-0.92,0.92): s.box(u+du-0.26,u+du+0.26,-10.86,-10.68,1.05,3.55,mat='trim')
    for u in (-12.4,-8.4,-4.4,-0.4,3.6,7.6):
        for du in (-0.9,0.9): s.box(u+du-0.25,u+du+0.25,-10.86,-10.68,4.55,7.0,mat='trim')
    s.chimney(-13.2,-2.6,10.8,12.6,w=0.9); s.chimney(8.4,-2.6,10.8,12.6,w=0.9)
    s.band(-14.4,9.6,-10.7,5.5,7.3,7.6,mat='trim',off=0.1)
    s.band(-13.0,8.0,5.5,16.1,3.42,3.7,mat='wall',off=0.1)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two-story facade eave 7.6 m, steep tile roof ridge 12.2 m, chimneys 12.6 m from Photo p.1 (facade from east); Overture height 6.23 m below ridge, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
