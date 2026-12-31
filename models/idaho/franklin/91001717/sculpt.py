#!/usr/bin/env python3
"""Franklin Co-operative Mercantile Institution (91001717), 113 E. Main St., Franklin, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-5).
1870 two-story stone store, about 30x20 ft, rectangular, no wings/porches, south front symmetrical three bays (centered double doors, 1/1 sash each side, two covered windows above), curvilinear false front with outset stone coping masking low-pitch gable roof, rusticated stone front with quoins, cream plaster over stone sides/rear, wood-shingle roof with exposed rafters, no chimney, rear/west doorways walled in, one 6/6 window east, covered windows rear/west second floor, beehive/eye sign and storefront sign (lettering not modelled). Photo 1 (south front, east side visible) viewed.
MATCH: REJECTED top candidate d2857e25 'Franklin Relic Hall' (dist 3.2 m, corrected score 36.8): that is 00001627, named and 70x40 ft log hall. Chosen d5d86134 immediately east of Relic Hall (113 E. Main vs Relic 111 E. Main, numbering eastward), corrected score 29.9, dist 10.1 m, area 93.4 m2, 8.9x10.5 m vs nomination 20 ft front x 30 ft deep (6.1x9.1 m) - depth/width ratio and address order converge; nearest defensible <=25 m, assumptive flagged. Relic nomination's 'immediately to the west' contradicts the address order and footprint ratio (west candidate 88ddfa7d is 13.7 wide x 9.3 deep, wrong ratio); flagged for judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame ANG=0: u=east, v=north (m).
No procedural generator; explicit dimensions from evidence above.
STAGE-5 (2026-12-30): Stage-5 fix: historic block rebuilt at documented 20x30 ft (6.1x9.1 m) scale inset in the outline; curvilinear false front now five stepped courses with outset coping following the curve; cream-plaster sides/rear (stone front only); east side reduced to the one documented 6/6 window, covered/walled openings shown plain. IDENTITY STILL UNRESOLVED, kept flagged unsure-match: nomination address 113 E. Main vs Relic Hall 111 E. Main and footprint depth/width ratio favour the chosen east candidate d5d86134, but Relic Hall Section 7 states the Mercantile sits 'immediately to the west' of the Relic Hall, while the Relic history section states its parcel was 'immediately to the west of the Mercantile building' -- the two nominations contradict each other; boundary descriptions (Mercantile: SW corner of lot 3, block 16, thence N/E/S/W 5 rods; Relic: 5 rods east of SW corner of block 16, thence E/N/W/S 5 rods) do not fix lot 3's position within block 16, so parcel evidence in the nominations cannot resolve east-vs-west. East footprint retained as the nearer/ratio-fitting candidate, NOT asserted as verified; needs parcel/address verification against the Franklin town plat."""
import math, sys
from pathlib import Path
REF="91001717"; NAME="Franklin Co-operative Mercantile Institution"; GERS="d5d86134-ab17-4fa3-be85-4a475d031089"
ANG=0.0; EAVE=6.2; TOTAL=8.0
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="stone"
ANCHOR=(-111.80065175, 42.0173695)
FOOTPRINTS=[
 {'gersId': "d5d86134-ab17-4fa3-be85-4a475d031089", 'version': 1, 'outline': [[-111.800598, 42.017322], [-111.800598, 42.017417], [-111.800705, 42.017417], [-111.800706, 42.017322], [-111.800598, 42.017322]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008dcf64ff3cf35bc02bc0779b370245408dcf64ff3cf35bc07db262b83a024540982f2fc03ef35bc07db262b83a02454081ed60c43ef35bc02bc0779b370245408dcf64ff3cf35bc02bc0779b37024540",-111.80065175,42.0173695)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-4.49,4.45,-5.25,5.25
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1)); SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Historic block at documented scale (20 ft front x 30 ft deep =
    # 6.1 x 9.1 m) inset in the 8.9 x 10.5 m outline, south front aligned.
    # IDENTITY UNRESOLVED (east-vs-west of Relic Hall): see README stage note.
    x0,x1,v0,v1=-3.05,3.05,V0,V0+9.1
    s.walls(x0,x1,v0,v1,0,EAVE,sides="S")                 # rusticated stone front
    s.walls(x0,x1,v0,v1,0,EAVE,mat="trim",sides="NEW")    # cream plaster sides/rear
    s.roof_gable(x0,x1,v0+0.35,v1,EAVE,7.55,axis="v",over=0.35)  # low pitch, exposed rafters
    s.brackets(((x0,v0+0.4),(x0,v1)),EAVE-0.05,n=7)
    s.brackets(((x1,v1),(x1,v0+0.4)),EAVE-0.05,n=7)
    # Curvilinear false front: five stepped courses + outset coping following curve
    for hw,top in ((3.05,6.95),(2.75,7.3),(2.25,7.62),(1.55,7.86),(0.8,8.0)):
        s.box(-hw,hw,v0-0.22,v0+0.06,EAVE,top,mat="wall")
        s.box(-hw-0.1,hw+0.1,v0-0.32,v0-0.02,top-0.16,top,mat="accent")
    s.win(((x0,v0),(x1,v0)),0.5,1.7,0.25,3.15,"door")
    s.win(((x0,v0),(x1,v0)),0.5,0.95,3.3,3.95)           # fixed 4-pane over door
    for t in (0.18,0.82):
        s.win(((x0,v0),(x1,v0)),t,1.15,0.95,3.25)        # 1/1 front sash
        s.win(((x0,v0),(x1,v0)),t,1.0,4.15,6.0,mat="trim")  # covered upper front
    s.win(((x1,v0),(x1,v1)),0.42,0.95,1.2,3.1)           # ONE east 6/6 window only
    s.win(((x0,v1),(x0,v0)),0.68,0.95,4.2,5.9,mat="trim")   # covered west upper
    s.win(((x0,v1),(x0,v0)),0.3,1.0,0.3,2.6,mat="trim")     # walled-in west doorway
    s.win(((x1,v1),(x0,v1)),0.42,0.95,1.2,3.0,mat="trim")   # covered rear lower
    s.win(((x1,v1),(x0,v1)),0.62,0.95,4.2,5.9,mat="trim")   # covered rear upper
    s.box(x0-0.05,x1+0.05,v0-0.3,v0+0.02,3.55,3.95,mat="trim")  # storefront sign band
    for u in (x0+0.3,x1-0.3):                            # rusticated quoins
        for h in (0.6,1.7,2.8,3.9,5.0):
            s.box(u-0.3,u+0.3,v0-0.14,v0+0.05,h,h+0.85,mat="accent")
    s.band(x0,x1,v0,v1,0,0.5,mat="accent",off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.0m from nomination form, story count and photo proportion; Overture height not available.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
