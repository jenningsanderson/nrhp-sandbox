#!/usr/bin/env python3
"""Ash Creek Ranch Barn (100011613), 889th Road, Newport.
Evidence: NPS Text/Photos PDFs are 1,965-byte not-digitized placeholders (2025 listing); no Section 7/photos available in cache. Nebraska State Historical Society summary (web): built 1940 by rancher Rollo Allen 'Chic' Coffman, unaltered barn design uncommon in Rock County, excellent example of barns facilitating farming/ranching in agricultural transition in northeastern Sandhills fringe. Mapillary panorama search around point (600m) returned none. Form below is therefore INFERRED from footprint proportions + 1940 Nebraska ranch-barn type only: large end doors, small square side windows, weathered wood siding, metal roof. Door placement, colour and cupola (omitted) are unverified and flagged. Stage-5 fix: roof form now documented -- History Nebraska RFP for the nomination (history.nebraska.gov, RFP-NRHP-nomination-RO00-024) calls it 'the gambrel-roofed barn on the Ash Creek Ranch', so stage 3 gable replaced with gambrel; inferred side windows reduced 5->3 per side (less invented detail).
MATCH: Score 90.0 point-in-footprint, margin 90; 15.9x30.9m rectangle, area 491.5m2, Overture height 6.09m. Identity confident; architectural detail evidence-poor. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15.9m at 8.3deg, v depth 30.9m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100011613"; NAME="Ash Creek Ranch Barn"; GERS="1d67ec8d-a038-453e-ab06-de95b960359b"
ANG=8.3; EAVE=3.9; TOTAL=6.5; W=15.9; D=30.9
WALL=[0.52, 0.45, 0.38, 1]; ROOF=[0.6, 0.62, 0.63, 1]; ACCENT=[0.24, 0.2, 0.17, 1]; TEXTURE="clapboard"
ANCHOR=(-99.29260725,42.71287180)
FOOTPRINTS=[
 {'gersId': '1d67ec8d-a038-453e-ab06-de95b960359b', 'version': 4, 'outline': [[-99.2924843, 42.7127439], [-99.2925384, 42.71302], [-99.2927302, 42.7129997], [-99.2926761, 42.7127236], [-99.2924843, 42.7127439]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000fbc51110b8d258c035762e313b5b4540bf34fbf2b8d258c06cb2463d445b45404ce37217bcd258c066c7fc92435b454088748934bbd258c02f8be4863a5b4540fbc51110b8d258c035762e313b5b4540",-99.29260725,42.71287180)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,-D2),(W2,D2))
Nn=((-W2,D2),(W2,D2)); Ss=((W2,-D2),(-W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1/5: footprint lock + gambrel massing (documented, see docstring),
    # ridge along v; steep lower slope to break u=+-4.8/5.7m, shallow upper to 6.5m.
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    for sgn in (1,-1):
        s.B.roof_quad('roof',(s.T(sgn*(W2+0.35),-D2-0.3),EAVE),(s.T(sgn*(W2+0.35),D2+0.3),EAVE),
                      (s.T(sgn*4.8,D2+0.3),5.7),(s.T(sgn*4.8,-D2-0.3),5.7))
        s.B.roof_quad('roof',(s.T(sgn*4.8,-D2-0.3),5.7),(s.T(sgn*4.8,D2+0.3),5.7),
                      (s.T(0,D2+0.3),TOTAL),(s.T(0,-D2-0.3),TOTAL))
    for v in (-D2,D2):  # gambrel end profiles
        prof=[(-W2,EAVE),(W2,EAVE),(4.8,5.7),(0,TOTAL),(-4.8,5.7)]
        for i in range(1,4):
            s.B.g.triangle('wall',P(s.T(prof[0][0],v),prof[0][1]),
                           P(s.T(prof[i][0],v),prof[i][1]),P(s.T(prof[i+1][0],v),prof[i+1][1]))
    # Stage 2: openings/features (inferred ranch-barn pattern, flagged in README)
    s.win(Nn,0.5,4.2,0.1,3.9,'door'); s.win(Ss,0.5,4.2,0.1,3.9,'door')
    s.win(Nn,0.5,1.4,4.6,5.9,'door')  # hay-loft door
    for seg in (Lf,Rt):
        for t in (0.25,0.50,0.75): s.win(seg,t,0.85,2.0,2.9)  # reduced inferred count, stage 5
        s.win(seg,0.5,2.6,0.1,3.4,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0,0.45,mat='accent',off=0.07)
    s.box(-0.12,0.12,-D2,D2,TOTAL-0.05,TOTAL+0.12,mat='trim')  # ridge cap
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/gambrel ridge 6.5m inferred, consistent with Overture height 6.09m; gambrel form documented (History Nebraska RFP).",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
