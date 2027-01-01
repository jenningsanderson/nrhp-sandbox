#!/usr/bin/env python3
"""Park, David, House (88000566), 1501 Birchmont Dr., Bemidji.
Evidence: 1936 two-story flat-roofed white poured-concrete Streamline Moderne house, humpbacked L plan with concave curved SE entrance, semicircular one-story wing whose roof is a balcony, rear garage/wing, grouped 2-over-2 windows in horizontal bands/striations, crenated parapet, two half-round fluted entrance columns with fan-shaped false balcony, black railings/grillwork, glass-block transom, tall narrow window above entry.
MATCH: GERS 789df23f-4521-46cf-941f-223110f20945 v2 score 54.4 dist 2.8m area 279.1m2 margin 30.0; anchor=footprint ring vertex-mean, never NRHP point. Held: awaiting judge; curved plan approximated from footprint prism.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="88000566"; NAME="Park, David, House"; GERS="789df23f-4521-46cf-941f-223110f20945"
ANG=0; EAVE=6.3; TOTAL=6.9
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.55, 0.54, 0.5, 1]; ACCENT=[0.12, 0.12, 0.13, 1]; TEXTURE="concrete"
ANCHOR=(-94.87586577,47.48325954)
FOOTPRINTS=[{'gersId': '789df23f-4521-46cf-941f-223110f20945', 'version': 2, 'outline': [[-94.8758464, 47.4831754], [-94.8758411, 47.4831867], [-94.8758393, 47.4832675], [-94.8758327, 47.4832744], [-94.8758238, 47.4832772], [-94.8757302, 47.483277], [-94.8757341, 47.4833708], [-94.8758367, 47.4833719], [-94.8758382, 47.4833931], [-94.8759831, 47.4833912], [-94.875986, 47.4833176], [-94.8759282, 47.4833165], [-94.8759216, 47.4831953], [-94.8759159, 47.4831792], [-94.8759064, 47.4831726], [-94.8758914, 47.483168], [-94.8758725, 47.4831677], [-94.8758562, 47.4831696], [-94.8758464, 47.4831754]]}]
PTS_UV=[(1.46, -9.3), (1.86, -8.05), (1.99, 0.88), (2.49, 1.64), (3.16, 1.95), (10.2, 1.93), (9.91, 12.3), (2.19, 12.42), (2.07, 14.76), (-8.83, 14.55), (-9.05, 6.42), (-4.7, 6.3), (-4.2, -7.1), (-3.77, -8.88), (-3.06, -9.61), (-1.93, -10.12), (-0.51, -10.15), (0.72, -9.94)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001300000070140fde0db857c0a99d06b1d8bd4740883fd4c70db857c05b2ed10fd9bd47404c8347c00db857c01edc9db5dbbd47401dd198a40db857c03c7f7fefdbbd4740be83447f0db857c08473fc06dcbd4740a747aef60bb857c05af44e05dcbd47407ddf09070cb857c0b2eb2818dfbd4740bdc85fb50db857c017276321dfbd47409a65aabb0db857c058ce39d3dfbd474051966b1b10b857c04c9649c3dfbd47403f70952710b857c065cae259ddbd47403a2927350fb857c0008fa850ddbd47400a7778190fb857c05b8af557d9bd4740f82290010fb857c0c10de7d0d8bd4740db96b7d90eb857c062a98999d8bd47404076cd9a0eb857c0a33cf372d8bd4740cfbd874b0eb857c0e5fd6e70d8bd4740edbf29070eb857c0f0355f80d8bd474070140fde0db857c0a99d06b1d8bd4740",-94.87586577,47.48325954)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.prism(PTS_UV,0,EAVE,mat='wall',cap='roof')
    s.box(-8.8,-4.2,6.4,14.6,0,3.1,mat='wall'); s.box(-8.95,-4.05,6.25,14.75,3.1,3.35,mat='roof')
    # Stage 2: openings/features
    Sf=((-4.2,-7.1),(2.0,0.9)); E=((10.2,1.9),(9.9,12.3)); N=((9.9,12.3),(2.2,12.4)); W=((-9,6.4),(-4.2,-7.1))
    s.win(Sf,.72,1.15,.25,2.75,'door'); s.win(Sf,.72,.75,3.9,6.0)
    for t in (.12,.3,.48):
        s.win(Sf,t,1.5,1.05,2.65); s.win(Sf,t,1.5,3.95,5.55)
    for t in (.2,.45,.7,.9):
        s.win(E,t,1.35,1.05,2.65); s.win(E,t,1.35,3.95,5.55)
    for t in (.3,.7): s.win(N,t,1.3,1.1,2.6); s.win(N,t,1.3,4.0,5.5)
    for t in (.25,.55,.85): s.win(W,t,1.2,1.1,2.6); s.win(W,t,1.2,4.0,5.5)
    # Stage 3: materials/refinement
    for h in (2.85,3.75,5.75): s.band(-9,10.2,-10.2,14.8,h,h+.16,mat='trim',off=.05)
    for u in range(-8,11,2): s.box(u,u+.55,-10.25,-9.95,EAVE,EAVE+.42,mat='trim')
    s.cyl(-1.9,-8.6,2.15,0,3.15,mat='wall'); s.cyl(-1.9,-8.6,2.3,3.15,3.38,mat='roof')
    s.rail(((-3.8,-9.6),(0,-9.6)),3.38,4.25,n=8)
    for u,v in ((0.4,-0.4),(1.9,1.1)): s.column(u,v,0,3.35,.24)
    s.box(-.1,2.3,-1.0,1.5,3.3,3.55,mat='trim')
    s.rail(((-.1,-1.0),(2.3,-1.0)),3.55,4.4,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.3m/total 6.9m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF / substitute evidence noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
