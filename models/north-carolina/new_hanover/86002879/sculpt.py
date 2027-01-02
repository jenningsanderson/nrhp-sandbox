#!/usr/bin/env python3
"""Mount Lebanon Chapel and Cemetery (86002879), SR 1411, Wrightsville Beach.
Evidence: NPS PDFs not-digitized placeholders. NC HPO nomination extract (NH0582): c.1835 restored one-story gable-roofed rectangular chapel 26x37 ft, three bays wide by three deep, weatherboarded frame on brick piers, five wooden steps across entire front (north, +v), central double door flanked by diamond-quarrel casements, flush siding + pediment, east/west elevations each three pointed-arch openings with transoms, five-step cornice around building repeated in pediment and corbelled belfry rising through ridge. Cemetery not modelled.
MATCH: Chosen candidate 0: score 25.8, dist 14.2 m, area 105.1 m2, extent 8.5x12.4 m vs documented 7.9x11.3 m. A similar 101 m2 footprint 57.6 m south was rejected as a different Airlie Gardens structure; nearest+size convergence, identity held.
Frame: u width 8.5m at -37.5deg, v depth 12.4m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86002879"; NAME='Mount Lebanon Chapel and Cemetery'; GERS="cada7c91-ef9e-4826-b055-8c270e36c319"
ANG=-37.5; EAVE=4.3; TOTAL=9.0; W=8.5; D=12.4
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.28, 0.32, 0.36, 1]; TEXTURE="weatherboard"
ANCHOR=(-77.82600825,34.21398075)
FOOTPRINTS=[{'gersId': 'cada7c91-ef9e-4826-b055-8c270e36c319', 'version': 1, 'outline': [[-77.8259308, 34.2140017], [-77.8260044, 34.2140481], [-77.8260857, 34.2139598], [-77.8260121, 34.2139134], [-77.8259308, 34.2140017]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000095b0db0cdc7453c0ea645f68641b414089168f41dd7453c0aea29aed651b41405e4c8e96de7453c050d4e308631b41406be6da61dd7453c08d96a883611b414095b0db0cdc7453c0ea645f68641b4140",-77.82600825,34.21398075)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0.55,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,7.1,axis='v',over=0.4)
    for u in (-3.6,0,3.6):  # brick piers, front/rear/side rows
        s.box(u-0.28,u+0.28,-D2-0.15,-D2+0.4,0,0.6,mat='accent')
        s.box(u-0.28,u+0.28,D2-0.4,D2+0.15,0,0.6,mat='accent')
    for v in (-3.1,0,3.1):
        s.box(-W2-0.15,-W2+0.4,v-0.28,v+0.28,0,0.6,mat='accent')
        s.box(W2-0.4,W2+0.15,v-0.28,v+0.28,0,0.6,mat='accent')
    F=((-W2,D2),(W2,D2))
    s.win(F,0.5,1.7,0.6,3.3,'door')
    # front diamond-quarrel casements: rectangular casements (not Gothic)
    # with a diamond quarrel motif, flanking the central double door
    s.win(F,0.16,0.95,1.5,3.3); s.win(F,0.84,0.95,1.5,3.3)
    _a,_b=T(*F[0]),T(*F[1])
    for _t in (0.16,0.84):
        s.B.poly(_a,_b,_t,0.55,[(0,2.78),(.5,2.4),(0,2.02),(-.5,2.4)],"trim",0.10)
        s.B.poly(_a,_b,_t,0.34,[(0,2.63),(.5,2.4),(0,2.17),(-.5,2.4)],"accent",0.11)
    for seg in (((-W2,-D2),(-W2,D2)),((W2,D2),(W2,-D2))):
        for t in (0.2,0.5,0.8):
            s.win(seg,t,1.05,1.35,3.75,'gothic')  # pointed-arch side openings
    for i in range(5):  # five-step cornice, stepped bands around building
        s.band(-W2,W2,-D2,D2,3.85+i*0.09,3.94+i*0.09,mat='trim',off=0.05+i*0.04)
    # flush-sided front pediment: proud pediment panel + entablature,
    # five-step cornice repeated as its base moulding
    s.box(-W2,W2,D2-0.05,D2+0.20,4.02,4.32,mat='trim')
    s.B.g.triangle('trim',P(T(-W2+0.15,D2+0.07),EAVE),P(T(W2-0.15,D2+0.07),EAVE),P(T(0,D2+0.07),7.05))
    s.B.g.triangle('wall',P(T(-W2+0.55,D2+0.10),EAVE+0.28),P(T(W2-0.55,D2+0.10),EAVE+0.28),P(T(0,D2+0.10),6.78))
    s.box(-0.85,0.85,D2-3.4,D2-1.7,6.55,8.15,mat='wall')  # corbelled belfry through ridge
    for i in range(3):  # belfry corbelling steps
        s.band(-0.85,0.85,D2-3.4,D2-1.7,6.35+i*0.12,6.47+i*0.12,mat='trim',off=0.04+i*0.05)
    s.win(((-0.85,D2-1.7),(0.85,D2-1.7)),0.5,0.7,6.85,7.95)  # belfry openings
    s.win(((0.85,D2-3.4),(-0.85,D2-3.4)),0.5,0.7,6.85,7.95)
    s.pyramid(0,D2-2.55,1.05,1.05,8.15,9.0,mat='roof')
    s.steps(F,0.5,w=7.6,top=0.62,n=5)  # steps across front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 9.0m from documented storeys/form and footprint proportion; inference flagged in README.",photo_credit="NPS nomination not digitized; substitute source cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
