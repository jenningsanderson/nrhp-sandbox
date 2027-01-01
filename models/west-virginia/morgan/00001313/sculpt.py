#!/usr/bin/env python3
"""Berkeley Springs Train Depot (504 N. Washington St., Berkeley Springs).
Evidence: 1915 Mission-style B&O depot, one-story rectangular red brick (Flemish bond), 68x20 ft, bell-cast red tile hip roof with broad open eaves, brown-brick opening surrounds and belt course, yellow wood 2/4 double-hung sash and 4-lite casements, centered stepped-out passenger entrance on both long facades, freight/baggage double doors at north end with slightly lower roof and short brick chimney, 2x6 ft BERKELEY SPRINGS signs on end facades. Section 7 + Photos PDF viewed (low hip tile roof, wide eaves, end sign, freight doors).
MATCH: Top candidate score 53.5, exact name 'Berkeley Springs Train Depot', dist 11.5 m, 176.4 m2; footprint 23.5x8.2 m in frame incl. eaves vs documented 20.7x6.1 m walls. Accepted.
Frame u at 64 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="00001313"; NAME='Berkeley Springs Train Depot'; GERS="15eaeeaa-270d-44fc-a518-0d482b51223b"
ANG=64; EAVE=3.4; TOTAL=5.4
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.62, 0.25, 0.16, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-78.22441326666667, 39.631286216666666)
FOOTPRINTS=[
 {'gersId': '15eaeeaa-270d-44fc-a518-0d482b51223b', 'version': 3, 'outline': [[-78.2243106, 39.6313652], [-78.2243891, 39.6313964], [-78.2244443, 39.6313141], [-78.2245146, 39.6312093], [-78.224436, 39.6311781], [-78.224385, 39.6312542], [-78.2243106, 39.6313652]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000005ac9d81a5b8e53c08fea2a93d0d043400c8519645c8e53c0f467e498d1d043408311a04b5d8e53c0788082e6ced043405f1e7c725e8e53c02d376277cbd04340e202d0285d8e53c0c8b9a871cad04340a12de7525c8e53c0383b08f0ccd043405ac9d81a5b8e53c08fea2a93d0d04340",-78.22441326666667,39.631286216666666)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-10.6,10.6,-3.3,3.3,0,0.35,mat='trim')
    s.walls(-10.3,6.8,-3.0,3.0,0.35,3.4)
    s.walls(6.8,10.3,-3.0,3.0,0.35,3.05)
    s.roof_hip(-10.3,6.8,-3.0,3.0,3.4,5.4,inset=3.2,over=1.25)
    s.roof_hip(6.8,10.3,-3.0,3.0,3.05,4.55,inset=1.9,over=1.1)
    for sgn in (-1,1):
        va,vb=(3.0,3.55) if sgn>0 else (-3.55,-3.0)
        s.walls(-1.3,1.3,va,vb,0.35,3.4)

        # openings/features

    for sgn in (-1,1):
        vf=3.55*sgn
        W(((-1.3,vf),(1.3,vf)),[0.5],1.15,0.35,2.75,'door')
        W(((-10.3,3.0*sgn),(6.8,3.0*sgn)),[0.10,0.24,0.68,0.82],0.95,1.05,2.85)
        W(((6.8,3.0*sgn),(10.3,3.0*sgn)),[0.5],1.7,0.35,2.65,'door')
    for ue in (-10.3,10.3):
        W(((ue,-3.0),(ue,3.0)),[0.32,0.68],0.8,1.15,2.7)

        # materials/refinement

    s.band(-10.3,10.3,-3.0,3.0,0.95,1.12,mat='trim',off=0.07)
    s.band(-10.3,6.8,-3.0,3.0,3.18,3.4,mat='trim',off=0.09)
    for ue in (-10.42,10.42):
        s.box(ue-0.06,ue+0.06,-1.5,1.5,2.82,3.42,mat='trim')
    s.chimney(8.4,0,4.0,5.15,w=0.65)
    for sgn in (-1,1):
        s.steps(((-1.3,3.55*sgn),(1.3,3.55*sgn)),0.5,w=1.8,top=0.35,n=2)
        for u in range(-9,11,2):
            s.box(u-0.09,u+0.09,3.55*sgn-0.09,3.55*sgn+0.09,3.05,3.38,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4 m / total 5.4 m from 12-ft waiting-room ceiling and photo roof proportion; Overture height 3.38 m is eave-like, not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
