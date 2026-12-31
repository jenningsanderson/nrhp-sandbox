#!/usr/bin/env python3
"""Rutland Railroad Pumping Station (99001630), Alburg, Grand Isle County, VT.
Evidence: c.1903 vernacular 3x3-bay one-story front-gabled rectangular brick pumping station, stated approx 22x28 ft, fieldstone foundation, four-brick watertable, common-bond brick above with red-pigmented mortar.
Evidence: Standing-seam metal gable-front roof, extended eaves with visible rafter tails, pent roofs enclosing both gables; north tympanum wood shingles, south horizontal boards.
Evidence: North main facade 3 bays: entrance door left with diagonal-board panel + five-light transom; centre/right square openings approx 2.25x2.75 ft with hinged wood doors inside circular brick infill (former exhaust pipes).
Evidence: East/west facades 3 bays separated by projecting brick pilasters, high windows with granite sills and segmental brick arches, some brick/plywood infill; south facade central pilaster + one covered opening.
Evidence: Photos: plain brick industrial box, steep metal roof, circular infill patches on north front, pilastered sides.
Match: Chosen 32075db0 score58.8 name-sim 1.00 'Rutland Railroad Pumping Station', 6.2m; outline 13.1x9.2m oversize vs stated 22x28ft - footprintProblem oversize, stage-5 remodel to documented 22x28 ft body inside the oversize outline. Rejected unnamed 75a9225f (9m, house south).
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 90 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/refinement (judged, held), stage-5 fix round (candidate,
pending independent re-judge)."""
import sys
from pathlib import Path
REF="99001630"; NAME="Rutland Railroad Pumping Station"; GERS="32075db0-bc37-4940-81e3-2c4e3a6802f1"
ANG=90; EAVE=3.9; TOTAL=6.15
WALL=[0.52, 0.3, 0.25]; ROOF=[0.45, 0.46, 0.47]; ACCENT=[0.22, 0.22, 0.22]; TEXTURE="brick"
ANCHOR=(-73.309823325, 44.974811025)
FOOTPRINTS=[
 {'gersId': '32075db0-bc37-4940-81e3-2c4e3a6802f1', 'version': 1, 'outline': [[-73.309765, 44.9748702], [-73.3098812, 44.9748705], [-73.3098817, 44.9747518], [-73.3097654, 44.9747516], [-73.309765, 44.9748702]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000821c9430d35352c0286cf58bc87c46404ce9f417d55352c0e7aa798ec87c464040c80d1ad55352c0cb5bbfaac47c4640ac9b4132d35352c0a1dc11a9c47c4640821c9430d35352c0286cf58bc87c4640",-73.309823325,44.974811025)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix (judge: oversize outline stretched the box to 13.1x9.2 m):
    # body remodelled to the documented approx 22x28 ft (6.7x8.54 m) centred
    # on the anchor inside the outline, which stays flagged oversize.
    s.walls(-4.27,4.27,-3.35,3.35,0,3.9)
    s.roof_gable(-4.27,4.27,-3.35,3.35,3.9,6.15,axis="u",over=0.45)
    # shingle (north) / board (south) tympana over the brick gables
    s.B.g.triangle("trim",P(T(4.3,-3.0),3.95),P(T(4.3,3.0),3.95),P(T(4.3,0),5.95))
    s.B.g.triangle("accent",P(T(-4.3,-3.0),3.95),P(T(-4.3,3.0),3.95),P(T(-4.3,0),5.95))
    # sloping pent roofs enclosing both gables (were flat slabs)
    for sgn in (1,-1):
        pts=[(sgn*4.2,-3.55,4.38),(sgn*4.2,3.55,4.38),(sgn*5.05,3.55,4.02),(sgn*5.05,-3.55,4.02)]
        if sgn<0: pts=pts[::-1]
        s.B.g.quad("roof",*[P(T(u,v),h) for u,v,h in pts])
        for v in (-2.6,0,2.6):
            s.box(min(sgn*4.27,sgn*4.9),max(sgn*4.27,sgn*4.9),v-0.08,v+0.08,3.72,4.02,mat="trim")
    # north front: door left, two square openings in circular brick infill
    seg=((4.27,-3.35),(4.27,3.35))
    s.win(seg,(-2.2+3.35)/6.7,1.1,0.15,2.75,"door")
    s.box(4.32,4.4,-2.58,-1.82,0.45,1.55,mat="trim")  # diagonal-panel door leaf
    for v in (0.0,2.2):
        t=(v+3.35)/6.7
        s.win(seg,t,1.3,0.83,2.13,"disc",mat="wall")  # brick infill ring
        a,b=T(*seg[0]),T(*seg[1])
        s.B.poly(a,b,t,0.86,[(-.5,0.98),(.5,0.98),(.5,1.98),(-.5,1.98)],"trim",0.11)
        s.B.poly(a,b,t,0.7,[(-.5,1.06),(.5,1.06),(.5,1.9),(-.5,1.9)],"accent",0.13)
    # side walls: 3 high segmental windows each, one bricked up (east centre)
    for v in (-3.35,3.35):
        seg=((-4.27,v),(4.27,v))
        for u in (-2.8,0.0,2.8):
            if v>0 and u==0.0:
                s.win(seg,(u+4.27)/8.54,0.85,1.9,3.3,"arch",mat="wall")
            else:
                s.win(seg,(u+4.27)/8.54,0.85,1.9,3.3,"arch")
        for u in (-1.4,1.4):  # pilasters between bays
            s.box(u-0.28,u+0.28,v-0.13,v+0.13,0.85,3.9,mat="wall")
    # south gable: central pilaster (was on the side wall) + covered opening
    s.box(-4.48,-4.27,-0.3,0.3,0.85,3.9,mat="wall")
    s.win(((-4.27,-3.35),(-4.27,3.35)),(1.5+3.35)/6.7,0.85,1.1,2.2,mat="wall")
    # fieldstone foundation + four-brick watertable, rafter tails
    s.band(-4.27,4.27,-3.35,3.35,0,0.65,mat="accent",off=0.07)
    s.band(-4.27,4.27,-3.35,3.35,0.65,0.85,mat="trim",off=0.05)
    s.brackets(((-4.27,-3.35),(4.27,-3.35)),3.88,n=7)
    s.brackets(((-4.27,3.35),(4.27,3.35)),3.88,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.9m/ridge 6.15m; body remodelled stage-5 to documented 22x28ft inside oversize 13.1x9.2m outline.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
