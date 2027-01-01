#!/usr/bin/env python3
"""Chicago, St. Paul, Minneapolis, and Omaha Depot (86001286), Fourth St. at First Ave., Westbrook.
Evidence read/viewed: NPS nomination Text (Section 7/description) + Photos PDF, cache-mn3.
Single-story frame depot c.1900 measuring approximately 24x70 ft, north of former main-line track, west side fronts First Avenue, simple hipped roof with rolled asphalt deeply overhung with large brackets under eaves, shiplap siding; eastern end passenger waiting room/agent office, western end freight depot separated by agent/telegraph office, three loading docks (main line, siding north, First Avenue), large windows south and east in passenger area. Photo 1 viewed: west freight end with large door, long south side, hip roof, two brick chimneys, brackets.
MATCH: REJECTED top candidate cee3c1a7 score 90.0 area 1249.0 m2: 111.7x14.6 m strip, five times nomination 24x70 ft (7.3x21.3 m, 156 m2) - merged/platform strip, wrong building as a whole. Chosen second candidate 97ff5fbc score 33.4, dist 6.6 m, area 261.5 m2, 28.2x9.8 m E-W rectangle immediately south; model sized to nomination 21.3x7.3 m centred in footprint (footprint likely includes dock/platform). identity_held: score just below 34, assumptive nearest-defensible match.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86001286"; NAME="Chicago, St. Paul, Minneapolis, and Omaha Depot"; GERS="97ff5fbc-4360-40ae-bc73-24b8f352dd0a"
ANG=0.0; EAVE=3.6; TOTAL=5.6
WALL=[0.45, 0.36, 0.28, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.14, 0.15, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-95.43530918,44.03975558)
FOOTPRINTS=[
 {'gersId': '97ff5fbc-4360-40ae-bc73-24b8f352dd0a', 'version': 2, 'outline': [[-95.4351678, 44.0397909], [-95.4355197, 44.0397875], [-95.4355151, 44.0397065], [-95.4351755, 44.0397021], [-95.4351678, 44.0397909]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006d510bcad9db57c0d61643de17054640e110058edfdb57c012a5bdc11705464082dab97adfdb57c02578431a150546404f2157ead9db57c0908a5af5140546406d510bcad9db57c0d61643de17054640",-95.43530918,44.03975558)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # STAGE1
    s.walls(-13.5,7.8,-4.65,2.65,0,3.6)  # 21.3x7.3 m (70x24 ft) depot, freight west, passenger east
    s.roof_hip(-13.5,7.8,-4.65,2.65,3.6,5.6,4.2,over=0.85)  # deeply overhung hip
    # STAGE2
    S=((-13.5,-4.65),(7.8,-4.65)); N=((7.8,2.65),(-13.5,2.65))
    for t in (0.68,0.8,0.92): s.win(S,t,1.25,1.0,2.9)  # passenger large windows, east/south
    s.win(S,0.56,1.1,0.25,2.7,'door'); s.win(S,0.47,1.1,1.0,2.8)  # agent office
    s.win(S,0.18,2.2,0.5,3.0,'door')  # freight door to main line
    s.win(((-13.5,2.65),(-13.5,-4.65)),0.5,2.4,0.5,3.0,'door')  # west freight door to First Ave
    s.win(((7.8,-4.65),(7.8,2.65)),0.5,1.25,1.0,2.9)  # east passenger window
    for t in (0.2,0.45,0.7,0.9): s.win(N,t,1.1,1.0,2.8)
    s.win(N,0.32,2.0,0.5,3.0,'door')  # north freight/siding door
    # STAGE3
    s.brackets(S,3.55,n=14); s.brackets(N,3.55,n=14)  # large eave brackets
    s.box(-11.5,-6.5,-6.3,-4.65,0,0.85,mat='trim')  # south loading dock
    s.box(-15.2,-13.5,-3.2,1.2,0,0.85,mat='trim')  # west loading dock
    s.box(-8.5,-3.5,2.65,4.1,0,0.85,mat='trim')  # north loading dock
    s.chimney(-2.0,-1.0,4.6,6.1,0.65); s.chimney(3.5,-1.0,4.6,6.1,0.65)  # two brick chimneys in photo
    s.box(2.6,7.4,-4.82,-4.62,3.05,3.4,mat='trim')  # station sign band, lettering not modelled
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.6m from nomination description + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
