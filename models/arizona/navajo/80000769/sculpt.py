#!/usr/bin/env python3
"""Hulet, John R., House (80000769), Hulet Ave. and Smith St., Snowflake.
Evidence: 1.5-story brick house 40x46ft, cross-gable asphalt roof, corbelled chimneys, bracketed boxed eaves, scalloped bargeboards, east main facade, full-width hipped front porch (4 turned posts), 3-opening facade, south porch, 1-story brick rear addition. Photo E/S viewed.
MATCH: score35.2 dist4.8m area170.6, margin 22.0; 14.5x13.5m fits 40x46ft+porches/addition. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.5m at 0deg, v depth 13.5m. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="80000769"; NAME="Hulet, John R., House"; GERS="5735b4b4-daec-4113-8f0f-a981a48c3feb"
ANG=0; EAVE=5.8; TOTAL=9.0; W=14.5; D=13.5
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-110.08258892,34.5096786)
FOOTPRINTS=[{'gersId': '5735b4b4-daec-4113-8f0f-a981a48c3feb', 'version': 1, 'outline': [[-110.0826019, 34.5097271], [-110.0826604, 34.5097273], [-110.0826613, 34.5096055], [-110.0825043, 34.5096048], [-110.0825036, 34.5097032], [-110.082602, 34.5097037], [-110.0826019, 34.5097271]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000099c57a5949855bc04531d4bc3e41414027abd84e4a855bc06fb081be3e41414045099f524a855bc04d2ec6c03a414140e1911dc047855bc03bf1e6ba3a41414058f32dbd47855bc0515557f43d4141406325e65949855bc03a1389f83d41414099c57a5949855bc04531d4bc3e414140",-110.08258892,34.5096786)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: cross-gable over two intersecting wings and a hipped
    # (not flat-slab) full-width porch; upper front windows added.
    s.walls(-1.0,W2,-D2,D2,0,EAVE)                          # east front wing
    s.roof_gable(-1.0,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.4)
    s.walls(-W2+1.8,-1.0,-3.2,3.2,0,EAVE-0.4)               # cross wing
    s.roof_gable(-W2+1.8,1.2,-3.2,3.2,EAVE-0.4,TOTAL-0.4,axis='u',over=0.35)
    s.walls(-W2,-W2+1.8,-4.0,4.0,0,3.2)                     # rear addition
    s.roof_shed_u(-W2,-W2+1.8,-4.0,4.0,3.5,3.1)
    # east three-opening facade + upper windows
    s.win(Rt,0.5,1.2,0.2,2.9,'door')
    for t in (0.2,0.8): s.win(Rt,t,0.95,1.0,2.9); s.win(Rt,t,0.9,4.0,5.6)
    north=((-1.0,D2),(W2,D2)); south=((W2,-D2),(-1.0,-D2))
    for t in (0.3,0.7):
        s.win(north,t,0.9,1.0,2.9); s.win(north,t,0.9,4.0,5.6)
        s.win(south,t,0.9,1.0,2.9); s.win(south,t,0.9,4.0,5.6)
    s.win(((-1.0,3.2),(-W2+1.8,3.2)),0.5,0.9,1.0,2.9)
    s.win(((-W2+1.8,-3.2),(-1.0,-3.2)),0.5,0.9,1.0,2.9)
    for t in (0.3,0.7): s.win(((-W2,-4.0),(-W2,4.0)),t,0.9,1.0,2.7)
    # full-width hipped front porch
    s.box(W2,W2+1.9,-D2,D2,0,0.3,mat='trim')
    s.roof_hip(W2,W2+1.9,-D2,D2,3.0,3.95,1.7,over=0.25)
    for v in (-D2+0.3,-2,2,D2-0.3): s.column(W2+1.7,v,0.3,3.0,0.15)
    # south porch (small, on the cross wing)
    s.box(-4.5,-1.5,-5.6,-3.2,2.75,2.95,mat='roof')
    for u in (-4.3,-1.7): s.column(u,-5.4,0,2.75,0.12)
    s.chimney(3.1,D2-0.7,8.0,9.8,0.8); s.chimney(3.1,-D2+0.7,8.0,9.8,0.8)
    s.chimney(-W2+2.4,0,7.2,9.4,0.75)
    s.brackets(Rt,5.8,n=9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 9.0m from nomination form, photo proportion and footprint scale; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
