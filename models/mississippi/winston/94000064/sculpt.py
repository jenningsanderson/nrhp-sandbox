#!/usr/bin/env python3
"""Smyth, Benjamin Franklin, House (94000064), 207 Smyth Rd., Louisville.
Evidence: Hall-and-parlor weatherboard house enlarged with frame addition, side-gable roof, exterior shouldered brick end chimneys, west main facade four bays (central paired single-leaf doors, outer paired 3/1 sash), full gallery with brick deck, balustrade and box columns under shed roof, rear porch/carport. Photos 1-2 viewed.
MATCH: score 30.0 polygon-overlap, only substantial footprint inside nominated parcel, area 366.8 m2 incl rear addition/carport; flagged complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at 90deg, +v toward front (180deg from east). Blocks (ou,ov,W,D,eave,roof): [(0, 6, 17, 10, 4.2, 'gable_u'), (3, -7, 12, 12, 3.6, 'gable_v')].
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent judge's largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF='94000064'; NAME='Smyth, Benjamin Franklin, House'; GERS='b84aaf90-c1ac-4d8a-beeb-fac4e110a884'
ANG=90; EAVE=4.2; TOTAL=7.0; W=17; D=10
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE='clapboard'
ANCHOR=(-89.0742415,33.0975353)
FOOTPRINTS=[
 {'gersId': 'b84aaf90-c1ac-4d8a-beeb-fac4e110a884', 'version': 4, 'outline': [[-89.0742713, 33.0976202], [-89.0742768, 33.0975589], [-89.0744143, 33.0975677], [-89.0744246, 33.0974537], [-89.0742044, 33.0974398], [-89.0741996, 33.0974934], [-89.0741237, 33.0974886], [-89.0741177, 33.0975556], [-89.0741936, 33.0975604], [-89.0741886, 33.097615], [-89.0742713, 33.0976202]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b000000032269dcc04456c0e93697d17e8c404080b67af3c04456c085775ecf7c8c4040b4363234c34456c0ae5230197d8c404025c1655fc34456c0e62fe35c798c404009cecfc3bf4456c0152a49e8788c404015d8adafbf4456c0b549eaa97a8c4040f2d65471be4456c0cd5da6817a8c404081632a58be4456c055c5afb37c8c4040a4648396bf4456c03db1f3db7c8c40401baf8a81bf4456c0ad4cf8a57e8c4040032269dcc04456c0e93697d17e8c4040',-89.0742415,33.0975353)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (footprint-rooted documented blocks)
    s.walls(-8.5,8.5,1.0,11.0,0,4.2)
    s.roof_gable(-8.5,8.5,1.0,11.0,4.2,7.0,axis='u',over=0.35)
    s.walls(-3.0,9.0,-11.0,1.2,0,3.6)  # Stage-5: rear addition joined to the main block, no gap
    s.roof_gable(-3.0,9.0,-11.0,1.2,3.6,5.8,axis='v',over=0.35)
    # Openings/features (bay rhythm from nomination/photos)
    F=((-8.5,11.0),(8.5,11.0)); Bk=((8.5,1.0),(-8.5,1.0))
    Lf=((-8.5,1.0),(-8.5,11.0)); Rt=((8.5,11.0),(8.5,1.0))
    for u in (-6.4,-3.2,3.2,6.4):  # four-bay facade, paired 3/1 sash
        for du in (-0.42,0.42): s.win(F,(u+du+8.5)/17,0.66,0.9,3.55)
    for t in [0.167, 0.5, 0.833]:
        s.win(Lf,t,0.95,0.90,3.70,'rect'); s.win(Rt,t,0.95,0.90,3.70,'rect')
        s.win(Bk,t,0.95,0.90,3.70,'rect')
    s.win(F,0.468,0.95,0.15,2.65,"door"); s.win(F,0.532,0.95,0.15,2.65,"door")  # paired front doors
    for t in [0.25,0.55,0.85]:  # rear addition fenestrated
        s.win(((9.0,-11.0),(9.0,1.2)),t,0.95,1.0,2.9); s.win(((-3.0,1.2),(-3.0,-11.0)),t,0.95,1.0,2.9)
    s.win(((9.0,-11.0),(-3.0,-11.0)),0.35,0.95,1.0,2.9); s.win(((9.0,-11.0),(-3.0,-11.0)),0.72,1.1,0.15,2.5,"door")
    s.win(Lf,0.5,0.7,4.55,5.55); s.win(Rt,0.5,0.7,4.55,5.55)  # half-story loft windows in gable ends
    # Details (porch, chimneys, documented features)
    s.box(-8.5,8.5,11.0,13.2,0.25,0.5,mat="trim")  # gallery deck
    s.roof_shed_v(-8.5,8.5,11.0,13.2,3.98,3.42,over=0.2)  # raised gallery roof, facade reads
    for i in range(6): s.column(-8.5+17*i/5,13.0,0.5,3.48,0.15)
    s.rail(((-8.5,13.1),(-1.1,13.1)),0.5,1.35,n=8)
    s.rail(((1.1,13.1),(8.5,13.1)),0.5,1.35,n=8)
    s.steps(((-8.5,13.2),(8.5,13.2)),0.5,w=2.4,top=0.5,n=3)
    s.box(-9.25,-8.35,5.55,6.45,0,4.4,mat="accent"); s.box(8.35,9.25,5.55,6.45,0,4.4,mat="accent")  # chimney shoulders
    s.chimney(-8.8,6,4.2,8.05,0.85,mat="accent"); s.chimney(8.8,6,4.2,8.05,0.85,mat="accent")  # full-height shouldered chimneys
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
