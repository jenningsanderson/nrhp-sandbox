#!/usr/bin/env python3
"""Williams Township School (100002503), 740 Cty Rd 89, Clementson.
Evidence: 1909 one-room school: one-storey gable-roofed white drop-siding rectangle 21ft front (west) x 33ft sides, eave 11ft, peak 19ft, centre front door flanked by 1/1 windows, S facade two 1/1 windows, N facade four grouped 1/1 windows off-centre east, rear blank, reddish-brown metal roof c.2000, brick chimney NE corner rising ~6ft above roof with tall flue. Photos PDF placeholder; text read, labelled text-only.
MATCH: chosen candidate idx1 score 25.3 dist 14.7m area 56.1m2 margin_vs_other -5.0 sources Microsoft ML Buildings name=None; footprint 8.3x6.8m at 13.5deg. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 8.3m at 13.5deg, v depth 6.8m, centre offset (-0.0,0.0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100002503"; NAME='Williams Township School'; GERS="340967b0-3c3d-4f95-a65c-8844f99cec10"
ANG=13.5; EAVE=3.35; TOTAL=5.8; W=8.3; D=6.8; CU=-0.0; CV=0.0
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.45, 0.25, 0.18, 1]; ACCENT=[0.3, 0.3, 0.32, 1]; TEXTURE="clapboard"
ANCHOR=(-94.40752910,48.70215733)
FOOTPRINTS=[{'gersId': '340967b0-3c3d-4f95-a65c-8844f99cec10', 'version': 4, 'outline': [[-94.4074856, 48.7021958], [-94.4075945, 48.7021783], [-94.4075726, 48.7021189], [-94.4074637, 48.7021363], [-94.4074856, 48.7021958]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d2657b3e149a57c0bc314e8de1594840e3e13d07169a57c0fe3a81fae0594840b9ef62ab159a57c0a6b33808df594840a873a0e2139a57c0cfea2e9adf594840d2657b3e149a57c0bc314e8de1594840",-94.40752910,48.70215733)
_T,_th=uv_transform(ANG)
def T(u,v):
    x,y=_T(u,v); cx,cy=_T(CU,CV); return [x+cx,y+cy]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.25)
    # Stage 2: openings/features
    s.win(Lf,0.5,1.0,0.15,2.4,'door'); s.win(Lf,0.18,0.9,1.0,2.5); s.win(Lf,0.82,0.9,1.0,2.5)  # west front
    for t in (0.35,0.65): s.win(Bk,t,0.9,1.0,2.5)  # south two
    for t in (0.45,0.60,0.75,0.90): s.win(F,t,0.9,1.0,2.5)  # north four grouped east
    # Stage 3: materials/refinement
    s.chimney(W2-0.7,D2-0.7,3.0,7.4,0.75); s.column(W2-0.7,D2-0.7,7.4,8.2,0.14,mat='accent')
    s.band(-W2,W2,-D2,D2,0,0.35,mat='trim',off=0.06); s.steps(Lf,0.5,w=1.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.35m/total 5.8m from nomination form + photo proportion; Overture height 2.962603807449341 noted not solely relied on.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
