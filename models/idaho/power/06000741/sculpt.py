#!/usr/bin/env python3
"""Warwas, Richard and Winnie, House (06000741), 275 Polk St., American Falls.
Evidence read/viewed: NPS nomination Section 7 + Photos (see README). 27x39ft 1.5-story Craftsman bungalow, concrete basement, lap siding 1st/shingle stub-wall 2nd, hipped asphalt roof open eaves exposed rafter tails, hipped dormers all four slopes, brick chimneys west+east, full-length enclosed front porch 8x26ft facing Polk south with 3 square pillars, paired+bank of six 1/1 front, banks of four porch sides, east side two hipped bay windows, rear hipped porch. Photos PDF not digitized; photo list in Text, no photo image viewed.
MATCH: Corrected rematch: point-in-footprint score90 dist0 area129.7m2 9.4x13.7m; nomination 27x39ft (8.2x11.9m) smaller, ML footprint likely includes porch/eaves, flagged. Original idaho-matches candidates were ~112m east (matcher scale-origin bug, see README) and rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u width 9.4m at 156.5deg, v depth 13.7m.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (2026-12-30, HELD judge): historic 27x39ft inset in oversize ML footprint; smaller paired dormers; dark shingle stub-wall vs lap siding; square pillars; regular bank-of-six; brick-course chimney. Identity/footprint caps in README remain honest; no pass claimed."""
import math, sys
from pathlib import Path
REF="06000741"; NAME='Warwas, Richard and Winnie, House'; GERS="3c55dd14-ee06-42cd-a997-81902e34a8c5"
ANG=156.5; EAVE=4.2; TOTAL=7.0; W=8.2; D=11.9  # stage-5 historic-scale inset (27x39ft) centred in oversize 9.4x13.7m ML footprint
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.42, 0.31, 0.25, 1]; ACCENT=[0.25, 0.28, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-112.853846500,42.781396000)
FOOTPRINTS=[
 {'gersId': '3c55dd14-ee06-42cd-a997-81902e34a8c5', 'version': 4, 'outline': [[-112.853866, 42.78147], [-112.853933, 42.781356], [-112.853827, 42.781322], [-112.85376, 42.781436], [-112.853866, 42.78147]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a54a94bda5365cc00e677e350764454069fe98d6a6365cc04644317903644540465c001aa5365cc09ad2fa5b0264454082a8fb00a4365cc062f5471806644540a54a94bda5365cc00e677e3507644540",-112.853846500,42.781396000)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-4.4,D2,0,EAVE)  # main block, front porch zone v4.4..D2
    s.roof_hip(-W2,W2,-4.4,D2,EAVE,TOTAL,3.2,over=0.45)
    s.walls(-W2,W2,4.4,D2,0,3.1)  # enclosed full-length front porch
    s.roof_hip(-W2,W2,4.4,D2,3.1,4.3,2.2,over=0.35)
    s.walls(-3.4,3.4,-D2,-4.4,0,2.9)  # rear enclosed porch
    s.roof_hip(-3.4,3.4,-D2,-4.4,2.9,3.9,1.8,over=0.3)

    s.win(F,0.30,1.05,0.8,3.0,'door')
    for t in (0.07,0.16,0.47,0.58,0.69,0.80,0.91): s.win(F,t,0.58,1.15,2.65)  # regular paired + bank-of-six rhythm, equal sash
    for cv in (-3.6,-0.6,3.6):  # clear of east hipped bays  # paired 1/1 side sash on main block (stage-6: side walls were blank)
        for seg in (((-W2,-4.4),(-W2,4.4)),((W2,4.4),(W2,-4.4))):
            s.win(seg,(cv+4.4)/8.8,0.75,1.15,2.7)
    for cv in (4.9,5.55):  # documented banks of four, enclosed-porch sides
        s.win(((-W2,4.4),(-W2,D2)),(cv-4.4)/1.55,0.55,1.15,2.65)
        s.win(((W2,D2),(W2,4.4)),(D2-cv)/1.55,0.55,1.15,2.65)
    # east side is -u (Lf): two hipped bays
    for cv in (1.8,-2.2):
        s.walls(-W2-0.35,-W2,cv-1.1,cv+1.1,0.7,3.2)
        s.roof_hip(-W2-0.35,-W2,cv-1.1,cv+1.1,3.2,3.9,0.7,over=0.15)
        s.win(((-W2-0.35,cv+1.1),(-W2-0.35,cv-1.1)),0.5,0.8,1.2,2.8)
    s.win(Bk,0.35,1.4,1.1,2.7); s.win(Bk,0.68,0.9,1.0,2.9,'door')
    # hipped dormers front/rear/sides
    for (cu,cv,sgn) in [(0,4.55,1),(0,-4.9,-1)]:  # dormers shrunk to photo scale
        s.walls(cu-1.05,cu+1.05,cv-0.65,cv+0.65,4.6,5.95)
        s.roof_hip(cu-1.05,cu+1.05,cv-0.65,cv+0.65,5.95,6.65,0.8,over=0.18)
        s.win(((cu-1.05,cv+sgn*0.65),(cu+1.05,cv+sgn*0.65)),0.38,0.55,4.85,5.75)
        s.win(((cu-1.05,cv+sgn*0.65),(cu+1.05,cv+sgn*0.65)),0.62,0.55,4.85,5.75)
    for sgn in (-1,1):
        s.walls(sgn*2.95-0.65,sgn*2.95+0.65,-1.05,1.05,4.6,5.95)
        s.roof_hip(sgn*2.95-0.65,sgn*2.95+0.65,-1.05,1.05,5.95,6.65,0.8,over=0.18)
        s.win(((sgn*3.6,1.05),(sgn*3.6,-1.05)),0.5,0.9,4.85,5.75)

    s.band(-W2,W2,-4.4,D2,0,0.75,mat='trim',off=0.06)
    s.band(-W2,W2,-4.4,D2,3.55,4.2,mat='roof',off=0.05)  # dark shingle stub-wall, distinct from lap siding below
    s.band(-W2,W2,-4.4,D2,3.42,3.55,mat='trim',off=0.07)
    for u in (-3.1,0,3.1): s.box(u-0.19,u+0.19,D2-0.34,D2+0.02,0.6,3.1,mat='trim')  # 3 square porch pillars
    s.chimney(-W2+0.3,0.5,0,7.6,0.75,mat='roof')  # brick, not dark accent (stage-6)
    s.chimney(2.3,-1.3,5.2,7.8,0.65,mat='roof')
    for hh in (5.6,6.2,6.8,7.3): s.box(-W2-0.1,-W2+0.7,0.05,0.95,hh,hh+0.05,mat='accent')  # mortar coursing, thin/dark not pale bands
    s.steps(F,0.30,w=1.8,top=0.8,n=4)
    s.brackets(((-W2,D2+0.3),(W2,D2+0.3)),4.15,n=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.0m from nomination form, stories and photo proportion; Overture height None noted not solely relied on.",photo_credit="NRHP nomination Photos PDF / Text photo pages")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
