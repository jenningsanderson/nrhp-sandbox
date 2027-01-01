#!/usr/bin/env python3
"""Welch, J. C., House (84003343), 1403 W. Okmulgee St., Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). Three-story red-brick Territorial home, limestone/wood trim, balustraded one-story north portico four Tuscan columns, NW porch two Tuscan columns, hipped roof balustraded deck, limestone quoining/lintels, dentil cornices, floriated leaded glass, louvered shutters north.
MATCH: chosen GERS e6ae86b6-52f2-448e-85bc-f9c0101ae685 score 90.0 dist 0.0m area 258m2 name=None. Score/margin per brief.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 18.0m at 148.0deg, v depth 24.2m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84003343"; NAME='Welch, J. C., House'; GERS="e6ae86b6-52f2-448e-85bc-f9c0101ae685"
ANG=148.0; EAVE=9; TOTAL=12; W=18.0; D=24.2
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-95.38639321,35.75363336)
FOOTPRINTS=[{'gersId': 'e6ae86b6-52f2-448e-85bc-f9c0101ae685', 'version': 4, 'outline': [[-95.3863307, 35.7536197], [-95.3862847, 35.7536113], [-95.3862651, 35.7536817], [-95.3863672, 35.7537004], [-95.3863689, 35.7536942], [-95.3864251, 35.7537045], [-95.3864378, 35.7536589], [-95.386476, 35.753666], [-95.3864893, 35.7536183], [-95.3864444, 35.7536101], [-95.3864675, 35.7535273], [-95.3863618, 35.7535079], [-95.3863307, 35.7536197]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000367c66a4b9d857c0888f3e9c76e041407e5c76e3b8d857c0b2b2c75576e0414084054191b8d857c0fe8b56a478e04140d00f7e3dbad857c0b67d344179e04140416c9f44bad857c0aa17320d79e04140a0b65730bbd857c08c2c996379e041400b3c9c65bbd857c06feb13e577e04140172cd505bcd857c0b70da32078e0414040f09d3dbcd857c06415809076e041403bee4a81bbd857c0b8b7b64b76e04140e15d2ee2bbd857c05412239573e041401edbd726bad857c08ae365f272e04140367c66a4b9d857c0888f3e9c76e04140",-95.38639321,35.75363336)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (3 floor(s), eave 9m, total 12m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,min(W,D)*0.32,over=0.42)
    # Stage 2: openings — 4 front bays, 4 side bays, floor bands (0.75,2.55), (3.75,5.55), (6.75,8.55)
    for h0,h1 in [(0.75,2.55), (3.75,5.55), (6.75,8.55)]:
        for i in range(4):
            t=(i+0.5)/4
            if h0<1 and abs(t-0.5)<0.6/4: continue
            s.win(F,t,min(1.15,W/4*0.52),h0,h1)
        for i in range(4):
            t=(i+0.5)/4; s.win(Lf,t,min(1.05,D/4*0.5),h0,h1); s.win(Rt,t,min(1.05,D/4*0.5),h0,h1)
        for i in range(max(2,4-1)):
            s.win(Bk,(i+0.5)/max(2,4-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (portico4,chimney1,band)
    for i in range(4): s.column(-3.3+i*2.2,D2+2.35,0.3,3.55,0.22)
    s.box(-4.6,4.6,D2,D2+2.85,3.55,3.95,mat='trim'); s.rail(((-4.6,D2+2.7),(4.6,D2+2.7)),3.95,4.7,n=13)
    s.chimney(W2-0.7,0,EAVE-0.6,TOTAL+0.55,0.75)
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.12,mat='trim',off=0.09)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9m/total 12m from nomination stories/dimensions + photo proportion; Overture height 5.263444900512695 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
