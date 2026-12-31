#!/usr/bin/env python3
"""Palmer, Jordan, House (04000136), 101 S. Main St., Taylor.
Evidence: One-story Neoclassical cast-stone rusticated-block house 33x35ft incl. porch, recessed NW corner porch on 3 classical columns, medium hip roof, gablet dormer-ventilators, bellcast eaves, 2/2 windows. Photo 1 viewed.
MATCH: Nearest candidate rejected: 16.3x9.9m elongated, h3.0. Chosen 2nd candidate score27.5 dist12.5m area137.2, 11.6x12.3m near-square, h4.9, fits 33x35ft+porch and hip height; identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.6m at 0deg, v depth 12.3m. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="04000136"; NAME="Palmer, Jordan, House"; GERS="85467d5e-1577-4472-9eeb-b11d8ac2c608"
ANG=0; EAVE=3.6; TOTAL=6.2; W=11.6; D=12.3
WALL=[0.72, 0.68, 0.62, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="stone"
ANCHOR=(-110.09080925,34.46333395)
FOOTPRINTS=[{'gersId': '85467d5e-1577-4472-9eeb-b11d8ac2c608', 'version': 2, 'outline': [[-110.090749, 34.4633898], [-110.0908724, 34.4633876], [-110.0908695, 34.4632781], [-110.0907461, 34.4632803], [-110.090749, 34.4633898]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000043c9e4d4ce855bc06626625b503b4140fa8678dad0855bc09bafed48503b41400cad4eced0855bc0fc3960b24c3b414055efbac8ce855bc0c7b0d4c44c3b414043c9e4d4ce855bc06626625b503b4140",-110.09080925,34.46333395)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: recessed NW corner porch made legible - open corner with
    # classical columns at the wall line, porch roof under the eave, dark
    # recessed back walls; porch-zone window removed.
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,2.6,over=0.5)
    for t in (0.18,0.45): s.win(Lf,t,0.95,1.0,2.8)
    for t in (0.3,0.7): s.win(F,t,0.95,1.0,2.8); s.win(Bk,t,0.95,1.0,2.8); s.win(Rt,t,0.95,1.0,2.8)
    s.win(Lf,0.82,1.1,0.2,2.7,'door')  # door into the NW porch
    # porch: deck, recessed back panels, 3 classical columns, flat roof
    s.box(-W2-0.15,-W2+3.1,D2-3.3,D2+0.15,0,0.35,mat='trim')
    s.box(-W2+0.02,-W2+3.0,D2-3.25,D2-3.05,0.35,3.3,mat='accent')
    s.box(-W2+2.85,-W2+3.05,D2-3.25,D2-0.02,0.35,3.3,mat='accent')
    for (u,v) in ((-W2+0.32,D2-0.32),(-W2+2.75,D2-0.32),(-W2+0.32,D2-2.95)):
        s.column(u,v,0.35,3.3,0.19)
        s.box(u-0.24,u+0.24,v-0.24,v+0.24,3.05,3.3,mat='trim')  # capital
    s.box(-W2-0.3,-W2+3.25,D2-3.45,D2+0.3,3.3,3.58,mat='roof')  # porch roof
    s.dormer(0,D2-1.1,'N',4.15,w=1.5,h=1.3,depth=1.3)
    s.dormer(0,-D2+1.1,'S',4.15,w=1.5,h=1.3,depth=1.3)
    s.band(-W2,W2,-D2,D2,3.35,3.6,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination form, photo proportion and footprint scale; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
