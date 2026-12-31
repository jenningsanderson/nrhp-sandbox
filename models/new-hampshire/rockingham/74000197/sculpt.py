#!/usr/bin/env python3
"""Gov. John Langdon Mansion (74000197), 143 Pleasant St., Portsmouth.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos, cache-rockingham-5).
1784 2.5-story 5-bay Georgian mansion, wings extending rear, Corinthian corner pilasters, nine-panel door with sidelights/four engaged columns/rectangular transom, portico with balustrade railing, modillioned cornices/lintels, scrolled-pediment dormers, hip roof with captain's walk. Photos: white clapboard, dark shutters, 3 front dormers, two tall chimneys, bay window on side, balustraded roof deck.
MATCH: confident reassignment: REJECTED top e6747377 ML fragment 149.3m2 east (neighbor/fragment, no name) and ceb68414 south house; chosen 10ab1f72 named 'Governor John Langdon House' 544.4m2 score55.5 dist14.5, complex plan with rear wings matching text; NRHP point offset east of footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 56deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="74000197"; NAME="Gov. John Langdon Mansion"; GERS="10ab1f72-a912-4aa3-90fa-46adafce0ac9"
ANG=56; EAVE=7.4; TOTAL=10.6
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.28, 0.27, 0.26, 1]; ACCENT=[0.15, 0.15, 0.15, 1]; TEXTURE="clapboard"
ANCHOR=(-70.755853490,43.075305480)
FOOTPRINTS=[
 {'gersId': '10ab1f72-a912-4aa3-90fa-46adafce0ac9', 'version': 2, 'outline': [[-70.7560961, 43.0752194], [-70.7559653, 43.075082], [-70.7558115, 43.0751601], [-70.7558847, 43.0752369], [-70.7557094, 43.075326], [-70.7557729, 43.0753927], [-70.7557228, 43.0754181], [-70.7557804, 43.0754786], [-70.7559276, 43.0754038], [-70.7558642, 43.0753372], [-70.7560961, 43.0752194]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000008588e5e063b051c02b830fcaa08945404b1a48bc61b051c0574277499c894540349c32375fb051c067bb9dd89e894540fe82386a60b051c0e979dc5ca1894540e891f58a5db051c0ed444948a4894540ff2c4c955eb051c0b76dce77a6894540dcb529c35db051c06383e04ca78945404d3dc1b45eb051c020466348a98945403409281e61b051c03f7febd4a6894540e7cd3c1460b051c00b163da6a48945408588e5e063b051c02b830fcaa0894540",-70.755853490,43.075305480)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(4,18,-7,8,0,7.4); s.roof_hip(4,18,-7,8,7.4,10.6,5.0,over=0.35)
    s.walls(-12,4,-2,9,0,6.2); s.roof_hip(-12,4,-2,9,6.2,8.6,4.0,over=0.3)
    s.walls(-24,-12,-8,4,0,5.4); s.roof_gable(-24,-12,-8,4,5.4,8.0,axis='u',over=0.3)
    F=((4,-7),(18,-7)); Bk=((18,8),(4,8)); Rt=((18,-7),(18,8))
    for t in (0.12,0.31,0.69,0.88):
        s.win(F,t,0.95,1.0,3.2); s.win(F,t,0.95,4.3,6.6)
    s.win(F,0.5,1.25,0.7,3.4,'door'); s.win(F,0.5,0.95,4.3,6.6)
    for t in (0.25,0.55,0.85): s.win(Rt,t,0.9,1.0,3.1); s.win(Rt,t,0.9,4.3,6.5); s.win(Bk,t,0.9,1.0,3.1); s.win(Bk,t,0.9,4.3,6.5)
    s.walls(18,19.6,-3.5,0.5,0.8,4.2); s.box(17.9,19.7,-3.7,0.7,4.2,4.45,mat='trim')
    for t in (0.25,0.55,0.85): s.win(((19.6,-3.5),(19.6,0.5)),t,0.75,1.2,3.7)
    for t in (0.25,0.6): s.win(((-12,-2),(4,-2)),t,0.9,1.0,3.0); s.win(((-12,-2),(4,-2)),t,0.9,3.9,5.8)
    s.band(4,18,-7,8,7.0,7.4,mat='trim',off=0.12)
    for u in (4.3,17.7): s.box(u-0.35,u+0.35,-7.25,-6.85,0,7.4,mat='trim')
    s.chimney(6.5,0.5,8.6,11.8,w=1.1,mat='accent'); s.chimney(15.5,0.5,8.6,11.8,w=1.1,mat='accent')
    for u in (7,11,15): s.dormer(u,-5.4,'S',7.7,w=1.2,h=1.5,depth=1.8)
    s.box(8.8,13.2,-8.6,-7,3.6,3.85,mat='trim'); s.rail(((8.8,-8.6),(13.2,-8.6)),3.85,4.6,n=9)
    s.column(9.2,-8.3,0.7,3.6,0.12); s.column(12.8,-8.3,0.7,3.6,0.12); s.steps(F,0.5,w=2.0,top=0.7,n=3)
    s.rail(((7,0.5),(15,0.5)),10.55,11.3,n=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 10.6m from nomination form/storeys + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
