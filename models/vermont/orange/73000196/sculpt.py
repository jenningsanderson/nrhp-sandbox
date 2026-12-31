#!/usr/bin/env python3
"""Chandler Music Hall and Bethany Parish House (73000196), Randolph, Orange County, VT.
Evidence: Chandler Music Hall (north block) + Bethany Parish House (south wing), single entity, two-story, ~90x100ft rectangular plan, rusticated concrete-block water table ~5ft, smooth concrete block above (Sec.7). West music-hall elevation: two-story central pavilion, one-story entrance structure with two round-arched entranceways flanking recess with plaque, slate entrance roof, band of seven square windows above, pediment with round louvered vent, recessed side bays with long round-arch windows. Parish house set back, single round-arch entrance with gable canopy, three rectangular windows + central long round-arch window, plaque. South parish elevation three rows of 9 windows, open wood belfry SW corner; north music-hall 5 recesses, 4 long round-arch windows. Photo 1 viewed (west+south).
Match: named 'Chandler Music Hall and Gallery', point-in-footprint, score 107.3; Bethany Parish House candidate f889c581 (49.2m west) rejected as separate church/parish building west, parish wing is inside chosen merged outline; Kimball Library ca048fbe rejected (separate listing east).
Footprint problem: merged/oversize outline 1084m2 vs documented 90x100ft=836m2, includes adjacent massing; documented complex modelled inside, partition inferred.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -55.0 deg; front at -v.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement;
stage-5 fix round addressing the independent judge's largest discrepancy
(see README/JUDGE.md), pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF='73000196'; NAME='Chandler Music Hall and Bethany Parish House'; GERS='0ee053c5-3aaa-4c54-aa63-3d8fb78c8a1e'
ANG=-55.0; EAVE=8.4; TOTAL=12.2
WALL=[0.73, 0.7, 0.64]; ROOF=[0.3, 0.31, 0.35]; ACCENT=[0.52, 0.49, 0.44]; TEXTURE='ashlar'  # smooth/rusticated concrete block, not brick
ANCHOR=(-72.66554261538462, 43.92572033846154)
FOOTPRINTS=[
 {'gersId': '0ee053c5-3aaa-4c54-aa63-3d8fb78c8a1e', 'version': 2, 'outline': [[-72.6654893, 43.9258038], [-72.6657643, 43.9257562], [-72.6657502, 43.925714], [-72.6657641, 43.9257116], [-72.6657121, 43.9255563], [-72.6656938, 43.9255595], [-72.6656802, 43.925519], [-72.6652159, 43.9255998], [-72.6652946, 43.9258342], [-72.6653743, 43.9258203], [-72.6653799, 43.9258369], [-72.6654521, 43.9258244], [-72.6654832, 43.9258284], [-72.6654893, 43.9258038]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000e000000a1d56e60972a52c09ac129bd80f645400ad6dde19b2a52c0dd88dd2d7ff645408d13baa69b2a52c084b9ddcb7df64540751607e19b2a52c090c3bbb77df645404b83ec069b2a52c0aa8dfba078f6454099092bba9a2a52c04580d3bb78f64540102620819a2a52c0cf69166877f64540dfd1b5e5922a52c09217e30d7af64540254dcd2f942a52c058422dbc81f645405486167e952a52c0883c934781f645409c7a9395952a52c00b77d3d281f645407da367c4962a52c05febf76981f645406502d946972a52c0a0da858b81f64540a1d56e60972a52c09ac129bd80f64540',-72.66554261538462,43.92572033846154)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-13.7,13.7,-15.2,15.2,0,8.4)
    s.roof_gable(-13.7,13.7,-15.2,15.2,8.4,12.2,axis="v")
    s.walls(-4.5,6.5,-17.4,-15.2,0,7.8)
    s.roof_gable(-4.5,6.5,-17.4,-14.6,7.8,10.6,axis="v")
    s.box(-3.4,5.4,-19.2,-17.4,0,3.6,mat="wall")
    for u in (-1.9,3.9): s.win(((-3.4,-19.2),(5.4,-19.2)),(u+3.4)/8.8,1.85,0.15,3.15,"arch")  # two round-arched entranceways
    for u in (0.45,1.55): s.win(((-3.4,-19.2),(5.4,-19.2)),(u+3.4)/8.8,0.62,1.25,1.9)  # two small square windows in recess
    for i in range(7): s.win(((-4.5,-17.4),(6.5,-17.4)),(i+0.5)/7,0.85,5.6,6.9)
    s.win(((-4.5,-17.4),(6.5,-17.4)),0.5,1.1,8.6,9.7,"disc")
    for u in (-10.5,10.5):
        s.win(((-13.7,-15.2),(13.7,-15.2)),(u+13.7)/27.4,1.35,4.6,7.6,"arch")
        s.win(((-13.7,-15.2),(13.7,-15.2)),(u+13.7)/27.4,1.0,1.0,2.4)
    s.win(((-13.7,-15.2),(13.7,-15.2)),0.14,1.5,0.15,3.0,"arch")
    for u in (-11.5,-8.6,-5.7): s.win(((-13.7,-15.2),(13.7,-15.2)),(u+13.7)/27.4,1.15,1.1,3.4)
    s.win(((-13.7,-15.2),(13.7,-15.2)),0.5,1.5,4.4,7.7,"arch")
    for v in (-11,-5.5,0,5.5,11):
        s.win(((13.7,-15.2),(13.7,15.2)),(v+15.2)/30.4,1.35,4.6,7.6,"arch")
    for i in range(9):  # south parish elevation: three regular rows of nine
        v=-13.6+i*3.4
        for h0,h1 in ((0.7,2.2),(3.2,4.9),(5.8,7.5)): s.win(((-13.7,-15.2),(-13.7,15.2)),(v+15.2)/30.4,1.05,h0,h1)
    for u in (-9,-4.5,0,4.5,9): s.win(((-13.7,15.2),(13.7,15.2)),(u+13.7)/27.4,1.2,2.2,5.4,"arch")
    s.steps(((-3.4,-19.2),(5.4,-19.2)),0.5,w=4.5,top=0.5,n=3)

    s.band(-13.7,13.7,-15.2,15.2,0,1.5,mat="accent",off=0.07)
    s.band(-13.7,13.7,-15.2,15.2,7.95,8.4,mat="trim",off=0.12)
    s.box(-3.7,5.7,-19.5,-17.2,3.6,3.95,mat="roof")
    s.box(-2.2,4.2,-19.45,-19.2,2.75,3.25,mat="trim")
    s.box(-12.6,-6.4,-15.45,-15.2,3.65,4.15,mat="trim")
    for dx in (-0.8,0.8):
        for dy in (-0.8,0.8): s.column(-12.9+dx,-14.4+dy,8.4,10.6,r=0.13)
    s.pyramid(-12.9,-14.4,1.45,1.45,10.6,12.0,mat="roof")

    # --- stage-5 fix: west identity elevation, parish setback/canopy, block texture ---
    s.roof_hip(-3.7,5.7,-19.55,-17.1,3.95,4.75,inset=1.15)  # slate entrance-structure roof
    s.box(-0.15,2.15,-19.48,-19.2,2.15,2.85,mat="trim")  # plaque in recess (lettering as band)
    s.box(0.05,1.95,-19.56,-19.46,2.38,2.62,mat="accent")
    for i in range(7):  # seven square pavilion windows: recess frames + ornamental sash cross
        u=-4.5+11*(i+0.5)/7
        s.box(u-0.58,u+0.58,-17.58,-17.4,6.9,7.05,mat="trim"); s.box(u-0.58,u+0.58,-17.58,-17.4,5.45,5.6,mat="trim")
        s.box(u-0.03,u+0.03,-17.62,-17.44,5.6,6.9,mat="trim"); s.box(u-0.43,u+0.43,-17.62,-17.44,6.22,6.3,mat="trim")
    for i,w in enumerate((9.6,7.6,5.4,3.2)):  # flush-board pediment over pavilion (stepped)
        s.box(1-w/2,1+w/2,-17.62,-17.38,7.85+i*0.62,8.42+i*0.62,mat="trim")
    for h in (9.05,9.35,9.65): s.box(0.62,1.38,-17.66,-17.42,h,h+0.09,mat="accent")  # round louvered vent slats
    for u in (-10.5,10.5):  # recessed front bays: rusticated lower panel + frame
        s.box(u-1.25,u+1.25,-15.48,-15.2,0.2,3.6,mat="accent")
        s.box(u-1.05,u+1.05,-15.56,-15.36,7.6,7.85,mat="trim"); s.box(u-1.05,u-0.88,-15.56,-15.36,4.35,7.85,mat="trim"); s.box(u+0.88,u+1.05,-15.56,-15.36,4.35,7.85,mat="trim")
    s.band(-13.7,13.7,-15.2,15.2,1.5,1.72,mat="trim",off=0.12)  # beveled coping over rusticated water table
    for u in range(-12,13,3): s.box(u-0.05,u+0.05,-15.42,-15.24,0.05,1.5,mat="trim")  # block joints, front
    s.roof_gable(-10.6,-8.4,-16.35,-15.0,3.35,4.45,axis="v")  # steep gable canopy, parish entrance
    for u in (-10.35,-8.65): s.column(u,-16.15,0.1,3.35,r=0.11)
    for u in (-11.5,-8.6,-5.7): s.box(u-0.85,u+0.85,-15.48,-15.24,3.42,3.72,mat="trim")  # exaggerated flat arches
    s.box(-1.15,1.15,-15.52,-15.24,3.55,4.05,mat="trim")  # parish plaque under central arch window
    s.box(-5.85,-5.55,-15.55,-15.2,0,8.4,mat="trim")  # setback joint, parish vs music hall
    for v in (-11,-5.5,0,5.5,11):  # north recess frames (borders only, windows stay visible)
        s.box(13.7,13.94,v-1.05,v+1.05,7.65,7.9,mat="trim"); s.box(13.7,13.94,v-1.05,v-0.88,4.3,7.9,mat="trim"); s.box(13.7,13.94,v+0.88,v+1.05,4.3,7.9,mat="trim")
    s.rail(((-14.35,-15.2),(-11.45,-15.2)),8.4,9.05,n=7)  # open belfry rail, SW corner
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.4m, gable ridge 12.2m from photo proportions; Overture height 7.8m near eave. Documented plan 90x100ft modelled inside merged 1084m2 outline.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
