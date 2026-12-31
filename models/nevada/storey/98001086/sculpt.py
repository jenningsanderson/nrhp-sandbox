#!/usr/bin/env python3
"""King--McBride Mansion (98001086), 26-28 S. Howard St., Virginia City.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. ca1876 three-story double-bay wood-frame Italianate mansion irregular plan, clapboard, hipped cedar-shake roof four gabled dormers (1970s, 2 east 1 each N/S) flat skylight iron widow's-walk railing flat hips, boxed cornice frieze brackets, four brick chimneys 2 each N/S, white gold/black trim, tall narrow 1/1 sash bracketed hoods, wide belt course between floors, central portico between bays four Doric/Corinthian columns entablature dentils pilasters knee balustrade balcony roof, entry etched glass Tiffany transom. Garage/addition not modelled. Photo 1 east facade viewed.
MATCH: score39.8 dist0.2m margin5.8 over 74.9m2 neighbour; 12.7x15.2m fits mansion, neighbour likely garage/addition. Stage-5: angled double bays + portico inside front line (main to v=6.5, bays/portico to v=7.6), three window rows, widow's-walk rail, dark glass. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 12.7m at -108.2deg, v depth 15.2m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="98001086"; NAME="King--McBride Mansion"; GERS="465e6ff8-99f8-4c3d-8110-0004b4e8348a"
ANG=-108.2; EAVE=8.6; TOTAL=11.6; W=12.7; D=15.2
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.45, 0.38, 0.3, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="clapboard"  # accent=dark glass, gold only in trim
ANCHOR=(-119.651880225,39.31037925)
FOOTPRINTS=[
 {'gersId': '465e6ff8-99f8-4c3d-8110-0004b4e8348a', 'version': 3, 'outline': [[-119.6517733, 39.3104122], [-119.6519407, 39.310455], [-119.6519871, 39.3103463], [-119.6518198, 39.3103035], [-119.6517733, 39.3104122]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fcf95ba7b6e95dc0c4a34396bba743409b5b7c65b9e95dc099f04bfdbca743407dfa1928bae95dc0a177746db9a74340a8f8646ab7e95dc0cc2a6c06b8a74340fcf95ba7b6e95dc0c4a34396bba74340",-119.651880225,39.31037925)
T,_th=uv_transform(ANG)
W2=W/2; V0,V1=-7.6,6.5  # main; angled bays/portico to v=7.6 = footprint front
F=((-W2,V1),(W2,V1)); Bk=((W2,V0),(-W2,V0)); Lf=((-W2,V0),(-W2,V1)); Rt=((W2,V1),(W2,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    rows=[(1.0,3.1),(3.9,6.0),(6.6,8.15)]  # three-story rhythm
    # Stage 5 (largest first): angled double bays flanking central portico,
    # three rows, widow's-walk rail, entablature/pilasters, dark glass.
    s.walls(-W2,W2,V0,V1,0,EAVE)
    s.roof_hip(-W2,W2,V0,V1,EAVE,TOTAL,3.2,over=0.45)
    s.box(-2.6,2.6,-2.4,2.4,11.3,11.55,mat='roof')  # flat skylight deck
    for seg in [((-2.6,2.4),(2.6,2.4)),((2.6,-2.4),(-2.6,-2.4)),((-2.6,-2.4),(-2.6,2.4)),((2.6,2.4),(2.6,-2.4))]:
        s.rail(seg,11.55,12.15,n=8)  # iron widow's-walk railing
    # Angled bay projections (trapezoid prisms) each side of portico
    for cu in (-3.9,3.9):
        bay=[(cu-1.9,V1),(cu-1.25,7.6),(cu+1.25,7.6),(cu+1.9,V1)]
        s.prism(bay,0,EAVE,mat='wall')
        for h0,h1 in rows:
            s.win(((cu-1.25,7.6),(cu+1.25,7.6)),0.5,1.0,h0,h1)
            s.win(((cu-1.9,V1),(cu-1.25,7.6)),0.5,0.55,h0,h1)
            s.win(((cu+1.25,7.6),(cu+1.9,V1)),0.5,0.55,h0,h1)
            s.box(cu-0.72,cu+0.72,7.6,7.78,h1+0.05,h1+0.24,mat='trim')  # bracketed hood
    # Central entry + windows above portico
    s.win(F,0.5,1.7,0.6,3.6,'door')
    for h0,h1 in rows[1:]: s.win(F,0.5,1.0,h0,h1)
    # Regular side/rear bays, three rows
    for t in (0.22,0.5,0.78):
        for h0,h1 in rows:
            s.win(Lf,t,0.95,h0,h1); s.win(Rt,t,0.95,h0,h1); s.win(Bk,t,0.95,h0,h1)
    # Portico: entablature + dentils, pilasters, four columns, balcony
    s.box(-2.3,2.3,V1,7.7,4.35,4.78,mat='trim')
    s.brackets(((-2.3,7.72),(2.3,7.72)),4.38,n=11)  # dentils
    for u in (-2.05,2.05): s.box(u-0.18,u+0.18,V1,V1+0.22,0.6,4.35,mat='trim')  # pilasters
    for u in (-1.95,-0.65,0.65,1.95): s.column(u,7.45,0.6,4.35,0.15)
    s.rail(((-2.3,7.65),(2.3,7.65)),4.78,5.5,n=10)  # balcony knee balustrade
    s.rail(((-2.05,7.55),(2.05,7.55)),0.65,1.3,n=9)
    s.dormer(-2.8,6.9,'N',9.0,w=1.25,h=1.5,depth=1.7); s.dormer(2.8,6.9,'N',9.0,w=1.25,h=1.5,depth=1.7)
    s.dormer(-W2+0.5,0,'W',9.0,w=1.25,h=1.5,depth=1.7); s.dormer(W2-0.5,0,'E',9.0,w=1.25,h=1.5,depth=1.7)
    for u,v in ((-W2+0.8,-3),(-W2+0.8,3),(W2-0.8,-3),(W2-0.8,3)): s.chimney(u,v,9.4,11.9,0.8)
    s.band(-W2,W2,V0,V1,3.45,3.78,mat='trim',off=0.1)  # belt courses
    s.band(-W2,W2,V0,V1,6.3,6.58,mat='trim',off=0.1)
    s.band(-W2,W2,V0,V1,8.15,8.6,mat='trim',off=0.1)
    s.brackets(((-W2,V1+0.45),(W2,V1+0.45)),8.55,n=12)
    s.steps(F,0.5,w=2.4,top=0.65,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 11.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
