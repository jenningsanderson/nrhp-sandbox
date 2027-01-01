#!/usr/bin/env python3
"""Czech Hall (80003258), S of Yukon, Yukon.
Evidence: Section 7 + Photos viewed. 1925 Czech Hall: large ramshackle frame meetinghouse, white lap siding, long gable roof, front gable with CZECH HALL sign, entrance portico on brick pedestals, small square windows along long sides, rear additions.
MATCH: score 90 point-in area951.4, margin 90; identity confident, footprint includes additions. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 34.7m at 9.1deg, v depth 27.4m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="80003258"; NAME="Czech Hall"; GERS="9379561f-6c01-44e9-b467-e95601a1d2af"
ANG=9.1; EAVE=5.0; TOTAL=8.0; W=34.7; D=27.4
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.55, 0.57, 0.6, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-97.74294864,35.46871375)
FOOTPRINTS=[
 {'gersId': '9379561f-6c01-44e9-b467-e95601a1d2af', 'version': 2, 'outline': [[-97.743176, 35.468542], [-97.7427779, 35.4685386], [-97.742775, 35.4687599], [-97.7428113, 35.4687602], [-97.7428109, 35.468791], [-97.7430322, 35.4687929], [-97.7430326, 35.4687621], [-97.7431732, 35.4687633], [-97.743176, 35.468542]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000004cb1132906f58c0b6662b2ff9bb4140422c51ac896f58c0f2f4a512f9bb4140545227a0896f58c08f160c5300bc41405a2668388a6f58c04d55905500bc414030a7ba368a6f58c05fd4ee5701bc4140ffb7edd68d6f58c06a0cdf6701bc414029379bd88d6f58c0598d806500bc4140e0505326906f58c05388916f00bc414004cb1132906f58c0b6662b2ff9bb4140",-97.74294864,35.46871375)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/bays
    # 1 storey(s), 3 front bays, 8 side bays, rect openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(3,min(16,round(W/4.4))); _sb=max(8,min(14,round(D/4.4)))
    for _i in range(1):
        _h0=0.95+_i*(EAVE/1); _h1=min(EAVE-0.45,_h0+min(2.15,EAVE/1-1.05))
        for _j in range(_fb):
            _t=(_j+0.5)/_fb
            if _i==0 and abs(_t-0.5)<0.01: continue
            s.win(F,_t,min(1.25,W/_fb*0.52),_h0,_h1,'rect')
        for _j in range(_sb):
            _t=(_j+0.5)/_sb; s.win(Lf,_t,min(1.15,D/_sb*0.5),_h0,_h1,'rect'); s.win(Rt,_t,min(1.15,D/_sb*0.5),_h0,_h1,'rect')
        for _j in range(max(2,_fb-1)):
            _t=(_j+0.5)/max(2,_fb-1); s.win(Bk,_t,min(1.15,W/_fb*0.5),_h0,_h1,'rect')
    s.win(F,0.5,1.65,0.12,2.75,'door')  # main entry
    # Stage 3: identity features/materials refinement
    s.box(-W2*0.86,W2*0.86,D2,D2+2.1,0.0,0.32,mat='trim'); [s.column(u,D2+1.85,0.32,3.15,0.13) for u in (-W2*0.8,-W2*0.4,0,W2*0.4,W2*0.8)]; s.box(-W2*0.9,W2*0.9,D2-0.1,D2+2.25,3.15,3.42,mat='roof')  # front porch
    s.box(-W2*0.72,W2*0.72,D2,D2+0.10,EAVE-1.05,EAVE-0.55,mat='trim')  # sign/inscription band, lettering not modelled
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    s.chimney(W2*0.45,-D2*0.25,EAVE-0.4,TOTAL+0.7,0.72)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 8.0m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
