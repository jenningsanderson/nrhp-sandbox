#!/usr/bin/env python3
"""Madison School, District No. 1 (80000271), NH 113, Madison.
Evidence read/viewed: NPS nomination Text Section 7 + Photos PDF (cache-carroll-1). 1.5-story gable clapboard frame on split granite, chimney inside rear wall at ridge, north closet projection and NE woodshed; south gable facade two doorways with transoms, square louvered gable window, bank of five windows NE/east, pair north, two small west windows under entablature; Greek Revival pilaster corner boards, wide architrave, deep cornice returns. Photos show two front doors, sign, five-window east bank, dark lower band.
MATCH: REJECTED top c916b02d 477.9m2 23x20.7m south across NH113 (far too large, wrong side) and 383a1d4c 2724m2 elementary school. Reassigned 85726437 v2 score3.2 dist36.8m area72.2, 8.0x9.1m one-room scale, north of road/west-southwest of elementary, size+position convergence; 25-50m band so assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point [-71.15286687199995, 43.89643507400007].
Frame: u at 33deg, U -4.409999999999999..4.409999999999999, V -3.9..3.9 rooted in Overture footprint extents.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000271"; NAME='Madison School, District No. 1'; GERS="85726437-e45c-48c6-843f-fc268cc6e5db"
ANG=33; EAVE=3.6; TOTAL=6.4
U0=-4.409999999999999; U1=4.409999999999999; V0=-3.9; V1=3.9
WALL=[0.95, 0.93, 0.88, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.35, 0.3, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-71.1523395, 43.8964718)
FOOTPRINTS=[
 {'gersId': '85726437-e45c-48c6-843f-fc268cc6e5db', 'version': 2, 'outline': [[-71.1522651, 43.8964632], [-71.1523183, 43.8965239], [-71.1524139, 43.8964804], [-71.1523607, 43.8964197], [-71.1522651, 43.8964632]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009e341eb6bec951c0a4085f4ebff2454045454195bfc951c08b4a8f4bc1f245402cfd3a26c1c951c0a4c0a7debff2454086ec1747c0c951c0bd7e77e1bdf245409e341eb6bec951c0a4085f4ebff24540",-71.1523395,43.8964718)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.4)

    for t in (0.28,0.72): s.win(Bk,t,1.05,0.15,2.65,'door'); s.win(Bk,t,1.0,2.75,3.15)
    s.win(Bk,0.5,0.95,4.35,5.35)  # square louvered gable window (front = -v)
    for t in (0.18,0.34,0.5,0.66,0.82): s.win(Rt,t,0.78,1.05,2.85)  # bank of five, east
    for t in (0.3,0.7): s.win(F,t,0.9,1.1,2.8)
    for t in (0.35,0.65): s.win(Lf,t,0.75,2.35,3.25)  # small high west windows

    s.band(U0,U1,V0,V1,0,0.95,mat='accent',off=0.05)  # dark lower band in photos
    s.band(U0,U1,V0,V1,3.25,3.65,mat='trim',off=0.10)  # entablature/cornice
    s.chimney(0,V1-0.7,5.4,7.3,0.75,mat='accent')
    s.steps(Bk,0.28,w=1.5,top=0.3,n=2); s.steps(Bk,0.72,w=1.5,top=0.3,n=2)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.4m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
