#!/usr/bin/env python3
"""McGehee Plantation (07000648), 950 Ed Nelson Dr., Senatobia.
Evidence: c.1855 Greek Revival 2-story weatherboard box, low hipped metal roof, full entablature with dentil frieze, corner pilasters, 5-bay center-hall plan, 3-bay 2-story tetrastyle portico with triangular pediment, square columns on brick pedestals, double-leaf door with cobalt sidelights/transom, cast-iron balcony above, 6/6 windows with dark green shutters, side windows ~10 ft tall 2 bays each side, 2 internal stuccoed chimneys, 14-ft ceilings, rear 1-story enclosed shed porch. Text+Photos PDF read/viewed; sources conflict on front compass (text west approach vs photo caption east facade).
MATCH: NRHP point is parcel/road point 82 m east; f1165cb1 (300 m2, 17.9x18.2 m, h6.40) is nearest house-size footprint, east protrusion read as portico; next candidates 51-56 m2 outbuildings rejected. Reassigned, anchor unverified.
Frame: u width 15m at -90deg, v depth 14.5m, principal facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="07000648"; NAME="McGehee Plantation"; GERS="f1165cb1-7d1a-4198-b52d-d71982c56902"
ANG=-90; EAVE=7.6; TOTAL=9.6; W=15; D=14.5
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.16, 0.28, 0.2, 1]; TEXTURE="weatherboard"
ANCHOR=(-89.9543054,34.5599497)
FOOTPRINTS=[
 {'gersId': 'f1165cb1-7d1a-4198-b52d-d71982c56902', 'version': 4, 'outline': [[-89.9542654, 34.5600148], [-89.9544235, 34.5600109], [-89.9544176, 34.5598498], [-89.9542284, 34.5598544], [-89.9542331, 34.5599846], [-89.9542642, 34.5599839], [-89.9542654, 34.5600148]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000142d2faf127d56c053a3a190ae4741402bc24d46157d56c0a773ea6fae47414084ae8e2d157d56c009d68228a947414086bafe13127d56c0c742194fa9474140af50b527127d56c0bfa14b93ad47414097af26aa127d56c0ad646c8dad474140142d2faf127d56c053a3a190ae474140",-89.9543054,34.5599497)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (stage-5 fix round folded in) (portico front at +v/east)
    s.walls(-W2,W2,-D2,D2-3.5,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2-3.5,EAVE,TOTAL,inset=4.5,over=0.45)
    s.walls(-W2+1,W2-1,-D2-2.2,-D2,0,3.4)  # rear enclosed shed porch, walled
    s.roof_shed_v(-W2+1,W2-1,-D2-2.2,-D2,3.0,3.8)
    s.win(((-W2+1,-D2-2.2),(W2-1,-D2-2.2)),0.5,1.2,0.1,2.7,'door')
    for t in (0.2,0.8): s.win(((-W2+1,-D2-2.2),(W2-1,-D2-2.2)),t,1.0,1.0,2.8)
    # Openings/features
    FW=((-W2,D2-3.5),(W2,D2-3.5))
    for t in (0.1,0.3,0.7,0.9):
        s.win(FW,t,1.1,0.9,3.9); s.win(FW,t,1.1,4.6,7.1)
        for du in (-0.85,0.85):  # dark-green shutters
            u=-W2+15*t+du; s.box(u-0.26,u+0.26,D2-3.56,D2-3.44,0.9,3.9,mat='accent')
    s.win(FW,0.5,1.8,0.1,3.4,'door'); s.win(FW,0.5,1.4,4.4,7.1,'door')
    for seg in (((-W2,-D2),(-W2,D2-3.5)),((W2,D2-3.5),(W2,-D2))):
        for t in (0.3,0.7):
            s.win(seg,t,1.1,0.8,3.9); s.win(seg,t,1.1,4.6,7.1)
    for t in (0.25,0.5,0.75): s.win(Bk,t,1.0,4.6,7.0)
    # Features/materials (stage-5)
    for u in (-5.4,-1.8,1.8,5.4):  # tetrastyle square columns on brick pedestals
        s.box(u-0.38,u+0.38,D2-0.78,D2-0.02,0,0.95,mat='roof')
        s.box(u-0.21,u+0.21,D2-0.61,D2-0.19,0.95,7.55,mat='trim')
        s.box(u-0.3,u+0.3,D2-0.7,D2-0.1,7.25,7.55,mat='trim')
    s.box(-6.6,6.6,D2-3.5,D2,7.55,8.0,mat='trim')  # portico entablature, below hip eave
    s.brackets(((-6.6,D2),(6.6,D2)),7.55,n=17)  # dentils
    s.roof_gable(-6.6,6.6,D2-3.5,D2,8.0,9.35,axis='v',over=0.18,mat='roof',gable='trim')  # distinct pediment
    s.box(-1.5,1.5,D2-3.5,D2-2.1,3.95,4.08,mat='trim')  # cast-iron balcony deck
    s.rail(((-1.5,D2-2.15),(1.5,D2-2.15)),4.08,4.95,n=13)
    s.rail(((-1.5,D2-3.5),(-1.5,D2-2.15)),4.08,4.95,n=5); s.rail(((1.5,D2-2.15),(1.5,D2-3.5)),4.08,4.95,n=5)
    for u in (-1.2,0,1.2): s.box(u-0.08,u+0.08,D2-2.6,D2-2.2,3.45,3.95,mat='accent')
    s.band(-W2,W2,-D2,D2-3.5,7.15,7.6,mat='trim')
    for u in (-W2+0.15,W2-0.15):
        s.box(u-0.18,u+0.18,D2-3.65,D2-3.35,0,EAVE,mat='trim')
    s.chimney(-3.5,-2,8.4,10.4,0.9); s.chimney(3.5,-2,8.4,10.4,0.9)
    s.steps(((-W2,D2),(W2,D2)),0.5,w=2.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 9.6m from nomination description + photo proportion; Overture ML height not used.",photo_credit="NRHP nomination (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
