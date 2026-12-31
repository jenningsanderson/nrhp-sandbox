#!/usr/bin/env python3
"""Arivaca Schoolhouse (12000199), 17180 W. 4th St., Arivaca.
Evidence: 1879/1920s adobe schoolhouse 22x68 ft, smooth plaster, wood-frame gable-end roof corrugated steel, two main rooms. Section 7 read.
MATCH: identity_held: named candidate 'Arivaca Schoolhouse' 266m from NRHP point, 164m2 20.7m long matches 22x68ft; rejected 47m2 polygon-overlap sheds at point (wrong size). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 20.7m at 90deg, v depth 6.7m, front facade at +v (unless body notes otherwise).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="12000199"; NAME="Arivaca Schoolhouse"; GERS="182007fe-d6ef-452d-acf2-f4f672fbb95a"
ANG=90; EAVE=3.4; TOTAL=5.2; W=20.7; D=6.7
WALL=[0.9, 0.83, 0.71, 1]; ROOF=[0.6, 0.62, 0.64, 1]; ACCENT=[0.12, 0.15, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-111.33002046,31.57622702)
FOOTPRINTS=[{'gersId': '182007fe-d6ef-452d-acf2-f4f672fbb95a', 'version': 2, 'outline': [[-111.3299812, 31.5763001], [-111.3300644, 31.5763049], [-111.3300794, 31.5761174], [-111.3299961, 31.5761126], [-111.3299812, 31.5763001]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000df9277691ed55bc0792e426788933f40bae46ec61fd55bc04906cab788933f405505590520d55bc014a80f6e7c933f40af53f6a71ed55bc043d0871d7c933f40df9277691ed55bc0792e426788933f40",-111.33002046,31.57622702)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    # exact documented 22x68 ft; corrugated roof panelized, two-room opening rhythm
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.15)
    s.walls(-10.35,10.35,-3.35,3.35,0,3.4)
    s.roof_gable(-10.35,10.35,-3.35,3.35,3.4,5.2,axis='u',over=0.4)
    for t in (0.13,0.26,0.39,0.61,0.74,0.87):  # three tall sash per room per side, centre seam gap
        s.win(F,t,0.95,1.0,2.9); s.win(Bk,t,0.95,1.0,2.9)
    s.win(Rt,0.5,1.2,0.15,2.7,'door'); s.win(Lf,0.5,1.0,1.0,2.7)
    s.win(Rt,0.5,0.8,3.75,4.55)  # gable vent window
    s.band(-10.35,10.35,-3.35,3.35,3.05,3.4,mat='trim',off=0.06)
    s.band(-10.35,10.35,-3.35,3.35,0,0.4,mat='trim',off=0.05)  # foundation
    s.box(-0.18,0.18,-3.5,3.5,0,3.45,mat='trim')  # original/addition seam
    for cu,cv in ((-10.35,-3.35),(-10.35,3.35),(10.35,-3.35),(10.35,3.35)):
        s.box(cu-0.14,cu+0.14,cv-0.14,cv+0.14,0,3.4,mat='trim')  # corner boards
    s.steps(Rt,0.5,w=1.9,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.2m from nomination form, documented dimensions and photo proportion; flat roofs pale behind parapets where applicable.",photo_credit="NRHP nomination text/photos or substitute cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
