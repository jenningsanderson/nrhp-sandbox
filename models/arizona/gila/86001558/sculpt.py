#!/usr/bin/env python3
"""Natural Bridge Lodge (86001558), Off AZ 87, Payson.
Evidence: Two-story rectangular frame lodge 45x69 ft, truncated hip roof bellcast eaves, two-story veranda across west and south facades, lounge/open deck atop flat roof portion, diamond-pattern asphalt sheathing, SE bay window, three stuccoed chimneys, red hexagonal asphalt shingles originally. Photos viewed.
MATCH: Score 90 point-in-footprint area 429.4m2 vs 288m2 + verandas; margin large. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 26.7m at 153.6deg, v depth 16.6m, front facade at +v.
Stage-5 fix applied (see README). No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001558"; NAME="Natural Bridge Lodge"; GERS="2b6357af-eb0a-49d1-9726-20248332da01"
ANG=153.6; EAVE=6.6; TOTAL=10.25; W=26.7; D=16.6
WALL=[0.58, 0.46, 0.34, 1]; ROOF=[0.62, 0.28, 0.20, 1]; ACCENT=[0.3, 0.22, 0.15, 1]; TEXTURE="wood"
ANCHOR=(-111.45364018,34.32224285)
FOOTPRINTS=[{'gersId':'2b6357af-eb0a-49d1-9726-20248332da01','version':2,'outline':[[-111.4534692, 34.322255], [-111.4537267, 34.3223614], [-111.4538097, 34.3222284], [-111.4535551, 34.3221266], [-111.4534692, 34.322255]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000092efada305dd5bc07afcdea63f2941409c74b6db09dd5bc0133f6b2343294140e206d7370bdd5bc0d4ebbbc73e294140c75bf80b07dd5bc0f915c6713b29414092efada305dd5bc07afcdea63f294140",-111.45364018,34.32224285)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: wrap two-storey verandas, truncated hip + lounge deck, SE bay
    s.walls(-11,10.6,-D2,5.6,0,EAVE)
    s.roof_hip(-11,10.6,-D2,5.6,EAVE,TOTAL,inset=5.2,over=0.75)  # bellcast overhang
    s.roof_hip(-11.4,11.0,-D2-0.4,6.0,EAVE-0.55,EAVE+0.15,inset=5.6,over=0.3)  # flared eave
    s.box(-4.6,4.2,-3.6,1.6,TOTAL-0.25,TOTAL+0.05,mat='trim')  # flat lounge deck
    s.rail(((-4.6,1.55),(4.2,1.55)),TOTAL+0.05,TOTAL+0.85,n=11)
    s.rail(((-4.6,-3.55),(4.2,-3.55)),TOTAL+0.05,TOTAL+0.85,n=11)
    Fm=((-11,5.6),(10.6,5.6))
    s.win(Fm,0.5,1.25,0.12,2.6,'door')
    for t in (0.14,0.3,0.7,0.86):
        s.win(Fm,t,1.1,0.95,2.75,'rect'); s.win(Fm,t,1.1,3.95,5.9,'rect')
    s.win(Fm,0.5,1.1,3.95,5.9,'door')
    # front veranda, two storeys
    for deck in (0.25,3.35):
        s.box(-11.4,13.1,5.6,8.25,deck,deck+0.22,mat='trim')
        s.rail(((-11.4,8.15),(13.1,8.15)),deck+0.22,deck+1.05,n=17)
    [s.column(u,7.95,0.45,6.45,0.11) for u in (-11,-7.5,-4,-0.5,3,6.5,10,12.8)]
    s.roof_shed_v(-11.6,13.3,5.4,8.45,6.95,6.45,over=0.12)
    # side (west) veranda, two storeys
    for deck in (0.25,3.35):
        s.box(10.6,13.25,-D2,5.6,deck,deck+0.22,mat='trim')
        s.rail(((13.15,-D2),(13.15,5.6)),deck+0.22,deck+1.05,n=10)
    [s.column(12.95,v,0.45,6.45,0.11) for v in (-7.8,-4.5,-1.2,2.1,5.2)]
    s.roof_shed_u(10.4,13.45,-D2,5.8,6.95,6.45,over=0.12)
    for t in (0.25,0.55,0.85):
        s.win(((10.6,5.6),(10.6,-D2)),t,1.05,0.95,2.75,'rect')
        s.win(((10.6,5.6),(10.6,-D2)),t,1.05,3.95,5.9,'rect')
    # SE bay window at front-side corner, both floors
    s.box(7.6,10.6,5.6,6.55,0.35,6.15,mat='wall')
    s.win(((7.6,6.57),(10.6,6.57)),0.5,1.9,0.95,2.75,'rect')
    s.win(((7.6,6.57),(10.6,6.57)),0.5,1.9,3.95,5.9,'rect')
    [s.chimney(u,-1.0,EAVE,TOTAL+0.45,0.62,mat='trim') for u in (-7.5,-0.2,7.0)]
    s.steps(((-11.4,8.25),(13.1,8.25)),0.47,w=2.0,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 10.25m after stage-5 fix; nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
