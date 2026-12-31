#!/usr/bin/env python3
"""Hillsborough County Courthouse (85001196), 19 Temple St., Nashua.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1901 two-story red brick courthouse, rock-faced granite basement, granite/cast-stone trim, rusticated corners, moulded + dentil/egg-and-dart cornices, flat roof low parapet (dome removed), north facade five bays symmetrical about projecting central entry, granite steps, pedimented entry surround, eagle pediment at second-story head, tall triple-hung windows with pediments first story; east seven bays segmental-arch first-story windows; 1946 two-story brick addition west/south rising to main first-story head, flat roof, 6/3 and 9/6 sash. Photo 1 (north facade) viewed.
MATCH: Chosen e370a326 v2 score60.6 dist4.0 area925.3 named courthouse, L outline = main + west/south addition. Rejected 1e51155a 246m2 west fragment 14.3m. Identity: confident: name-sim 0.98 'Hillsborough County Court House', score60.6 dist4.0m. Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 18.0deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001196"; NAME='Hillsborough County Courthouse'; GERS="e370a326-22cc-4b9a-b523-62c26452e5cf"
ANG=18.0; EAVE=10.2; TOTAL=11.4; W=27.3; D=26.6
WALL=[0.58, 0.3, 0.25, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.82, 0.8, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-71.464381775,42.761407500)
FOOTPRINTS=[
 {'gersId': 'e370a326-22cc-4b9a-b523-62c26452e5cf', 'version': 2, 'outline': [[-71.4645912, 42.7614667], [-71.4644872, 42.7612299], [-71.464264, 42.7612828], [-71.4642835, 42.761327], [-71.4641267, 42.7613641], [-71.4642268, 42.7615918], [-71.4645451, 42.7615164], [-71.4645297, 42.7614813], [-71.4645912, 42.7614667]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000009a80badcbbdd51c01cbfa6bd77614540475a8528badd51c0619e3afb6f614540732d5a80b6dd51c0ef80fcb671614540a22424d2b6dd51c0e947c32973614540d36c7940b4dd51c09becfa607461454050fb52e4b5dd51c06df310d77b61454017015f1bbbdd51c00faf905e796145405361c7dabadd51c0fe012038786145409a80badcbbdd51c01cbfa6bd77614540",-71.464381775,42.761407500)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.4,19.9,-12.3,14.3,0,10.2)  # 1901 main block, north facade v=14.3
    s.box(-7.7,20.2,-12.6,14.6,10.2,10.75,mat='wall')  # flat roof parapet cap
    s.walls(-12.7,-7.4,-17.4,10.2,0,6.8)  # 1946 west addition strip
    s.walls(-12.7,6.5,-17.4,-12.3,0,6.8)  # 1946 south addition strip
    s.box(-13.0,6.8,-17.7,-12.0,6.8,7.15,mat='roof')
    s.walls(4.2,8.3,14.3,15.4,0,10.2)  # projecting central entry bay
    # Openings/features
    F=((-7.4,14.3),(19.9,14.3)); E=((19.9,-12.3),(19.9,14.3)); Wseg=((-12.7,10.2),(-12.7,-17.4)); Sseg=((-12.7,-17.4),(6.5,-17.4))
    s.win(((4.2,15.4),(8.3,15.4)),0.5,1.9,1.0,4.2,'door')
    for u in (-4.6,0.4,11.6,16.8):
        s.win(F,(u+7.4)/27.3,1.35,2.2,5.6,'rect'); s.win(F,(u+7.4)/27.3,1.35,6.3,9.5,'rect')
        s.box(u-0.95,u+0.95,14.25,14.62,5.65,6.0,mat='trim')  # first-story pediments
    s.win(F,(6.25+7.4)/27.3,1.35,6.3,9.5,'rect')
    for t in (0.1,0.23,0.36,0.5,0.64,0.77,0.9):
        s.win(E,t,1.25,2.2,5.4,'arch'); s.win(E,t,1.25,6.3,9.4,'rect')
    for t in (0.12,0.3,0.48,0.66,0.84):
        s.win(Wseg,t,1.15,1.4,3.8,'rect'); s.win(Wseg,t,1.15,4.3,6.3,'rect')
    for t in (0.18,0.42,0.66,0.88):
        s.win(Sseg,t,1.15,1.4,3.8,'rect'); s.win(Sseg,t,1.15,4.3,6.3,'rect')
    # Refinement
    s.band(-7.4,19.9,-12.3,14.3,0,1.5,mat='trim',off=0.12)  # granite basement
    s.band(-7.4,19.9,-12.3,14.3,9.55,10.2,mat='trim',off=0.16)  # dentil cornice
    s.band(-7.4,19.9,-12.3,14.3,5.85,6.15,mat='trim',off=0.1)
    s.box(3.9,8.6,14.3,15.65,4.35,4.85,mat='trim')  # entry pediment surround
    s.box(4.4,8.1,14.25,14.6,9.6,10.9,mat='trim')  # eagle pediment block (eagle not modelled)
    s.steps(((4.2,15.4),(8.3,15.4)),0.5,w=3.2,top=1.0,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.2m/total 11.4m from nomination stories/dimensions + photo proportion; Overture height 8.816021919250488 checked, not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
