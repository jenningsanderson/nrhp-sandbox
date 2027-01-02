#!/usr/bin/env python3
"""Barrett--Faulkner House (12000601), 2063 Monroe-White Store Rd., Peachland.
Evidence: NPS cache-shared Text/Photos identical 22151-byte placeholders; substitute nomination summary (Mattson/Alexander Apr 2012, AN0090) via web extract, no photos viewed. Early-19th-c. house remodelled 1847 Greek Revival: 1.5-story dogtrot-plan frame dwelling, five bays wide, single-pile main block. Weatherboard colour, porch, chimneys, sash pattern and front orientation are inference flagged in held_reason (typical form, not documented in extract read).
MATCH: score 18.6 (<34) nearest 21.4m <=25m on Monroe-White Store Rd address, margin 18.6 over next at 128.2m, area 123.8m2 fits 14.4x8.6m five-bay single-pile block, Overture height 5.87m fits 1.5-story ridge; identity_held assumptive road match. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.4m at -11.6deg, v depth 8.6m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="12000601"; NAME='Barrett--Faulkner House'; GERS="49bdeb43-c882-4afb-ad80-ca94d10e8e64"
ANG=-11.6; EAVE=3.7; TOTAL=6.3; W=14.4; D=8.6
WALL=[0.86, 0.82, 0.72, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.22, 0.24, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-80.307059375, 34.905302175)
FOOTPRINTS=[{'gersId': '49bdeb43-c882-4afb-ad80-ca94d10e8e64', 'version': 4, 'outline': [[-80.3069726, 34.9053271], [-80.307127, 34.9053532], [-80.3071461, 34.9052773], [-80.3069918, 34.9052511], [-80.3069726, 34.9053271]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000028716770a51354c05d5727c2e1734140fd2d01f8a71354c01baa189de273414003a61d48a81354c0d5a76620e0734140f948efc0a51354c082959e44df73414028716770a51354c05d5727c2e1734140",-80.307059375,34.905302175)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def massing(s):
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
def openings(s):
    F=((W2,-D2),(-W2,-D2)); R=((-W2,D2),(W2,D2)); E=((W2,-D2),(W2,D2)); Wd=((-W2,D2),(-W2,-D2))
    for i in range(5):
        t=(i+0.5)/5
        if i!=2: s.win(F,t,1.05,1.05,2.95)
        s.win(R,t,1.05,1.05,2.95)
    s.win(F,0.5,1.15,0.25,2.95,'door')
    s.win(E,0.5,0.9,4.15,5.35); s.win(Wd,0.5,0.9,4.15,5.35)
def refine(s):
    s.chimney(-W2+0.35,0,3.2,6.9,w=0.85); s.chimney(W2-0.35,0,3.2,6.9,w=0.85); s.band(-W2,W2,-D2,D2,3.42,3.7,mat='trim',off=0.09); s.box(-2.4,2.4,-D2-1.5,-D2,2.95,3.18,mat='roof'); s.column(-2.2,-D2-1.35,0.25,2.95,0.10); s.column(2.2,-D2-1.35,0.25,2.95,0.10); s.box(-2.5,2.5,-D2-1.6,-D2,0,0.25,mat='trim')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refine(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.7m ridge 6.3m for 1.5 stories; Overture height 5.87m corroborates ridge approx.',photo_credit="NRHP nomination substitute text (NC HPO/web; NPS PDF placeholder, no photos viewed)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
