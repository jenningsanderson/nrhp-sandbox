#!/usr/bin/env python3
"""US Post Office (86001173), 310 N. Fourth St., Kingman.
Evidence: 1935 US Post Office, Period Revival/Italian influence, 1 story 50x70ft, stucco over concrete block, flat built-up roof flat parapet, original 6/6 windows with arched recessed openings, recessed entry with original wood framing, concrete steps, canales of metal, modest Italian Revival influence (inventory pp.1-2, photo SW). Text not digitized.
MATCH: score39.2 d0.8m area321.3; Masonic Lodge footprint 2.5m away rejected (separate ref 86001164). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15.4m at -6.9deg, v depth 20.9m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001173"; NAME='US Post Office'; GERS="7d3e1c94-c343-489b-a7c3-652b5e2227f0"
ANG=-6.86; EAVE=4.8; TOTAL=5.6; W=15.4; D=20.9; CU=0.0; CV=0.0
WALL=[0.92, 0.87, 0.74, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="stucco"
ANCHOR=(-114.05253582,35.19040392)
FOOTPRINTS=[
 {'gersId': '7d3e1c94-c343-489b-a7c3-652b5e2227f0', 'version': 1, 'outline': [[-114.0524576, 35.1904723], [-114.0526257, 35.1904888], [-114.0526531, 35.1903013], [-114.0524851, 35.1902849], [-114.0524576, 35.1904723]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004e1b1f775b835cc09fa5756561984140761b2f385e835cc08c20dfef619841401da21bab5e835cc072f101cb5b984140bf0177ea5b835cc019366f415b9841404e1b1f775b835cc09fa5756561984140",-114.05253582,35.19040392)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (flat roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE-0.25,EAVE+0.15,mat='roof'); s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.25,mat='trim',off=0.07)
    # Stage 2: openings/features on modelled walls (front bays [0.16, 0.32, 0.68, 0.84], door t=0.5, 4 side bays/floor)
    s.win(F,0.16,0.95,1.00,2.70,'arch')
    s.win(F,0.32,0.95,1.00,2.70,'arch')
    s.win(F,0.68,0.95,1.00,2.70,'arch')
    s.win(F,0.84,0.95,1.00,2.70,'arch')
    s.win(Lf,0.20,0.9,1.00,2.70,'arch')
    s.win(Lf,0.40,0.9,1.00,2.70,'arch')
    s.win(Lf,0.60,0.9,1.00,2.70,'arch')
    s.win(Lf,0.80,0.9,1.00,2.70,'arch')
    s.win(Rt,0.20,0.9,1.00,2.70,'arch')
    s.win(Rt,0.40,0.9,1.00,2.70,'arch')
    s.win(Rt,0.60,0.9,1.00,2.70,'arch')
    s.win(Rt,0.80,0.9,1.00,2.70,'arch')
    s.win(Bk,0.3,0.9,1.00,2.70,'arch'); s.win(Bk,0.7,0.9,1.00,2.70,'arch')
    s.win(F,0.5,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.band(U0,U1,V0,V1,4.5,4.8,mat='trim',off=0.09)
    s.steps(F,0.5,w=3.0,top=0.45,n=3)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 5.6m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
