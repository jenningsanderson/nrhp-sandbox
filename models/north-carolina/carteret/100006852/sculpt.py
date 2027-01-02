#!/usr/bin/env python3
"""Earle W. Webb, Jr. Memorial Civic Center and Library (100006852), 812 Evans St., Morehead City.
Evidence: 1930 Colonial Revival, two-story brick (variant common bond), rectangular N-S-long footprint, hipped composite-shingle roof, modillioned wooden cornice, three gabled dormers on east and west elevations and one each north/south (shingled sides, 6/6 sash), centered door on each elevation (principal west, pedimented classical surrounds, fanlights S/W), N/S elevations two windows flanking entrance first floor + three above, E/W eight first-floor windows (four either side of entrance) + nine second-floor, 8/12 first / 8/8 second sash with cast-stone sills/rowlock lintels, single brick interior chimney east of ridgeline toward north end. NPS PDFs are placeholder PNGs; NC HPO nomination PDF (CR0783) Section 7 read.
MATCH: score 104.0 point-in-footprint, name 'The Webb Library and Civic Center', area 440.7 m2, 32.8x13.4 m N-S rectangle matches nomination; margin 104 over all neighbours.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 84.5deg, W=32.8m D=13.4m.
No procedural generator; explicit dimensions from evidence above; heights inferred from storey count/form unless noted."""
import math, sys
from pathlib import Path
REF="100006852"; NAME='Earle W. Webb, Jr. Memorial Civic Center and Library'; GERS="ce98b5bb-3fa9-4457-939c-53936521ea8b"
ANG=84.5; EAVE=7.2; TOTAL=10.4; W=32.8; D=13.4
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.3, 0.28, 0.28, 1]; ACCENT=[0.86, 0.84, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-76.71396563,34.72073477)
FOOTPRINTS=[
 {'gersId': 'ce98b5bb-3fa9-4457-939c-53936521ea8b', 'version': 2, 'outline': [[-76.7138758, 34.7208766], [-76.714021, 34.7208881], [-76.7140554, 34.7205929], [-76.7139103, 34.7205815], [-76.7138758, 34.7208766]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f9991f24b02d53c0d0b936af455c414010ea2285b22d53c0adc9ae0f465c414010a26b15b32d53c06a9d5d633c5c4140c3b1d3b4b02d53c0234dbc033c5c4140f9991f24b02d53c0d0b936af455c4140",-76.71396563,34.72073477)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing (u N-S long axis, v E-W; west front at -v)
    s.walls(-16.4,16.4,-6.7,6.7,0,7.2); s.roof_hip(-16.4,16.4,-6.7,6.7,7.2,10.4,5.2,over=0.45)
    # Stage 2: openings (long E/W sides F/Bk, ends Lf/Rt)
    F=((-16.4,6.7),(16.4,6.7)); Bk=((16.4,-6.7),(-16.4,-6.7)); Lf=((-16.4,-6.7),(-16.4,6.7)); Rt=((16.4,6.7),(16.4,-6.7))
    ts=(0.07,0.16,0.25,0.34,0.66,0.75,0.84,0.93)
    for seg in (F,Bk):
        for t in ts: s.win(seg,t,1.05,1.15,3.5)
        for t in ts+(0.5,): s.win(seg,t,1.05,4.35,6.55)
        s.win(seg,0.5,1.5,0.25,3.3,'door')
    for seg in (Lf,Rt):
        for t in (0.22,0.78): s.win(seg,t,1.05,1.15,3.5)
        for t in (0.22,0.5,0.78): s.win(seg,t,1.05,4.35,6.55)
        s.win(seg,0.5,1.4,0.25,3.2,'door')
    # Stage 3: refinement
    for u in (-10.5,0,10.5):
        s.dormer(u,4.9,'N',7.55,w=1.5,h=1.6,depth=1.7); s.dormer(u,-4.9,'S',7.55,w=1.5,h=1.6,depth=1.7)
    s.dormer(14.6,0,'E',7.55,w=1.5,h=1.6,depth=1.7); s.dormer(-14.6,0,'W',7.55,w=1.5,h=1.6,depth=1.7)
    s.band(-16.4,16.4,-6.7,6.7,6.85,7.2,mat='trim',off=0.12)  # modillioned cornice (simplified)
    s.chimney(11,1.2,8.6,11.0,0.95)
    s.box(-1.3,1.3,-7.15,-6.7,3.35,3.75,mat='trim')  # west pediment block (simplified)
    s.steps(Bk,0.5,w=2.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 10.4m inferred from documented storey count and form; Overture height 6.637532711029053 not directly used.",photo_credit="see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
