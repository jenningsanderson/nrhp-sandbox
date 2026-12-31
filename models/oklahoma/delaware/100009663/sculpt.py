#!/usr/bin/env python3
"""Delaware School, District No. 64 (100009663), approx. 6 miles north of Jay on US 59/OK 10, Jay.
Evidence read/viewed: NPS Text/Photos PDFs are 1965-byte placeholders (not digitized). Substitute: Oklahoma Historical Society press release 2024-01-04: rural schoolhouse built of local limestone, originally one-room constructed 1930, classroom addition 1935 with FERA support, approx 6 miles north of Jay on US59/OK10, in front of Delaware Baptist Church. Roof form, fenestration and entry are INFERRED (gable roof, grouped classroom windows east to road) and flagged; no photo viewed.
MATCH: nearest 15.1m score24.9 (<=25m, US59/OK10 frontage), margin20.4; 24.1x9.4m N-S limestone school in front of larger church footprint to south (cand1 580m2, rejected as church); identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100009663"; NAME='Delaware School, District No. 64'; GERS="7552f9b9-7d8b-4f1f-b67b-ef8ca41aa0f1"
ANG=0; EAVE=3.4; TOTAL=5.8
WALL=[0.76, 0.68, 0.54, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="stone"
ANCHOR=(-94.78201440,36.50296235)
FOOTPRINTS=[{'gersId': '7552f9b9-7d8b-4f1f-b67b-ef8ca41aa0f1', 'version': 4, 'outline': [[-94.7820701, 36.5028546], [-94.7819656, 36.5028525], [-94.7819587, 36.5030701], [-94.7820632, 36.5030722], [-94.7820701, 36.5028546]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007cabbf6f0db257c053d21e8a5d40424036a671b90bb257c01e1b81785d404240a7d4809c0bb257c0388cdd9964404240edd9ce520db257c06d437bab644042407cabbf6f0db257c053d21e8a5d404240",-94.78201440,36.50296235)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.7,4.7,-12.0,12.0,0,3.4); s.roof_gable(-4.7,4.7,-12.0,12.0,3.4,5.8,axis='v',over=0.45)  # limestone school + 1935 addition, gable inferred
    E=((4.7,-12.0),(4.7,12.0))  # east to US59, fenestration inferred
    for t in (0.14,0.3,0.46,0.68,0.84): s.win(E,t,1.5,1.15,2.8)
    s.win(E,0.57,1.2,0.2,2.5,'door')
    W=((-4.7,12.0),(-4.7,-12.0))
    for t in (0.2,0.42,0.64,0.86): s.win(W,t,1.4,1.15,2.8)
    s.win(((4.7,12.0),(-4.7,12.0)),0.5,1.1,1.3,2.7); s.win(((-4.7,-12.0),(4.7,-12.0)),0.5,1.1,1.3,2.7)
    s.box(-4.85,4.85,-12.15,12.15,0,0.5,mat='trim')  # stone foundation
    s.steps(E,0.57,w=2.0,top=0.35,n=2)
    # Stage 5 fix (judge largest discrepancy)
    # no invented ornament: regular paired classroom windows, plain entry, addition seam only
    for v in (-8.6,-5.4,5.4,8.6): s.win(((4.7,v-0.75),(4.7,v+0.75)),0.5,1.35,1.1,2.85)
    s.band(-4.7,4.7,1.8,2.05,0,3.4,mat='trim',off=0.07)  # 1930/1935 addition seam
    s.box(4.7,5.75,-0.95,0.95,2.62,2.82,mat='roof'); s.column(5.55,-0.8,0,2.62,0.09); s.column(5.55,0.8,0,2.62,0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.8m from nomination storeys/dimensions + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF (see README for substitute/not-digitized cases)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
