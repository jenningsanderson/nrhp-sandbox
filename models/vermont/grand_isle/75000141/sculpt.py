#!/usr/bin/env python3
"""South Hero Inn (75000141), South Hero, Grand Isle County, VT.
Evidence: 1829 inn, main section 2.5 stories Federal/Greek Revival, rectangular central-hall plan, gable ends north/south, coursed hammered local stone blocks, standing-seam metal gable roof, stone interior chimney at each gable end.
Evidence: Five bays wide by three deep, evenly set 2/2 sash with louvered shutters, cut-stone sills/lintels, mutules/guttae at soffits/frieze.
Evidence: North (Route 2) portico most prominent: two tiers of four square timber columns, intermediate balcony, pedimented gable overhang infilled with flush boards, central louvered fan, plain railings/valances; oval 1829 datestone above door.
Evidence: East central entrance with fanlight/sidelights under gabled porch on six turned columns; south gable two half-round windows, no central-bay windows.
Evidence: Clapboarded 2.5-story gable ell west with slate roof, two brick stove chimneys, irregular fenestration, small south addition and shed; motel cabins/barn further west not in chosen footprint.
Match: REASSIGNED to ee9b3ece name-sim 1.00 'South Hero Inn', 267m2 main+ell outline, 54.8m from NRHP point (point offset into village/district). Rejected nearer unnamed 04187ac2 (24.7m) and museum/fire-department named neighbours. footprintProblem merged-complex.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/refinement (judged, held), stage-5 fix round (candidate,
pending independent re-judge)."""
import sys
from pathlib import Path
REF="75000141"; NAME="South Hero Inn"; GERS="ee9b3ece-4338-416b-a47e-1ac14219bd93"
ANG=0; EAVE=7.4; TOTAL=10.2
WALL=[0.6, 0.57, 0.5]; ROOF=[0.42, 0.44, 0.46]; ACCENT=[0.22, 0.26, 0.3]; TEXTURE="ashlar"
ANCHOR=(-73.302934875, 44.64556960833334)
FOOTPRINTS=[
 {'gersId': 'ee9b3ece-4338-416b-a47e-1ac14219bd93', 'version': 1, 'outline': [[-73.3027783, 44.6456512], [-73.3029136, 44.6456452], [-73.3029109, 44.6456135], [-73.3030376, 44.6456078], [-73.3030365, 44.6455949], [-73.3030752, 44.6455931], [-73.3030705, 44.6455394], [-73.3029252, 44.6455459], [-73.3029224, 44.6455144], [-73.3028917, 44.6455157], [-73.3028907, 44.6455043], [-73.3027659, 44.6455099], [-73.3027783, 44.6456512]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000101c3cb8605352c0c44fd2b2a4524640df60b9ef625352c0e1687d80a4524640864666e4625352c0952d9276a3524640555dd1f7645352c07185c146a3524640a33f34f3645352c071fb8adaa2524640a20e8695655352c0fa8271cba25246407978cf81655352c0c5a3f908a152464098c86020635352c09048803fa1524640744ea214635352c06d8c4237a0524640b66ede93625352c0fb462a42a0524640ceb0ac8f625352c0b4f688e29f52464004b63984605352c043df8211a0524640101c3cb8605352c0c44fd2b2a4524640",-73.302934875,44.64556960833334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix (judge: portico pediment/fan missing, east porch a flat slab
    # on 3 columns, ell regularised): pedimented portico gable with flush-board
    # tympanum + louvered half-fan + valances, gabled east porch on six turned
    # columns, irregular ell fenestration + south addition/shed, shutters.
    # Bay count: nomination "five bays wide by three deep", gable ends north/
    # south -- the five-bay facade is the east (long) one, modelled so; the
    # north portico front is the three-bay gable end (photo: 3 portico bays).
    s.walls(2.0,12.5,-6.0,8.5,0,7.4); s.roof_gable(2.0,12.5,-6.0,8.5,7.4,10.2,axis="v")
    s.walls(-10.5,2.0,-3.0,3.5,0,6.6,mat="trim"); s.roof_gable(-10.5,2.0,-3.0,3.5,6.6,8.8,axis="u")
    # north portico: two tiers, balcony + ground rails, valances, pediment
    s.box(2.6,11.9,8.5,10.3,3.35,3.6,mat="trim"); s.box(2.6,11.9,8.5,10.3,6.9,7.15,mat="trim")
    s.roof_gable(2.6,11.9,8.5,10.3,7.15,9.35,axis="v",gable="trim",over=0.18)
    for x in (3.2,5.9,8.6,11.3):  # square timber columns, both tiers
        s.box(x-0.17,x+0.17,9.83,10.17,0,3.35,mat="trim")
        s.box(x-0.17,x+0.17,9.83,10.17,3.6,6.9,mat="trim")
    s.rail(((2.6,10.2),(11.9,10.2)),3.6,4.55,n=14)
    s.rail(((2.6,10.2),(11.9,10.2)),0.15,1.05,n=14)
    s.box(2.6,11.9,10.14,10.3,6.5,6.9,mat="trim")   # upper valance
    s.box(2.6,11.9,10.14,10.3,2.95,3.35,mat="trim") # balcony valance
    # central louvered half-fan in the flush-board tympanum
    seg=((2.6,10.32),(11.9,10.32)); a,b=T(*seg[0]),T(*seg[1])
    import math as _math
    arc=[(0.5*_math.cos(_math.pi*i/10),8.05+0.72*_math.sin(_math.pi*i/10)) for i in range(11)]
    s.B.poly(a,b,0.5,1.5,arc,"accent",0.06)
    for dx in (-0.45,0.0,0.45):
        s.box(7.25+dx-0.035,7.25+dx+0.035,10.34,10.4,8.05,8.62-abs(dx)*0.7,mat="trim")
    # east entrance porch: gabled, six turned columns, fanlight + sidelights
    s.roof_gable(12.5,14.2,-0.6,3.4,3.15,4.2,axis="u",gable="trim",over=0.15)
    s.box(12.5,14.2,-0.6,3.4,2.92,3.15,mat="trim")
    for x,y in ((13.9,-0.2),(13.9,3.0),(13.2,-0.2),(13.2,3.0),(12.65,-0.2),(12.65,3.0)):
        s.cyl(x,y,0.09,0,2.92,mat="trim",seg=10)
        s.box(x-0.14,x+0.14,y-0.14,y+0.14,2.62,2.92,mat="trim")
    s.rail(((13.95,-0.35),(13.95,0.55)),0.15,0.95,n=4)
    s.rail(((13.95,2.25),(13.95,3.15)),0.15,0.95,n=4)
    # east facade: five bays, shutters, central door
    seg=((12.5,-6.0),(12.5,8.5))
    for y in (-4.4,-1.6,4.4,7.0):
        for h0,h1 in ((1.1,3.0),(4.2,6.3)):
            s.win(seg,(y+6.0)/14.5,1.0,h0,h1)
            for dy in (-0.82,0.82): s.box(12.5,12.58,y+dy-0.16,y+dy+0.16,h0,h1,mat="accent")
    s.win(seg,(1.4+6.0)/14.5,1.5,0.15,3.1,"door"); s.win(seg,(1.4+6.0)/14.5,1.0,4.2,6.3)
    for y in (0.5,2.3): s.win(seg,(y+6.0)/14.5,0.34,0.4,2.6)  # sidelights
    # north gable end: three bays behind the portico, datestone over the door
    seg=((2.0,8.5),(12.5,8.5))
    for x in (4.2,10.3):
        for h0,h1 in ((1.1,3.0),(4.2,6.3)):
            s.win(seg,(x-2.0)/10.5,1.0,h0,h1)
            for dx in (-0.82,0.82): s.box(x+dx-0.16,x+dx+0.16,8.5,8.58,h0,h1,mat="accent")
    s.win(seg,0.5,1.4,0.15,3.0,"door"); s.win(seg,0.5,1.0,4.2,6.3)
    s.win(seg,0.5,0.72,3.3,4.02,"disc")  # oval 1829 datestone (plain, unlettered)
    # south gable: two bays, no centre windows, two half-round gable windows
    seg=((2.0,-6.0),(12.5,-6.0))
    for x in (4.2,10.3):
        s.win(seg,(x-2.0)/10.5,1.0,1.1,3.0); s.win(seg,(x-2.0)/10.5,1.0,4.2,6.3)
        s.win(seg,(x-2.0)/10.5,0.9,7.7,8.9,"disc")
    # ell: irregular fenestration, south addition + west-end shed
    seg=((-10.5,-3.0),(2.0,-3.0))
    for x in (-9.3,-6.1,-3.8,0.2): s.win(seg,(x+10.5)/12.5,0.9,1.1,2.9)
    for x in (-8.0,-4.9,-1.2): s.win(seg,(x+10.5)/12.5,0.9,4.1,6.0)
    seg=((-10.5,3.5),(2.0,3.5))
    for x in (-8.8,-5.0,-0.8): s.win(seg,(x+10.5)/12.5,0.9,1.1,2.9)
    for x in (-6.9,-2.6): s.win(seg,(x+10.5)/12.5,0.9,4.1,6.0)
    s.win(((-10.5,-3.0),(-10.5,3.5)),0.5,0.9,4.1,6.0)
    s.walls(-6.5,-3.5,-5.2,-3.0,0,3.0,mat="trim")
    s.roof_gable(-6.5,-3.5,-5.2,-3.0,3.0,4.0,axis="v",gable="trim")
    s.win(((-6.5,-5.2),(-3.5,-5.2)),0.5,0.9,1.1,2.6)
    s.walls(-10.5,-8.0,-5.6,-3.0,0,3.6,mat="trim")
    s.roof_gable(-10.5,-8.0,-5.6,-3.0,3.6,4.8,axis="u",gable="trim")
    s.win(((-10.5,-5.6),(-8.0,-5.6)),0.5,1.0,0.15,2.5,"door")
    s.band(2.0,12.5,-6.0,8.5,6.95,7.4,mat="trim",off=0.1)
    s.band(2.0,12.5,-6.0,8.5,0,0.6,mat="accent",off=0.06)
    s.chimney(7.25,7.9,8.8,11.0,w=0.85); s.chimney(7.25,-5.4,8.8,11.0,w=0.85)
    s.chimney(-7.5,0.25,7.8,9.6,w=0.65,mat="accent"); s.chimney(-2.0,0.25,7.8,9.6,w=0.65,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 7.4m/ridge 10.2m (2.5 stories, photos), ell eave 6.6m/ridge 8.8m; Overture height 9.1m between eave and ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
