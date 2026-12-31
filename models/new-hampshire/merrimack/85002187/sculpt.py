#!/usr/bin/env python3
"""Whipple, Dr. Solomon M., House (85002187), Main St., New London.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1850 two-story white Greek Revival house, original block 16x36ft, 3 bays, one room deep, flush-board front, 8/12 asphalt roof ridge parallel Main St, pediment gables with triangular louvered vents, Doric pilasters/entablature, tripartite window over door, 6/6 sash with shutters, 4-panel door+sidelights, 1940s Doric portico with balustrade; two continuous-architecture additions to renovated barn behind. Photos viewed gable/front.
MATCH: REJECTED top bc9936fe 'New London Information Office' 58.4m2 6.8x8.6m at 24.4m (wrong name/size, across Main) and 0fa71ee1 1390.6m2 modern assisted-living merged mass at 27.3m. Chosen 8cce93e7 score10.6 dist29.4m area234.5m2 17.6x13.4m south side of Main, street-parallel orientation, house+additions+barn continuous form; 25-50m with convergence, identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u width 17.6m at 57.5deg, v depth 13.4m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002187"; NAME="Whipple, Dr. Solomon M., House"; GERS="8cce93e7-f6b1-4a61-a70a-ea4e62816452"
ANG=57.5; EAVE=6.2; TOTAL=8.0; W=17.6; D=13.4
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.28, 0.27, 0.26, 1]; ACCENT=[0.16, 0.2, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-71.9845652,43.413371)
FOOTPRINTS=[
 {'gersId': '8cce93e7-f6b1-4a61-a70a-ea4e62816452', 'version': 2, 'outline': [[-71.984577, 43.4134703], [-71.9846938, 43.4133363], [-71.9845534, 43.4132717], [-71.9844366, 43.4134058], [-71.984577, 43.4134703]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000034d93f4f03ff51c0042f4498ecb44540bce4243905ff51c0f45f3134e8b44540998a43ec02ff51c061ee4916e6b44540117f5e0201ff51c0057d337beab4454034d93f4f03ff51c0042f4498ecb44540",-71.9845652,43.413371)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # stage 1
    # stage-5: front block shrunk to documented 36x16ft (11.0x4.88m) one-room-deep core at front of footprint
    s.walls(-8.8,2.2,1.82,6.7,0,EAVE); s.roof_gable(-8.8,2.2,1.82,6.7,EAVE,TOTAL,axis='u',over=0.3)
    s.walls(-8.8,2.2,-1.6,1.82,0,5.0); s.roof_gable(-8.8,2.2,-1.6,1.82,5.0,6.3,axis='u',over=0.25)  # first continuous addition, stepped down
    s.walls(-8.8,2.2,-6.7,-1.6,0,4.2); s.roof_gable(-8.8,2.2,-6.7,-1.6,4.2,5.4,axis='u',over=0.25)  # second addition, lower still
    s.walls(2.2,8.8,-6.7,6.7,0,4.8); s.roof_gable(2.2,8.8,-6.7,6.7,4.8,6.9,axis='v',over=0.3)  # barn, lowered/shallower than stage 3
    # stage 2
    F=((-8.8,6.7),(2.2,6.7))
    for t in (0.18,0.82): s.win(F,t,1.05,1.0,3.1); s.win(F,t,1.05,3.9,5.9)
    for dt in (-0.055,0,0.055): s.win(F,0.5+dt,0.62,3.9,5.9)
    s.win(F,0.5,1.25,0.25,2.85,'door')
    for seg in (((-8.8,6.7),(-8.8,1.82)),((2.2,1.82),(2.2,6.7))):
     s.win(seg,0.5,1.0,1.0,3.0); s.win(seg,0.5,1.0,3.9,5.8)
    for u in (-8.82,2.22):  # triangular louvered pediment vents (not arched)
     s.B.g.triangle('accent',P(s.T(u,3.71),6.55),P(s.T(u,4.81),6.55),P(s.T(u,4.26),7.45))
    for t in (0.25,0.5,0.75): s.win(((-8.8,-6.7),(2.2,-6.7)),t,0.95,1.2,3.2)
    s.win(((8.8,6.7),(8.8,-6.7)),0.5,2.6,0.2,3.4,'door'); s.win(((2.2,6.7),(8.8,6.7)),0.5,1.0,2.0,4.2)
    # stage 3
    s.band(-8.8,2.2,1.82,6.7,5.75,6.2,mat='trim',off=0.1)
    for u in (-8.55,2.0): s.box(u-0.28,u+0.28,6.55,6.85,0,5.8,mat='trim')
    s.box(-4.9,-1.7,6.7,8.15,3.35,3.62,mat='trim')  # portico roof (overhangs footprint front)
    s.column(-4.65,7.9,0.25,3.35,0.17); s.column(-1.95,7.9,0.25,3.35,0.17)
    s.rail(((-4.9,8.12),(-1.7,8.12)),3.62,4.25,n=9)
    s.chimney(-7.4,4.26,6.8,8.7,w=0.75,mat='roof')
    for t in (0.18,0.82):
     u=-8.8+11*t
     s.box(u-0.95,u-0.62,6.64,6.76,1.0,3.1,mat='accent'); s.box(u+0.62,u+0.95,6.64,6.76,1.0,3.1,mat='accent')
    s.steps(F,0.5,w=2.2,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.0m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
