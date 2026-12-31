#!/usr/bin/env python3
"""Bedford Town Hall (84000530), 70 Bedford Center Rd., Bedford.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1910 1.5/2-story clapboard town hall 95x53ft, granite foundation, pedimented west front on Bedford Center Rd, long elevation Church Rd; three-bay facade, four-column Roman Doric portico, entablature triglyphs/dentils, corner pilasters, central double doors with transom/sidelights, paired 8/2 windows above, single flanking, circular pediment window; N/S sides six bays, central four with paneled spandrels, 8/2 lower and arched tracery upper; rear five bays, basement sliding doors; two brick chimneys south roof slope, asbestos roof. Photo 1 (west+south) viewed.
MATCH: Chosen 17db0291 v3 score74.1 dist15.9 area516.7 named Bedford Town Hall. Rejected 7d4cb24d Bedford Public Television Studio (23.9m, behind/east) and 7612e2fa large complex 65m. Identity: confident: name-sim 1.00 'Bedford Town Hall', score 74.1, dist 15.9m, 31x16.9m footprint vs 95x53ft nomination (portico included). Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at -73.0deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84000530"; NAME='Bedford Town Hall'; GERS="17db0291-3d81-49a9-ab2a-b94ccf9639b0"
ANG=-73.0; EAVE=9.0; TOTAL=14.6; W=16.9; D=31.0
WALL=[0.94, 0.93, 0.88, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-71.515437200,42.946588200)
FOOTPRINTS=[
 {'gersId': '17db0291-3d81-49a9-ab2a-b94ccf9639b0', 'version': 3, 'outline': [[-71.5152859, 42.9467022], [-71.51565, 42.9466198], [-71.5155885, 42.9464742], [-71.5152244, 42.9465566], [-71.5152859, 42.9467022]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c125b671fae051c08f06a6892d794540ac8bdb6800e151c07f5f6dd62a794540666ce866ffe051c0fec00b11267945407a06c36ff9e051c00f6844c428794540c125b671fae051c08f06a6892d794540",-71.515437200,42.946588200)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.45,8.45,-11.0,15.5,0,9.0)  # main block; portico occupies west v -15.5..-11
    s.roof_gable(-8.45,8.45,-15.5,15.5,9.0,14.6,axis='v',over=0.5)  # pedimented gable over portico+main
    s.box(-8.45,8.45,-15.5,-11.0,0,0.85,mat='trim')  # portico podium/granite steps base
    for u in (-7.4,-2.5,2.5,7.4): s.column(u,-14.9,0.85,9.0,0.42)  # four Doric columns
    # Openings/features
    F=((-8.45,-11.0),(8.45,-11.0)); Bk=((8.45,15.5),(-8.45,15.5)); Lf=((-8.45,15.5),(-8.45,-11.0)); Rt=((8.45,-11.0),(8.45,15.5))
    s.win(F,0.5,1.9,0.85,3.7,'door')
    for u in (-5.6,5.6):
        s.win(F,(u+8.45)/16.9,1.0,1.3,3.6,'rect'); s.win(F,(u+8.45)/16.9,1.0,4.8,7.4,'rect')
    for u in (-1.0,1.0): s.win(F,(u+8.45)/16.9,1.15,4.8,7.6,'rect')  # paired central upper
    s.win(((-8.45,-15.5),(8.45,-15.5)),0.5,1.9,10.6,12.5,'disc')  # circular pediment window
    for seg in (Lf,Rt):
        for t in (0.1,0.26,0.42,0.58,0.74,0.9):
            s.win(seg,t,1.05,1.5,4.0,'rect')
            if 0.2<t<0.8: s.win(seg,t,1.05,5.0,8.2,'arch')
            else: s.win(seg,t,1.05,5.0,7.6,'rect')
    for t in (0.18,0.36,0.5,0.64,0.82): s.win(Bk,t,1.0,1.6,4.1,'rect')
    s.win(Bk,0.5,2.6,0.1,2.4,'door')  # rear basement sliding door
    # Refinement
    s.band(-8.45,8.45,-11.0,15.5,0,0.85,mat='trim',off=0.08)
    s.band(-8.45,8.45,-15.5,15.5,8.45,9.0,mat='trim',off=0.14)  # entablature
    s.chimney(3.4,-2.0,10.5,15.2,w=0.95,mat='accent'); s.chimney(3.4,9.0,10.5,15.2,w=0.95,mat='accent')  # south slope
    for u in (-8.2,8.2): s.box(u-0.35,u+0.35,-11.25,-10.95,0.85,9.0,mat='trim')  # corner pilasters
    s.steps(((-8.45,-15.5),(8.45,-15.5)),0.5,w=5.0,top=0.85,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 14.6m from nomination stories/dimensions + photo proportion; Overture height 7.384207725524902 checked, not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
