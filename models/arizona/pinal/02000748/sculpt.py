#!/usr/bin/env python3
"""S.S. Blinky Jr. Building (02000748), 511 W. Second St., Casa Grande.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-az4-0). S.S. Blinky Jr. Building: Streamline Moderne auto showroom, concrete block smooth white stucco, ship imagery with curving bow at east end, round windows, large horizontal band of steel-framed display windows, flat roof, stainless railings, two stories (upper central block), anchor/name on bow (lettering not modelled). Photo: long white showroom, raised central block, canopy left, bow right.
MATCH: score 20.9, dist 19.1m, area 572.5m2, 42m long ship-form polygon with tapered bow; nearest by 13.2 margin. Exact polygon prism + bow cylinder. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -22.1deg from footprint longest edge; modelled walls are the
decomposed footprint rectangles/polygon in build(), openings only on those walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000748"; NAME="S.S. Blinky Jr. Building"; GERS="049e320f-4910-4160-837e-d9c99e187f4e"
ANG=-22.1; EAVE=4.8; TOTAL=8.6
WALL=[0.94, 0.92, 0.88]; ROOF=[0.35, 0.36, 0.38]; ACCENT=[0.12, 0.22, 0.26]; TEXTURE="stucco"
ANCHOR=(-111.75884207,32.87962625)
FOOTPRINTS=[{'gersId': '049e320f-4910-4160-837e-d9c99e187f4e', 'version': 4, 'outline': [[-111.759018, 32.8796161], [-111.7590182, 32.8795891], [-111.7588299, 32.8795881], [-111.7588143, 32.8796203], [-111.7587256, 32.8795898], [-111.7586458, 32.8795894], [-111.7586391, 32.8795872], [-111.7586025, 32.879587], [-111.7586019, 32.879669], [-111.7589381, 32.8797845], [-111.7590026, 32.8796521], [-111.7590553, 32.8796524], [-111.7590556, 32.8796163], [-111.759018, 32.8796161]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e000000d2c43bc093f05bc07d44a74297704040678412c193f05bc0833529609670404086ee48ab90f05bc0b3b9c557967040402d8fda6990f05bc0e8b2e26597704040d5a8d1f58ef05bc09572086696704040db0f1da78df05bc04274ad6296704040e1fd028b8df05bc078fd3850967040407c0a80f18cf05bc04e7e8b4e96704040becbfbee8cf05bc00b2769fe987040400ecc1b7192f05bc08c834bc79c7040400e25a47f93f05bc0caada47098704040c056ae5c94f05bc088ec2873987040401f76f05d94f05bc0a7c3544497704040d2c43bc093f05bc07d44a74297704040",-111.75884207,32.87962625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def _box(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    s.box=_box  # uv-aligned boxes (lib box yaw misaligns on angled frames)
    def rect(u0,u1,v0,v1,h,cap='accent'):
        s.walls(u0,u1,v0,v1,0,h); s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h-0.02,h,mat='wall',cap=cap)

    POLY=[(-14.8,-7.2),(-13.7,-10.0),(2.6,-3.5),(2.7,0.4),(11.6,0.4),(18.5,3.1),(19.2,3.1),(22.4,4.4),(19.0,12.8),(-14.9,12.8),(-15.0,-3.0),(-19.6,-4.8),(-18.1,-8.5)]
    s.prism(POLY,0,4.8,mat='wall',cap='accent')
    s.box(-6,7,1.0,9.4,4.8,7.2,mat='wall')  # small centred upper block, set back: roof terrace/deck around it
    s.cyl(18.2,8.3,4.2,0,4.8,mat='wall',seg=16)  # curving bow
#STAGE2
    F=((-14.9,12.8),(19.0,12.8)); Up=((-6,9.4),(7,9.4))
    s.win(F,0.045,2.6,0.1,3.3)  # metal roll-down garage door, west end
    for t in (0.17,0.27,0.37,0.47): s.win(F,t,3.1,0.55,3.6)  # horizontal steel display band, kick plate to ceiling
    Bow=((19.0,12.8),(22.4,4.4))
    for t in (0.22,0.48): s.win(Bow,t,2.6,0.55,3.6)  # display band curving round bow
    s.win(F,0.555,1.1,0.15,3.2,'door')  # glass/steel entry right of display windows
    s.win(F,0.625,1.9,0.15,3.3,'door')  # large freight door
    s.win(F,0.685,0.8,2.15,2.95,'disc')  # false round niche left of porthole groupings
    for t in (0.735,0.775,0.835,0.875,0.915): s.win(F,t,0.95,2.15,3.1,'disc')  # five first-floor portholes, 2+3
    for t in (0.3,0.7): s.win(Up,t,1.05,4.85,6.9,'door')  # two doors onto roof deck
    for t in (0.5,): s.win(Up,t,1.4,5.5,6.7)
    Bk=((11.6,0.4),(2.7,0.4))
    for t in (0.3,0.7): s.win(Bk,t,2.0,1.0,3.0)
#STAGE3
    s.box(-6.2,7.2,9.15,9.65,7.2,7.45,mat='trim')  # upper block parapet cap
    s.box(-7.5,8.5,9.4,12.75,4.72,4.86,mat='trim')  # terrace/deck slab in front of set-back block
    for a,b,h in ((-7.5,-3.0,5.75),(-3.0,2.0,5.45),(2.0,8.5,5.15)):  # parapet curving/stepping down to pipe railing
        s.box(a,b,12.55,12.85,4.8,h,mat='wall')
    s.rail(((-7.5,12.7),(8.5,12.7)),5.15,5.85,n=16)  # stainless pipe railing on deck edge
    s.rail(((-7.5,12.7),(-7.5,9.4)),4.85,5.7,n=4); s.rail(((8.5,9.4),(8.5,12.7)),4.85,5.7,n=4)
    s.column(-4.5,5.0,7.2,8.6,0.05,mat='trim')  # documented aerial on deck
    s.box(-4.85,-4.15,4.95,5.05,8.25,8.35,mat='trim')
    s.box(17.55,17.75,12.8,13.0,1.5,3.1,mat='trim')  # anchor on bow (name lettering not modelled)
    s.box(17.15,18.15,12.8,13.0,2.55,2.75,mat='trim'); s.box(17.3,18.0,12.8,13.0,1.5,1.68,mat='trim')
    s.box(-19.6,-14.9,-4.8,3.0,3.45,3.65,mat='trim')  # attached west canopy
    for v in (-4.2,2.4): s.column(-19.3,v,0,3.45,0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 7.4m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
