#!/usr/bin/env python3
"""Hill, Ira, House (03001164), Isle La Motte, Grand Isle County, VT.
Evidence: 1822 vernacular limestone house by James Ritchie, 2.5-story eaves-front main block, 3x2 bays, 4-in-12 asphalt gable roof, molded cornice with returns, quarry-faced random-range ashlar, brick chimneys flush at centre of each gable end.
Evidence: Full-width two-story covered wooden porch on east (front) facade, 6 ft deep, turned posts with curved brackets, scrolled second-story balustrade, 3 bays per level; paired half-light main entry, flanking doors partly blocked to windows, paneled doors + centre window above.
Evidence: North gable: three pairs of 2/2 sash, successively shorter by level. South gable: c.1880 two-story Italianate bay window (3 windows per level, curved roof between, brackets).
Evidence: Large 2-story ell south from main block (former c.1822 stone barn, raised/connected c.1840): stone south end, wood clapboard east connecting wall with many openings (6 uneven second-floor windows, 2 doors with flanking windows), corrugated metal roof, asymmetrical longer shallower west slope.
Evidence: Photos: stone main block + long ell forming diagonal L along street; austere masonry, small regular sash.
Match: REASSIGNED to b81071a5 'Ira Hill House' name-sim 0.71, 469.5m2 diagonal L = main block + ell, 39.6m from NRHP point (point sits by town hall). Rejected top-scored e3fcc7ed (50.6m2, 4.4m, outbuilding-scale) and 2f944ebf 'Isle La Motte Town Hall' (13.2m) as neighbours, not this house. footprintProblem merged-complex.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 48 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/refinement (judged, held), stage-5 fix round (candidate,
pending independent re-judge)."""
import sys
from pathlib import Path
REF="03001164"; NAME="Hill, Ira, House"; GERS="b81071a5-b921-42eb-8891-4e1b8407cf47"
ANG=48; EAVE=7.2; TOTAL=9.4
WALL=[0.58, 0.55, 0.49]; ROOF=[0.32, 0.3, 0.29]; ACCENT=[0.2, 0.23, 0.27]; TEXTURE="ashlar"
ANCHOR=(-73.33901027499999, 44.8774199625)
FOOTPRINTS=[
 {'gersId': 'b81071a5-b921-42eb-8891-4e1b8407cf47', 'version': 1, 'outline': [[-73.3390182, 44.8774629], [-73.3390982, 44.8774924], [-73.3392438, 44.8772944], [-73.3391084, 44.8772444], [-73.3389765, 44.8774238], [-73.3388831, 44.8773893], [-73.3388026, 44.8774988], [-73.3389514, 44.8775537], [-73.3390182, 44.8774629]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000ec6f6479b25552c0067a4db4507046407ac8efc8b35552c0893ec4ab51704640bb97a02bb65552c0627bd22e4b70464021f3b7f3b35552c0b14c648b4970464034677dcab15552c0b4dd4e6c4f704640b2eabd42b05552c01faee64a4e7046402fb319f1ae5552c0be2374e151704640bd7b3661b15552c0edfdfcad53704640ec6f6479b25552c0067a4db450704640",-73.33901027499999,44.8774199625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix (judge: ell a long symmetric stone block; bay a boxy block at
    # the porch/gable corner): clapboard ell east connecting wall recessed to
    # the west half of the south facade, stone barn section full width,
    # asymmetrical corrugated-metal ell roof (long shallow west slope), and
    # the Italianate bay rebuilt on the south facade east of the ell.
    s.walls(3.0,16.5,-6.0,5.5,0,7.2)
    s.roof_gable(3.0,16.5,-6.0,5.5,7.2,9.15,axis="u")  # documented 4-in-12
    # ell: stone south section + clapboard connecting section (east wall trim)
    s.walls(-21.0,-13.0,-6.0,4.5,0,6.4)
    s.seg((-13.0,-3.4),(3.0,-3.4),0,6.4,mat="trim")   # clapboard east wall
    s.seg((3.0,4.5),(-13.0,4.5),0,6.4,mat="wall")     # stone west wall
    s.seg((-13.0,-6.0),(-13.0,-3.4),0,6.4,mat="wall") # exposed stone step face
    # asymmetrical ell roof: ridge west of centre, long shallow west slope
    def quad(pts): s.B.g.quad("roof",*[P(T(u,v),h) for u,v,h in pts])
    quad([(-21.3,-6.3,6.4),(-13.0,-6.3,6.4),(-13.0,-2.0,8.4),(-21.3,-2.0,8.4)])
    quad([(-13.0,4.8,6.4),(-21.3,4.8,6.4),(-21.3,-2.0,8.4),(-13.0,-2.0,8.4)])
    quad([(-13.0,-3.7,6.4),(3.2,-3.7,6.4),(3.2,-1.2,8.4),(-13.0,-1.2,8.4)])
    quad([(3.2,4.8,6.4),(-13.0,4.8,6.4),(-13.0,-1.2,8.4),(3.2,-1.2,8.4)])
    quad([(-13.0,-6.3,6.4),(-13.0,-3.7,6.4),(-13.0,-1.2,8.4),(-13.0,-2.0,8.4)])
    s.B.g.triangle("wall",P(T(-21.0,-6.0),6.4),P(T(-21.0,4.5),6.4),P(T(-21.0,-2.0),8.4))
    # full-width two-story east porch, 3 bays, turned posts + brackets
    s.box(3.0,16.5,-7.8,-6.0,3.1,3.35,mat="trim"); s.box(3.0,16.5,-7.8,-6.0,6.55,6.8,mat="trim")
    for u in (3.4,7.8,12.2,16.1):
        s.cyl(u,-7.5,0.11,0,6.55,mat="trim",seg=10)
        s.box(u-0.17,u+0.17,-7.67,-7.33,2.82,3.1,mat="trim")
        s.box(u-0.17,u+0.17,-7.67,-7.33,6.27,6.55,mat="trim")
    s.rail(((3.0,-7.65),(16.5,-7.65)),3.35,4.35,n=16)  # scrolled balustrade, upper only
    # Italianate bay on the south facade (u=3), east of the ell: 3 windows a
    # level, curved-roof band between levels, bracketed cornices
    s.prism([(3.0,-3.4),(3.0,-6.2),(1.6,-5.7),(1.6,-3.9)],0,3.1,mat="trim")
    s.prism([(3.0,-3.45),(3.0,-6.15),(1.65,-5.65),(1.65,-3.95)],3.1,3.42,mat="trim",cap="roof")
    s.prism([(3.0,-3.6),(3.0,-6.0),(1.85,-5.55),(1.85,-4.05)],3.42,6.1,mat="trim")
    s.prism([(3.0,-3.6),(3.0,-6.0),(1.85,-5.55),(1.85,-4.05)],6.1,6.38,mat="trim",cap="roof")
    # front/west-angle segs shifted outward: centroid-based outward() would
    # otherwise offset those windows into the bay prism
    for seg,h0,h1 in ((((1.44,-5.7),(1.44,-3.9)),0.85,2.85),(((3.0,-6.2),(1.6,-5.7)),0.85,2.85),
                      (((1.55,-3.75),(2.95,-3.25)),0.85,2.85),(((1.69,-5.55),(1.69,-4.05)),3.85,5.8),
                      (((3.0,-6.0),(1.85,-5.55)),3.85,5.8),(((1.8,-3.9),(2.95,-3.45)),3.85,5.8)):
        s.win(seg,0.5,0.72,h0,h1)
    s.brackets(((1.6,-5.7),(1.6,-3.9)),3.1,n=4); s.brackets(((1.85,-5.55),(1.85,-4.05)),6.1,n=4)
    # east facade asymmetrical, shifted north: entry + centre window north of
    # centre, blocked flanking doors as windows, upper doors flank the window
    seg=((3.0,-6.0),(16.5,-6.0))
    for u in (6.2,14.6): s.win(seg,(u-3.0)/13.5,1.05,0.9,2.8)
    s.win(seg,(10.4-3.0)/13.5,1.7,0.1,2.9,"door")
    s.win(seg,(11.0-3.0)/13.5,1.05,4.0,6.2)
    for u in (7.8,14.2): s.win(seg,(u-3.0)/13.5,1.1,3.6,6.0,"door")
    s.box(10.68,11.32,-6.14,-6.0,6.38,6.72,mat="accent")  # Masonic datestone
    # north gable: three pairs, successively shorter
    seg=((16.5,-6.0),(16.5,5.5))
    for v in (-2.8,1.8):
        s.win(seg,(v+6.0)/11.5,0.95,0.9,2.9); s.win(seg,(v+6.0)/11.5,0.95,4.0,5.8)
    for v in (-1.6,0.6): s.win(seg,(v+6.0)/11.5,0.8,7.35,8.45)
    # west facade: three windows + blocked balcony door (inferred positions)
    seg=((3.0,5.5),(16.5,5.5))
    for u,h0,h1 in ((6.0,1.0,2.8),(13.5,1.0,2.8),(13.5,4.1,6.1)):
        s.win(seg,(u-3.0)/13.5,0.95,h0,h1)
    s.win(seg,(6.0-3.0)/13.5,1.0,4.0,6.2,mat="wall")
    # ell east, clapboard section: 6 uneven upper windows; ground floor two
    # flanked doors plus, to their south, 3 windows and a single door
    seg=((-13.0,-3.4),(3.0,-3.4))
    for u in (-11.5,-9.2,-6.8,-4.9,-2.2,0.6): s.win(seg,(u+13.0)/16.0,0.9,3.9,5.8)
    for u in (-12.0,-6.6,-1.7): s.win(seg,(u+13.0)/16.0,1.15,0.1,2.6,"door")
    for u in (-10.7,-9.5,-8.3,-7.9,-5.3,-3.0,-0.4): s.win(seg,(u+13.0)/16.0,0.85,0.9,2.6)
    # ell east, stone section: 3 post-and-beam openings + hay door above
    seg=((-21.0,-6.0),(-13.0,-6.0))
    for u in (-19.5,-17.0,-14.5):
        s.box(u-0.95,u+0.95,-6.16,-6.0,2.9,3.18,mat="trim")  # stone lintel
    s.win(seg,(-19.5+21.0)/8.0,1.6,0.2,2.9,mat="wall")
    for du in (-0.42,0.42): s.win(seg,(-19.5+du+21.0)/8.0,0.62,1.0,2.5)
    s.win(seg,(-17.0+21.0)/8.0,1.15,0.1,2.85,"door")
    s.win(seg,(-14.5+21.0)/8.0,1.6,0.1,2.85,"door")
    s.win(seg,(-17.0+21.0)/8.0,1.4,3.8,5.9,"door")  # hay door, only upper opening
    # ell south gable: 4 covered second-floor windows, 2 in the gable, none below
    seg=((-21.0,-6.0),(-21.0,4.5))
    for v in (-4.0,-1.5,1.0,3.5): s.win(seg,(v+6.0)/10.5,0.9,3.9,5.7,mat="accent")
    for v in (-2.9,-1.3): s.win(seg,(v+6.0)/10.5,0.75,6.7,7.8,mat="accent")
    # ell west (all stone): 5 planked upper openings, paired lower windows, doors
    seg=((-21.0,4.5),(3.0,4.5))
    for u in (-18.0,-14.0,-10.0,-6.0,-2.0): s.win(seg,(u+21.0)/24.0,0.9,3.9,5.7,mat="accent")
    for u in (-16.8,-15.2,-9.8,-8.2,-3.2): s.win(seg,(u+21.0)/24.0,0.85,0.9,2.7)
    for u in (-19.5,-4.6): s.win(seg,(u+21.0)/24.0,1.1,0.1,2.6,"door")
    s.band(3.0,16.5,-6.0,5.5,6.75,7.2,mat="trim",off=0.09)
    s.chimney(16.2,-0.25,8.3,9.55,w=0.8,mat="accent"); s.chimney(3.4,-0.25,8.3,9.55,w=0.8,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 7.2m/ridge 9.15m (documented 4-in-12), ell eave 6.4m/ridge 8.4m asymmetrical roof; Overture height 8.7m consistent.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
