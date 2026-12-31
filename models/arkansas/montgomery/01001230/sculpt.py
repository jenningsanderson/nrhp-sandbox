#!/usr/bin/env python3
"""Mount Ida Cities Service Filling Station (01001230), 204 Whittington, Mount Ida.
Evidence: Mount Ida Cities Service Filling Station (c.1925): pentagonal frame building sheathed in brick covered with thin stucco-like material, Craftsman influences, continuous concrete foundation, metal hipped roof covering building + attached car canopy on brick pillars/piers toward Whittington St (SW facade), pressed-tin canopy ceiling; facade two large stationary 4-pane windows flanking entrance + single-light transom; SE side blank, rear sides blank with small c.2000 addition, NW side single 6-light window. Section 7 read; B&W photos viewed (canopy, pillars).
MATCH: score 90.0 point-in-footprint, area 151.2 m2, margin 62.4; footprint includes canopy extent. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 9.5m at -0.8deg, v depth 16.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="01001230"; NAME="Mount Ida Cities Service Filling Station"; GERS="914fff58-c983-43d2-a46d-decd3ce79230"
ANG=-0.8; EAVE=3.7; TOTAL=5.4; W=9.5; D=16.0
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.4, 0.3, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-93.63378343,34.55651325)
FOOTPRINTS=[{'gersId': '914fff58-c983-43d2-a46d-decd3ce79230', 'version': 4, 'outline': [[-93.6338362, 34.5564416], [-93.633733, 34.5564404], [-93.6337306, 34.5565849], [-93.6338339, 34.5565861], [-93.6338362, 34.5564416]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005781b5c5906857c02411757a394741405859db148f6857c02a166470394741405e5eca0a8f6857c045798b2c3e47414027e60fbc906857c03f749c363e4741405781b5c5906857c02411757a39474140",-93.63378343,34.55651325)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
Nseg=((-W2,D2),(W2,D2)); Sseg=((W2,-D2),(-W2,-D2)); Wseg=((-W2,-D2),(-W2,D2)); Eseg=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    # pentagonal main block (north) + canopy (south)
    s.prism([(-W2,-1),(W2,-1),(W2,D2-2.5),(0,D2),(-W2,D2-2.5)],0,EAVE,mat='wall')
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,2.6,over=0.45)
    # Stage 2
    s.win(((-W2,-1),(W2,-1)),0.5,1.2,0.2,2.8,'door')
    for t in (0.2,0.8): s.win(((-W2,-1),(W2,-1)),t,1.8,1.0,2.9)
    s.win(((-W2,D2-2.5),(-W2,-1)),0.5,1.0,1.4,2.7)
    # Stage 3
    for u in (-W2+0.7,W2-0.7): s.box(u-0.35,u+0.35,-D2+0.4,-D2+1.1,0,3.3,mat='wall')  # canopy brick pillars
    s.box(-2.5,2.5,D2-1.2,D2,0,2.6,mat='wall')  # small rear addition
    s.band(-W2,W2,-1,D2-2.5,3.45,3.7,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 5.4m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Text PDF photo pages (Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
