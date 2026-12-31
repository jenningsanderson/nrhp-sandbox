#!/usr/bin/env python3
"""Head of Christiana United Presbyterian Church (1100 Church Rd., Newark).
Evidence: Text: "one story, four bay, gable-roofed brick structure dating from 1859...modern brick two-and-a-half story building to the rear linked by a connecting hyphen...seven course common bond over stuccoed stone foundation...four bays by two bays, two openings on the north facade bricked in and partially covered by a modern vestibule...four elongated windows on each side, stained glass...molded box cornice with full gable end returns and scroll modillions...rectangular, gable front plan with pedimented gables and oblong windows". Photo p.1 view from northeast (gable front + vestibule + side windows + modern rear building + cemetery) viewed.
MATCH: Top candidate chosen: name "Head of Christiana Presbyterian Church" (name-sim 0.92), score 58.4, dist 4.5 m, area 606.1 m2. Footprint merges church (north arm) + hyphen + modern rear building (south block). Identity confident.
Frame u at 4 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001343"; NAME="Head of Christiana United Presbyterian Church"; GERS="d50a1149-4452-41a6-b6b7-63821a1e7a26"
ANG=4; EAVE=6.8; TOTAL=11.0
WALL=[0.5, 0.3, 0.24, 1]; ROOF=[0.4, 0.41, 0.43, 1]; ACCENT=[0.2, 0.26, 0.32, 1]; TEXTURE="brick"
ANCHOR=(-75.786358225, 39.6919012875)
FOOTPRINTS=[
 {'gersId': 'd50a1149-4452-41a6-b6b7-63821a1e7a26', 'version': 2, 'outline': [[-75.7864753, 39.6918762], [-75.7864635, 39.6917531], [-75.7862259, 39.6917666], [-75.7862379, 39.691892], [-75.78627, 39.6918902], [-75.7862884, 39.692082], [-75.7864617, 39.6920722], [-75.7864431, 39.691878], [-75.7864753, 39.6918762]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000028277f9c55f252c0bdf039668fd84340daff006b55f252c00cb4965d8bd843402af16f8651f252c089bbd5ce8bd843400cd8c4b851f252c0992ec4ea8fd84340dcf4673f52f252c022b6aadb8fd8434059ce948c52f252c03c139a2496d843409f43746355f252c042bc64d295d843408daa701555f252c0346953758fd8434028277f9c55f252c0bdf039668fd84340",-75.786358225,39.6919012875)
T,_th=uv_transform(ANG)
def W(s,seg,ts,w,h0,h1,k="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,k)

def massing(s):
    s.box(-7.7,7.6,-2.2,19.8,0,0.45,mat='trim')  # stuccoed stone foundation
    s.walls(-7.5,7.4,-2.0,17.9,0,6.8)  # 1859 church, gable front north
    s.roof_gable(-7.5,7.4,-2.0,17.9,6.8,11.0,axis="v",over=0.5)
    s.walls(-2.6,2.6,17.9,19.6,0,3.6)  # modern vestibule on north facade
    s.roof_gable(-2.6,2.6,17.9,19.6,3.6,5.0,axis="v",over=0.3)
    s.walls(-3.0,3.0,-2.6,-1.6,0,3.4)  # connecting hyphen
    s.box(-3.2,3.2,-2.8,-1.4,3.4,3.7,mat='roof')
    s.walls(-9.8,9.9,-15.6,-2.6,0,7.6)  # modern rear building (secondary)
    s.roof_hip(-9.8,9.9,-15.6,-2.6,7.6,10.2,4.5,over=0.45)
def openings(s):
    for seg in (((7.4,-2.0),(7.4,17.9)),((-7.5,17.9),(-7.5,-2.0))):
        W(s,seg,[0.16,0.39,0.62,0.85],1.15,1.6,5.9)  # four elongated side windows
    W(s,((-2.6,19.6),(2.6,19.6)),[0.28],1.1,0.3,3.0,"door")
    W(s,((-7.5,17.9),(-2.6,17.9)),[0.5],1.0,1.8,5.2)  # bricked-in north openings, shown as recessed panels
    W(s,((2.6,17.9),(7.4,17.9)),[0.5],1.0,1.8,5.2)
    W(s,((-7.5,17.9),(7.4,17.9)),[0.5],0.95,8.3,10.1)  # gable attic window with shutters
    for seg in (((9.9,-15.6),(9.9,-2.6)),((-9.8,-2.6),(-9.8,-15.6))):
        W(s,seg,[0.2,0.5,0.8],1.0,1.3,3.3)
        W(s,seg,[0.2,0.5,0.8],1.0,4.2,6.2)
    W(s,((9.9,-15.6),(-9.8,-15.6)),[0.18,0.38,0.62,0.82],1.0,1.3,3.3)
    W(s,((9.9,-15.6),(-9.8,-15.6)),[0.18,0.38,0.62,0.82],1.0,4.2,6.2)
    W(s,((9.9,-15.6),(-9.8,-15.6)),[0.5],1.15,0.3,3.1,"door")
def refine(s):
    s.band(-7.5,7.4,-2.0,17.9,6.35,6.8,mat='trim',off=0.14)  # molded box cornice
    s.brackets(((7.55,-2.0),(7.55,17.9)),6.35,n=16)
    s.brackets(((-7.65,17.9),(-7.65,-2.0)),6.35,n=16)
    for v in (1.2,5.8,10.4,15.0):  # brick pilasters between side bays
        s.box(7.38,7.62,v-0.25,v+0.25,0.45,6.35,mat='wall')
        s.box(-7.72,-7.48,v-0.25,v+0.25,0.45,6.35,mat='wall')
    s.box(-0.85,-0.55,17.82,18.0,8.3,10.1,mat='accent')
    s.box(0.5,0.8,17.82,18.0,8.3,10.1,mat='accent')
    s.chimney(7.55,0.8,4.5,10.6,w=0.85)  # tall side chimney, Photo p.1
    s.steps(((-2.6,19.6),(2.6,19.6)),0.28,w=1.8,top=0.4,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Church eave 6.8/ridge 11.0 m (tall one-story nave, Photo p.1); annex eave 7.6/ridge 10.2 m. Overture height 5.74 m below church eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
