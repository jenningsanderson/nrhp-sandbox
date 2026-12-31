#!/usr/bin/env python3
"""WROX Building (02000854), 257 Delta Ave., Clarksdale.
Evidence: Commercial Hopson/WROX building documented 50x100 ft, three-story dark brick block, storefront ground floor with awning/signage, regular upper windows, flat roof with parapet; nomination OCR poor, bay rhythm from photos (regular commercial bays, exact count inference).
MATCH: Score 90 point-in-footprint, 455.8m2 matching 50x100 ft (464.5m2), 29.6x15.4m.
Frame: u width 15.4m at 17deg, v depth 29.6m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="02000854"; NAME="WROX Building"; GERS="6c450310-56bd-4b71-bb52-f56abff15f43"
ANG=17; EAVE=11.4; TOTAL=12.0; W=15.4; D=29.6
WALL=[0.42, 0.26, 0.2, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.75, 0.7, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-90.57490755, 34.20145927)
FOOTPRINTS=[
 {
  "gersId": "6c450310-56bd-4b71-bb52-f56abff15f43",
  "version": 2,
  "outline": [
   [
    -90.5750971,
    34.2015159
   ],
   [
    -90.5750577,
    34.2013817
   ],
   [
    -90.5749238,
    34.2014086
   ],
   [
    -90.5748393,
    34.2014257
   ],
   [
    -90.574744,
    34.2014447
   ],
   [
    -90.5747834,
    34.201579
   ],
   [
    -90.5750971,
    34.2015159
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000090211164cea456c0df0fe445cb19414008b4cfbecda456c0a6c123e0c61941404aac318dcba456c00b11cbc1c7194140277dc62acaa456c076093d51c81941409fe40e9bc8a456c0ed399ff0c819414028525040c9a456c0bb473657cd19414090211164cea456c0df0fe445cb194140",-90.57490755,34.20145927)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='wall')
    for t in (.16,.38,.62,.84):                         # large paired upper windows filling each bay
        for dt in (-.042,.042):
            s.win(F,t+dt,1.05,4.45,7.35,mat='roof'); s.win(F,t+dt,1.05,8.05,10.95,mat='roof')
        s.win(Bk,t,1.7,4.45,7.35,mat='roof'); s.win(Bk,t,1.7,8.05,10.95,mat='roof')
        for h in (7.35,10.95): s.box(-W2+W*t-1.25,-W2+W*t+1.25,D2,D2+.14,h,h+.22,mat='trim')  # lintels
    for t in (.15,.35,.65,.85): s.win(F,t,2.75,.15,3.75,mat='roof')  # full storefront glazing
    s.win(F,.5,1.7,0,3.6,'door')
    for seg in (Lf,Rt):
        for t in (.16,.36,.56,.76,.92):
            s.win(seg,t,2.1,4.45,7.35,mat='roof'); s.win(seg,t,2.1,8.05,10.95,mat='roof')
    s.roof_shed_v(-W2,W2,D2,D2+1.95,4.3,3.68,over=.06,mat='accent')  # sloped storefront awning
    s.box(-W2,W2,D2,D2+.16,4.35,5.0,mat='trim')        # sign band (lettering not modelled)
    s.band(-W2,W2,-D2,D2,11.5,12.0,mat='trim',off=.14)  # parapet cornice/coping
    s.band(-W2,W2,-D2,D2,10.95,11.4,mat='trim',off=.09)
    s.band(-W2,W2,-D2,D2,7.45,7.75,mat='trim',off=.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.4m/total 12.0m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
