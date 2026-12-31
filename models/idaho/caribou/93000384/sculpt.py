#!/usr/bin/env python3
"""Enders Hotel (93000384), 76 S. Main St., Soda Springs, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1919 three-story Commercial Style hotel oriented east, light-grey brick east facade, metal cornice with block modillions/cartouches capping piers, paired 1/1 double-hung sash recessed between piers with shutters, parapet with central triangular name block, ground floor three bays (centre lobby entrance, side shops, marble trim, marquee), upper levels C-shaped opening south, other walls common orange brick with segmental-arch 1/1 sash. Photos viewed east and east/south.
MATCH: Chosen 2a8b37f4 v1 name-sim 1.00 'Enders Hotel' area547.0m2 27.9x20m at NRHP point, exact-name identity. REJECTED nearest f3465163 (1291m2, 63.6m long merged block east across Main St) despite score32/dist8, and fire-station candidate 89f1eba7.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 20.0m at 90deg, v depth 27.9m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000384"; NAME='Enders Hotel'; GERS="2a8b37f4-9da1-46fd-963d-4af892d73776"
ANG=90; EAVE=11.0; TOTAL=12.3; W=20.0; D=27.9
WALL=[0.72, 0.68, 0.62, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.58, 0.36, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-111.60405,42.657350825)
FOOTPRINTS=[
 {'gersId': '2a8b37f4-9da1-46fd-963d-4af892d73776', 'version': 1, 'outline': [[-111.6042201, 42.6572625], [-111.6038818, 42.6572605], [-111.6038799, 42.6574392], [-111.6042182, 42.6574411], [-111.6042201, 42.6572625]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007f45c88aabe65bc09031772d215445409369d9ffa5e65bc0ef39b01c215445408d4de1f7a5e65bc0e08dbbf7265445407929d082abe65bc0ecc5ab07275445407f45c88aabe65bc09031772d21544540",-111.60405,42.657350825)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,4.0)
    s.walls(-W2,W2,3.0,D2,4.0,EAVE)
    s.walls(-W2,-2.0,-D2,3.0,4.0,EAVE)
    s.walls(5.0,W2,-D2,3.0,4.0,EAVE)
    s.box(-W2-0.18,W2+0.18,-D2-0.18,D2+0.18,EAVE,TOTAL-0.55,mat='wall')
    F=((W2,-D2),(-W2,-D2))
    for i in range(6):
     u=-8.3+i*3.32
     for h in (5.1,8.3): s.win(F,(W2-u)/W,1.55,h,h+2.15)
    s.win(F,0.5,2.0,0.25,3.55,'door')
    for t in (0.2,0.8): s.win(F,t,4.2,0.65,3.55)
    for t in (0.25,0.5,0.75):
     for h in (5.1,8.3):
      s.win(((-W2,-D2),(-W2,D2)),t,1.15,h,h+2.0,'arch')
      s.win(((W2,D2),(W2,-D2)),t,1.15,h,h+2.0,'arch')
    for i in range(7):
     u=-10+i*3.33; s.box(u-0.3,u+0.3,-D2-0.24,-D2,4.0,EAVE,mat='wall')
    s.band(-W2,W2,-D2,D2,10.45,11.0,mat='trim',off=0.2)
    s.prism([(-2.4,-D2-0.3),(2.4,-D2-0.3),(0,-D2-0.3)],TOTAL-0.55,TOTAL+0.35,mat='trim')
    s.box(-3.2,3.2,-D2-1.25,-D2,3.65,3.95,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 12.3m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
