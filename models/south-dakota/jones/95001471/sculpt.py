#!/usr/bin/env python3
"""Freier Round Barn (95001471), South Dakota tranche C. Nomination Section 7 read + photos viewed where digitized (see README); held pending judge. No generic generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '9d707288-47e0-4252-a4c1-8fd8c2a2954b', 'version': 4, 'outline': [[-100.4829667, 43.9520083], [-100.4830941, 43.9520125], [-100.4831042, 43.9518545], [-100.4829099, 43.9518481], [-100.4829011, 43.9519849], [-100.4829359, 43.9519861], [-100.4829384, 43.9519475], [-100.4829705, 43.9519486], [-100.4829667, 43.9520083]]},
]
import math, sys
from pathlib import Path
REF="95001471"; NAME="Freier Round Barn"
GERS="9d707288-47e0-4252-a4c1-8fd8c2a2954b"
ANG=0; EAVE=5.6; TOTAL=9.3
WALL=[0.55, 0.16, 0.12, 1]; ROOF=[0.45, 0.4, 0.34, 1]; ACCENT=[0.18,0.2,0.24,1]; TEXTURE="clapboard"
ANCHOR=(-100.4829776, 43.9519488125)
WKB="01030000000100000009000000a76329ede81e59c0a2027168dbf94540ff188403eb1e59c00d71ac8bdbf94540dbe3e02deb1e59c07506465ed6f9454089daecfee71e59c03f219628d6f94540f5ec03dae71e59c096e425a4daf945401e24fa6be81e59c090df36aedaf94540e27e7676e81e59c026016a6ad9f94540b29b19fde81e59c08b3ca473d9f94540a76329ede81e59c0a2027168dbf94540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

# True-round 60 ft (18.3 m) barn; ML outline squared/notched. Circle centre offset
# from vertex-mean anchor (notch vertices skew it): centre (-2.0,-2.0), r=8.8.
CX,CY,R=-2.0,-2.0,8.8
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.cyl(CX,CY,R,0,EAVE,mat="wall",seg=36)  # two-story round wood frame, red vertical steel siding
    s.cone(CX,CY,R+0.35,EAVE,TOTAL,mat="roof",seg=36)  # 1941 conical wood-shingle roof
    if stage<2: return s
    import math as _m
    def tang(deg,w,h0,h1,kind="rect"):
        a=_m.radians(deg); px,py=CX+R*_m.cos(a),CY+R*_m.sin(a)
        tx,ty=-_m.sin(a),_m.cos(a)
        s.win(((px-tx,py-ty),(px+tx,py+ty)),0.5,w,h0,h1,kind)
    for i in range(18):  # 18 four-pane fixed sash windows evenly spaced
        tang(i*20+10,0.95,2.1,3.3)
    tang(270,3.4,0.15,4.3,"door")  # large south sliding door, two leaves
    for deg in (0,90,180): tang(deg,1.5,0.15,3.4,"door")  # E/N/W single doors, split leaves
    if stage<3: return s
    s.cyl(CX,CY,R+0.06,0,0.95,mat="trim",seg=36)  # concrete foundation ~3 ft above ground
    s.cyl(CX,CY,R+0.05,EAVE-0.28,EAVE,mat="accent",seg=36)  # eave trim ring
    for i in range(24):  # vertical board-and-batten / steel siding seams
        a=i*15; import math as _m; r=_m.radians(a)
        s.box(CX+(R+0.03)*_m.cos(r)-0.05,CX+(R+0.03)*_m.cos(r)+0.05,
              CY+(R+0.03)*_m.sin(r)-0.05,CY+(R+0.03)*_m.sin(r)+0.05,0.95,EAVE-0.28,"accent")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo/nomination-estimated (see README); held pending independent judge.")
if __name__=="__main__":
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"stage":3,"footprintProblem":"wrong-shape",
                "heldReason":'pending judge; ML outline squared/notched vs true-round 60ft plan; round form modelled inside envelope'}))
