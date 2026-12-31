#!/usr/bin/env python3
"""Sparks, Walter, House (07000002), 408 Roosevelt St., American Falls.
Evidence read/viewed: NPS nomination Section 7 + Photos (see README). 25x34ft 1.5-story Craftsman bungalow, full-width inset front porch 8x25ft facing Roosevelt north, rear gabled porch addition 7.3x14ft, clapboard, intersecting gable asphalt roof exposed rafter tails rakish verge boards, gabled front dormer paired 4/4, brick chimney west, closed-rail porch 4 square pillars on brick piers, triple windows flanking door. Historic photos in Text viewed (1911/1925).
MATCH: Corrected rematch score39.5 dist0.5m area143.4m2 9.8x14.7m, margin over 23.6m candidate; nomination width 25ft (7.6m) narrower than ML width, depth incl porches fits, flagged. Original candidates ~112m east rejected (matcher bug).
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u width 9.8m at -21deg, v depth 14.7m.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (2026-12-30, HELD judge): 25ft historic width inset; triple front windows separated; paired dormer sash; square porch pillars on piers. Identity/footprint caps in README remain honest; no pass claimed."""
import math, sys
from pathlib import Path
REF="07000002"; NAME='Sparks, Walter, House'; GERS="630410cf-ecad-4907-b67c-2f52aa0d9894"
ANG=-21; EAVE=4.0; TOTAL=7.2; W=7.6; D=13.2  # stage-5 historic inset: 25ft width, depth incl. porches, centred in 9.8x14.7m ML
WALL=[0.85, 0.82, 0.74, 1]; ROOF=[0.42, 0.31, 0.25, 1]; ACCENT=[0.24, 0.27, 0.29, 1]; TEXTURE="clapboard"
ANCHOR=(-112.850314500,42.781829250)
FOOTPRINTS=[
 {'gersId': '630410cf-ecad-4907-b67c-2f52aa0d9894', 'version': 4, 'outline': [[-112.850226, 42.781875], [-112.850338, 42.781907], [-112.850403, 42.781783], [-112.850291, 42.781752], [-112.850226, 42.781875]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005f0d501a6a365cc0ae47e17a14644540f22213f06b365cc0b9c1508715644540e65ab4006d365cc0cdc82077116445405245f12a6b365cc092ca1473106445405f0d501a6a365cc0ae47e17a14644540",-112.850314500,42.781829250)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-4.6,4.9,0,EAVE)
    s.roof_gable(-W2,W2,-4.6,4.9,EAVE,TOTAL,axis='v',over=0.35)  # stage-6: tighter eaves, roof mass less oversize
    s.roof_gable(-W2,W2,-1.5,4.9,EAVE,TOTAL-0.9,axis='u',over=0.35)  # intersecting cross gable, lowered (stage-6)
    s.walls(-W2,W2,4.9,D2,0,3.0)  # inset front porch mass
    s.roof_shed_v(-W2,W2,4.9,D2,3.9,3.1,over=0.35)
    s.walls(-2.2,2.2,-D2,-4.6,0,3.1)  # rear gabled porch addition
    s.roof_gable(-2.2,2.2,-D2,-4.6,3.1,4.6,axis='v',over=0.3)

    s.win(F,0.5,1.05,0.7,2.9,'door')
    for cu in (-2.75,-2.05,-1.35,1.35,2.05,2.75):  # triple windows flanking door, separate equal sash
        s.win(F,(cu+W2)/W,0.55,1.05,2.65)
    for cv in (-3.4,-0.8,1.8,4.0):  # regular side sash on main block (stage-6: sides were blank)
        s.win(((-W2,-4.6),(-W2,4.9)),(cv+4.6)/9.5,0.8,1.1,2.7)
        s.win(((W2,4.9),(W2,-4.6)),(4.9-cv)/9.5,0.8,1.1,2.7)
    # stage-6: removed upper side sash floating in roof slopes
    s.win(Bk,0.35,0.9,1.0,2.6); s.win(Bk,0.65,1.0,0.7,2.8,'door')
    # front gabled dormer
    s.walls(-1.15,1.15,4.2,5.9,4.3,5.85)
    s.roof_gable(-1.15,1.15,4.2,5.9,5.85,6.7,axis='v',over=0.22)
    s.win(((-1.15,5.9),(1.15,5.9)),0.36,0.55,4.55,5.55)  # paired 4/4 dormer sash
    s.win(((-1.15,5.9),(1.15,5.9)),0.64,0.55,4.55,5.55)

    s.band(-W2,W2,-4.6,D2,0,0.7,mat='trim',off=0.06)
    for u in (-3.3,-1.15,1.15,3.3):
        s.box(u-0.38,u+0.38,D2-0.42,D2,0,0.9,mat='accent')  # brick piers
        s.box(u-0.2,u+0.2,D2-0.4,D2,0.9,3.1,mat='trim')  # square pillars, full section
    s.rail(((-W2+0.2,D2-0.1),(W2-0.2,D2-0.1)),0.7,1.55,n=13)
    s.chimney(-W2+0.25,1.0,0,7.5,0.75,mat='roof')  # brick (stage-6)
    for hh in (5.4,6.0,6.6,7.15): s.box(-W2-0.18,-W2+0.68,0.55,1.45,hh,hh+0.05,mat='accent')  # thin dark mortar coursing
    s.steps(F,0.5,w=2.0,top=0.7,n=4)
    s.brackets(((-W2,5.2),(W2,5.2)),3.95,n=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 7.2m from nomination form, stories and photo proportion; Overture height 3.987703561782837 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF / Text photo pages")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
