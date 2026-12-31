#!/usr/bin/env python3
"""Pond Creek Masonic Lodge #125 (10000622), 126 Broadway Ave, Pond Creek.
Evidence read/viewed: NPS nomination Text Section 7 + Photos (in Text PDF where Photos PDF not digitized). 1953 Modern Movement split-level tan-brick lodge, flat roof dark-brown metal cornice, continuous glass-block band across south main facade wrapping east, 7 grade awning windows south separated by darker brown brick, entry portico half-story above grade with concrete slab roof/massive piers/planters, one-story stone-ashlar entry projection with shaped stone frame + Masonic emblem (emblem not modelled), west grade entry with cantilever hood + 4+4 awning windows, north 7 grade windows/no upper, aluminium glass doors. Photos in Text PDF viewed.
MATCH: score38.6 dist1.4 area199.2 19.4x10.3m, margin 38.2 over next; long E-W block matches south main facade/glass-block band. GERS 46916914-4d82-47f5-bfe9-f53b49e0d7b5 v4 score 38.6 dist 1.4m area 199.2m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 19.4m at 0deg, v depth 10.3m. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="10000622"; NAME="Pond Creek Masonic Lodge #125"; GERS="46916914-4d82-47f5-bfe9-f53b49e0d7b5"
ANG=0; EAVE=6.9; TOTAL=7.25; W=19.4; D=10.3
WALL=[0.72, 0.6, 0.44, 1]; ROOF=[0.28, 0.2, 0.16, 1]; ACCENT=[0.55, 0.68, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-97.79958049999999,36.671541500000004)
FOOTPRINTS=[{'gersId': '46916914-4d82-47f5-bfe9-f53b49e0d7b5', 'version': 4, 'outline': [[-97.799689, 36.671495], [-97.799472, 36.671495], [-97.799472, 36.671588], [-97.799689, 36.671588], [-97.799689, 36.671495]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000247ec51a2e7358c0b936548cf355424055849b8c2a7358c0b936548cf355424055849b8c2a7358c06a317898f6554240247ec51a2e7358c06a317898f6554240247ec51a2e7358c0b936548cf3554240",-97.79958049999999,36.671541500000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    for i in range(6):  # panelled walls so band/windows render without quad occlusion
        a=-W2+i*W/6; b=-W2+(i+1)*W/6
        s.seg((a,-D2),(b,-D2),0,EAVE); s.seg((b,D2),(a,D2),0,EAVE)
    for i in range(3):
        a=-D2+i*D/3; b=-D2+(i+1)*D/3
        s.seg((W2,a),(W2,b),0,EAVE); s.seg((-W2,b),(-W2,a),0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')
    s.walls(3.2,8.6,-D2-1.7,-D2,0,3.6)  # one-story entry projection, south
    s.box(2.9,9.0,-D2-2.3,-D2+0.2,3.6,3.95,mat='trim')  # concrete portico slab roof
    # stage-5: truly continuous glass-block band, full south length wrapping SE corner onto east
    for i in range(6):  # segmented rects so band renders continuous, no gaps
        s.win(((-W2,-D2),(W2,-D2)),(i+0.5)/6,3.22,4.35,5.85)
    for i in range(3):  # east leg: v=-5.15..1.5, meets south band at corner
        s.win(Rt,0.677+(i-1)*0.215,2.22,4.35,5.85)
    s.box(W2-0.12,W2+0.1,-D2-0.1,-D2+0.12,4.35,5.85,mat='accent')  # corner wrap joint
    for i in range(13):  # glass-block vertical joints, south
        u=-8.7+i*1.45; s.box(u-0.04,u+0.04,-D2-0.09,-D2,4.35,5.85,mat='trim')
    for i in range(5):  # glass-block joints, east leg
        v=-4.6+i*1.45; s.box(W2,W2+0.09,v-0.04,v+0.04,4.35,5.85,mat='trim')
    for i in range(6):  # darker stacked-bond brick separators between grade windows
        u=-7.23+i*2.23; s.box(u-0.35,u+0.35,-D2-0.08,-D2,0.4,1.9,mat='roof')
    for i in range(7): s.win(((-W2,-D2),(W2,-D2)),0.07+i*0.115,1.35,0.55,1.75)
    s.win(((3.2,-D2-1.7),(8.6,-D2-1.7)),0.5,1.9,1.55,3.45,'door')
    for t in (0.22,0.42,0.62,0.82):
        s.win(Lf,t,1.25,2.5,3.7); s.win(Lf,t,1.25,0.55,1.7)
    s.win(Lf,0.08,1.05,0.15,2.45,'door')
    for i in range(7): s.win(Bk,0.08+i*0.14,1.3,0.55,1.75)
    s.win(Bk,0.9,1.05,1.5,3.6,'door')
    s.band(-W2,W2,-D2,D2,6.55,6.9,mat='roof',off=0.14)
    s.box(3.35,8.45,-D2-1.85,-D2-1.68,0.9,3.55,mat='trim')  # ashlar stone entry face
    # stage-5: massive concrete piers on east side of portico + 3 horizontal connectors
    s.box(8.15,8.8,-D2-1.95,-D2-1.3,0,3.6,mat='trim')
    s.box(8.15,8.8,-D2-0.65,-D2,0,3.6,mat='trim')
    for hh in (1.1,1.95,2.8): s.box(8.3,8.65,-D2-1.55,-D2-0.4,hh,hh+0.2,mat='trim')
    s.box(3.2,3.75,-D2-1.95,-D2-1.4,0,3.6,mat='trim')  # west pier
    for i in range(6): s.box(4.9,7.3,-D2-2.0-i*0.32,-D2-1.68-i*0.32,0,1.5-i*0.25,mat='trim')  # half-story steps
    # shaped stone frame around ashlar entry face (emblem not modelled)
    s.box(3.35,8.45,-D2-1.92,-D2-1.84,3.35,3.6,mat='trim'); s.box(3.35,8.45,-D2-1.92,-D2-1.84,0.65,0.9,mat='trim')
    s.box(3.35,3.6,-D2-1.92,-D2-1.84,0.65,3.6,mat='trim'); s.box(8.2,8.45,-D2-1.92,-D2-1.84,0.65,3.6,mat='trim')
    s.box(-W2-0.85,-W2+0.1,-D2+0.1,-D2+1.7,2.65,2.82,mat='trim')  # west cantilever hood
    s.box(3.85,4.8,-D2-2.6,-D2-1.85,0,0.85,mat='trim'); s.box(7.4,8.35,-D2-2.6,-D2-1.85,0,0.85,mat='trim')  # planters flanking steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.9m/total 7.25m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
