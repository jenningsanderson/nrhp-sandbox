#!/usr/bin/env python3
"""Graham Hotel (79001998), Main St. and 2nd Ave., Stroud.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). 1901 two-story wood/brick Graham Hotel painted white, main 24x36ft, front porch 8x35ft with balcony/veranda above on brick+wood columns, double windows/doors to balcony, two single-stack chimneys, gable roof (photo).
MATCH: score 90.0 dist 0.0m; GERS 25f5c0ee-33fa-40e3-87b6-9b1a1383ae06 v2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -8.5..8.0 v -7.5..3.8, front S.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79001998"; NAME="Graham Hotel"; GERS="25f5c0ee-33fa-40e3-87b6-9b1a1383ae06"
ANG=0.00; EAVE=6.4; TOTAL=9.0
U0=-8.5; U1=8.0; V0=-7.5; V1=3.8
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.3, 0.34, 0.38, 1]; TEXTURE="clapboard"
ANCHOR=(-96.65481051,35.74943266)
FOOTPRINTS=[{'gersId': '25f5c0ee-33fa-40e3-87b6-9b1a1383ae06', 'version': 2, 'outline': [[-96.6549308, 35.7494298], [-96.6549283, 35.7493396], [-96.654671, 35.7493443], [-96.6546735, 35.7494345], [-96.6547217, 35.7494336], [-96.6547227, 35.7494684], [-96.6548234, 35.7494666], [-96.654824, 35.7494905], [-96.6549057, 35.749489], [-96.654904, 35.7494303], [-96.6549308, 35.7494298]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000029c9df62ea2958c0ecd2d050eddf4140646e6358ea2958c082cc295ceadf4140efa83121e62958c0d5f89683eadf4140b403ae2be62958c03fff3d78eddf4140d15ed8f5e62958c00443b170eddf4140b91c0afae62958c056b19d94eedf4140f4e967a0e82958c0df388485eedf4140b328eca2e82958c0d314014eefdf4140b2dd98f9e92958c01adb6b41efdf4140418177f2e92958c0d4900255eddf414029c9df62ea2958c0ecd2d050eddf4140",-96.65481051,35.74943266)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=S,N,E,W
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.42)
    s.win(Lf,0.167,1.0,1.05,2.95); s.win(Lf,0.167,1.0,4.15,5.85)
    s.win(Lf,0.500,1.0,1.05,2.95); s.win(Lf,0.500,1.0,4.15,5.85)
    s.win(Lf,0.833,1.0,1.05,2.95); s.win(Lf,0.833,1.0,4.15,5.85)
    s.win(Rt,0.167,1.0,1.05,2.95); s.win(Rt,0.167,1.0,4.15,5.85)
    s.win(Rt,0.500,1.0,1.05,2.95); s.win(Rt,0.500,1.0,4.15,5.85)
    s.win(Rt,0.833,1.0,1.05,2.95); s.win(Rt,0.833,1.0,4.15,5.85)
    s.win(Bk,0.167,1.0,1.05,2.95); s.win(Bk,0.167,1.0,4.15,5.85)
    s.win(Bk,0.500,1.0,1.05,2.95); s.win(Bk,0.500,1.0,4.15,5.85)
    s.win(Bk,0.833,1.0,1.05,2.95); s.win(Bk,0.833,1.0,4.15,5.85)
    s.box(U0,U1,V0-2.4,V0,2.95,3.18,mat='trim'); s.box(U0,U1,V0-2.4,V0,5.95,6.18,mat='trim')
    for i in range(5):
     u=U0+0.6+i*(U1-U0-1.2)/4; s.column(u,V0-2.15,0,5.95,0.16,mat='trim')
    s.rail(((U0,V0-2.3),(U1,V0-2.3)),3.18,4.05,n=17)
    s.win(F,0.5,1.3,0.25,2.8,'door'); s.win(F,0.5,1.2,3.35,5.8,'door')
    s.chimney(-2.0,0,7.0,9.6,0.7,mat='wall'); s.chimney(5.0,-1.0,7.0,9.4,0.7,mat='wall')
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.0m from nomination form, photo proportion and footprint height 3.530211925506592.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
