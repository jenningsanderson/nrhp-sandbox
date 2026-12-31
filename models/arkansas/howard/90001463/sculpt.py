#!/usr/bin/env python3
"""Nashville American Legion Building (90001463), AR 27 W of Main St., Nashville.
Evidence: Nashville American Legion Building: single-story rubble stone (conglomerate 'natural aggregate') masonry, Craftsman influences, rectangular plan, small later rear shed, two exterior stone side chimneys opposite on E/W elevations, stone foundation, gable roof composition shingles; north front double-leaf Craftsman entry (3 vertical panes/leaf) + concrete stairs, facade 3 bays divided by four projecting stone buttresses, flanking 6/6 windows, box cornice with five exposed purlins, exposed rafters sides; E/W elevations 2 windows north + 3 south of chimney; south central single entry, shed west, one window east. Section 7 read; Photos PDF placeholder, text photos not rendered.
MATCH: score 27.0, dist 13.0 m, area 423.9 m2, margin 6.8 over 22.9 m2 sliver; nearest <=25 m, large rectangular hall footprint fits single-story Legion hall; assumptive identity_held. 208 m2 neighbour east rejected (smaller, farther). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 21.3m at -1.9deg, v depth 19.9m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90001463"; NAME="Nashville American Legion Building"; GERS="f55485bd-ebbb-47d1-a349-97d68a8f50e2"
ANG=-1.9; EAVE=4.2; TOTAL=7.0; W=21.3; D=19.9
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.3, 0.26, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-93.8506085,33.93355375)
FOOTPRINTS=[{'gersId': 'f55485bd-ebbb-47d1-a349-97d68a8f50e2', 'version': 4, 'outline': [[-93.85072, 33.933647], [-93.8507274, 33.933467], [-93.850497, 33.9334605], [-93.8504896, 33.9336405], [-93.85072, 33.933647]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000066834c32727657c01781b1be81f74040e9335651727657c09772bed87bf740402716f88a6e7657c0cdcd37a27bf74040a465ee6b6e7657c04ddc2a8881f7404066834c32727657c01781b1be81f74040",-93.8506085,33.93355375)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
Nseg=((-W2,D2),(W2,D2)); Sseg=((W2,-D2),(-W2,-D2)); Wseg=((-W2,-D2),(-W2,D2)); Eseg=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.5)
    # Stage 2
    s.win(Nseg,0.5,2.0,0.3,3.0,'door')
    for t in (0.2,0.8): s.win(Nseg,t,1.1,1.3,3.2)
    for seg in (Eseg,Wseg):
     for t in (0.12,0.28,0.62,0.78,0.92): s.win(seg,t,1.1,1.3,3.2)
    s.win(Sseg,0.5,1.2,0.3,2.9,'door'); s.win(Sseg,0.78,1.1,1.3,3.2)
    # Stage 3
    for u in (-W2+0.3,-W2/3,W2/3,W2-0.3): s.box(u-0.45,u+0.45,D2,D2+0.55,0,3.6,mat='wall')  # front buttresses
    for u in (-W2+0.3,W2-0.3): s.box(u-0.45,u+0.45,-D2-0.55,-D2,0,3.6,mat='wall')
    s.chimney(W2+0.35,0,0,7.6,1.1); s.chimney(-W2-0.35,0,0,7.6,1.1)
    s.box(-W2+1,-2,-D2-2.2,-D2,0,2.7,mat='wall'); s.roof_shed_v(-W2+1,-2,-D2-2.2,-D2,2.5,3.0)  # rear shed
    s.steps(Nseg,0.5,w=2.6,top=0.6,n=3); s.steps(Sseg,0.5,w=2.0,top=0.6,n=3)
    s.brackets(Nseg,EAVE,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Text PDF photo pages (Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
