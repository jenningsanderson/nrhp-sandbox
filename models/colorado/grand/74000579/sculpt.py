#!/usr/bin/env python3
"""Sculpt Kauffman House (74000579), NW corner of Pitkin and Lake Ave., Grand Lake.
Evidence (text+photos): It was a square two-story affair to begin with. A large kitchen, a front addition for parlor and upstairs rooms, and a porch were added over the next couple of years. The lake provided ice harvests in the winter to be stored in sawdust for summer use. The house has a hipped and gabled roof, with plain eaves and cornices. There is quite a bit of lovely fishscale design work on the gabled ends of the facades however. The log ends at the corners of the buildin? are braced by vertical logs.
MATCH: score 44.5 dist 15.5m area 109m2 margin 17.5; chosen GERS 0ff69a07-6d27-4588-83a9-bb6a97ffa75d v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 11.3m at 83.2deg, v depth 9.6m, front facade at +v (street side inference where not documented).
Form: 2-story hip roof, log; log house, full porch. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='74000579'; NAME='Kauffman House'; GERS='0ff69a07-6d27-4588-83a9-bb6a97ffa75d'
ANG=83.2; EAVE=6.8; TOTAL=9.7; W=11.3; D=9.6
WALL=[0.42, 0.32, 0.24, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='log'
ANCHOR=(-105.81844478888888,40.250850066666665)
FOOTPRINTS=[{"gersId":'0ff69a07-6d27-4588-83a9-bb6a97ffa75d',"version":2,"outline":[[-105.8184051, 40.2508559], [-105.818398, 40.2509023], [-105.8184773, 40.2509094], [-105.8184835, 40.2508694], [-105.8184978, 40.2508707], [-105.8185085, 40.2508013], [-105.8184677, 40.2507977], [-105.8183875, 40.2507905], [-105.8183777, 40.2508534], [-105.8184051, 40.2508559]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000a0000004cd8c8bf60745ac01b41cf0b1c204440284701a260745ac0df7e0a911d2044402d019dee61745ac026a199cc1d20444033349e0862745ac098480e7d1c20444045b6984462745ac02703f6871c204440dfbf797162745ac0aba5ca411a204440451559c661745ac0bdb497231a20444022fdf67560745ac0e1d231e719204440a551dc4c60745ac0928bd6f61b2044404cd8c8bf60745ac01b41cf0b1c204440',-105.81844478888888,40.250850066666665)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,4.4,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.167,1.05,0.9,2.8,'rect')
    s.win(Bk,0.167,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.833,1.05,0.9,2.8,'rect')
    s.win(Bk,0.833,1.0,0.9,2.8,'rect')
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    s.win(F,0.167,1.05,4.05,5.95,'rect')
    s.win(Bk,0.167,1.0,4.05,5.95,'rect')
    s.win(F,0.5,1.05,4.05,5.95,'rect')
    s.win(Bk,0.5,1.0,4.05,5.95,'rect')
    s.win(F,0.833,1.05,4.05,5.95,'rect')
    s.win(Bk,0.833,1.0,4.05,5.95,'rect')
    s.win(Lf,0.25,1.0,4.05,5.95,'rect'); s.win(Rt,0.25,1.0,4.05,5.95,'rect')
    s.win(Lf,0.75,1.0,4.05,5.95,'rect'); s.win(Rt,0.75,1.0,4.05,5.95,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-3.1,D2),(3.1,D2),(3.1,D2+1.9),(-3.1,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-3.1,D2),(3.1,D2),(3.1,D2+1.9),(-3.1,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-2.85,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(2.85,D2+1.65,0.45,2.95,0.12)
    s.chimney(3.2,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.7m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
