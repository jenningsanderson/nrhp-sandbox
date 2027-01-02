#!/usr/bin/env python3
"""Boggan-Hammond House and Alexander Little Wing (72000923), 210 Wade St., Wadesboro.
Evidence: NPS cache-shared Text/Photos identical 22151-byte placeholders; substitute NC HPO nomination AN0001 Section 7 + Wadesboro Downtown district text read via web, no photos viewed. Two separated frame houses: Boggan-Hammond ca.1787 one-story Federal, 3 bays wide x 2 deep, steep wood-shingle gable, two exterior end brick chimneys (Flemish, fieldstone bases, shouldered), high brick foundation, beaded weatherboard/corner boards, boxed eaves molded cornice, centre 6-panel door, 9/9 sash, one-bay gable entry porch tapered posts; Alexander Little Wing ca.1839 two-story late Federal 3x2 bays, side-hall, gable roof, weatherboard, west exterior stuccoed brick chimney, east-bay door with 3-pane transom, 9/9 sash both levels, faces north on Wade St, Boggan later moved behind it with garden between. Single chosen footprint is complex/merged-looking; model places Little Wing as east 2-story volume and Boggan as west 1-story volume within footprint - arrangement inside footprint is inference, flagged.
MATCH: score 32.7 (<34) nearest 7.3m <=25m at 210 Wade St, margin 13.7 over next (19.0/21.0m/231.4m2 rotated, rejected as not Wade-aligned house pair), area 204.1m2 complex 19.6x12.9m footprint; identity_held assumptive road match and complex two-house footprint, second house may be partly outside/merged in footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 19.6m at -0.6deg, v depth 12.9m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72000923"; NAME='Boggan-Hammond House and Alexander Little Wing'; GERS="ca2979ce-b908-4f8e-989f-acbc15e935c5"
ANG=-0.6; EAVE=6.3; TOTAL=8.5; W=19.6; D=12.9
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.22, 0.24, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-80.08070312222223, 34.965248188888886)
FOOTPRINTS=[{'gersId': 'ca2979ce-b908-4f8e-989f-acbc15e935c5', 'version': 4, 'outline': [[-80.0806306, 34.9653097], [-80.0807716, 34.9653112], [-80.0807717, 34.965302], [-80.0808098, 34.9653024], [-80.0808108, 34.9652353], [-80.0807782, 34.965235], [-80.0807783, 34.9652262], [-80.0807686, 34.9652262], [-80.080769, 34.9651954], [-80.0806828, 34.9651946], [-80.0806825, 34.9652136], [-80.0806612, 34.9652135], [-80.0806611, 34.9652214], [-80.080631, 34.9652212], [-80.0806309, 34.9652297], [-80.0805957, 34.9652294], [-80.0805949, 34.9653002], [-80.0806275, 34.9653004], [-80.0806306, 34.9653097]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000a4833f0d290554c07b01ac448f7b4140851ca55c2b0554c0343b41518f7b41404f7c105d2b0554c0b76114048f7b4140900cdefc2b0554c00a606f078f7b414078ca0f012c0554c0ee388fd48c7b4140b4ce53782b0554c02ffa0ad28c7b41407f2ebf782b0554c0051f39888c7b4140cce20f502b0554c0051f39888c7b4140f661bd512b0554c0f49fda858b7b414062d630e8290554c04da3247f8b7b414002b7eee6290554c0c4d3861e8c7b41409703988d290554c02f14b01d8c7b4140cda32c8d290554c01d33f55f8c7b4140cd02ed0e290554c0f4b3475e8c7b414003a3810e290554c05f5095a58c7b4140b0ecdd7a280554c0a01111a38c7b41405cee8277280554c040e9faf48e7b414021ea3e00290554c06968a8f68e7b4140a4833f0d290554c07b01ac448f7b4140",-80.08070312222223,34.965248188888886)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def massing(s):
    s.walls(0.6,W2,-D2+0.6,D2,0,EAVE); s.roof_gable(0.6,W2,-D2+0.6,D2,EAVE,TOTAL,axis='u',over=0.35); s.walls(-W2,-0.8,-D2+0.4,D2-1.2,0,3.5); s.roof_gable(-W2,-0.8,-D2+0.4,D2-1.2,3.5,6.0,axis='u',over=0.35)
def openings(s):
    LF=((0.6,D2),(W2,D2)); BF=((-W2,D2-1.2),(-0.8,D2-1.2))
    for i in range(3):
        t=(i+0.5)/3; s.win(LF,t,1.05,3.85,5.75)
        if i!=2: s.win(LF,t,1.05,1.05,2.95)
        if i!=1: s.win(BF,t,1.05,1.0,2.9)
    s.win(LF,0.833,1.15,0.3,2.95,'door'); s.win(BF,0.5,1.15,0.3,2.9,'door')
    for seg in (((W2,-D2+0.6),(W2,D2)),((-W2,D2-1.2),(-W2,-D2+0.4))):
        s.win(seg,0.35,1.0,1.05,2.9); s.win(seg,0.65,1.0,3.85,5.7)
def refine(s):
    s.chimney(0.85,0,4.5,9.0,w=0.9); s.chimney(-W2+0.35,0.4,3.0,6.6,w=0.85); s.chimney(-1.05,0.4,3.0,6.6,w=0.85); s.band(0.6,W2,-D2+0.6,D2,6.02,6.3,mat='trim',off=0.09); s.band(-W2,-0.8,-D2+0.4,D2-1.2,3.24,3.5,mat='trim',off=0.09); s.box(-6.6,-3.4,D2-1.2,D2+0.2,2.85,3.08,mat='roof'); s.column(-6.4,D2,0.3,2.85,0.09); s.column(-3.6,D2,0.3,2.85,0.09)
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refine(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Little Wing eave 6.3m ridge 8.5m (2 stories); Boggan eave 3.5m ridge 6.0m in model; Overture height 4.07m is between the two and not used as total.',photo_credit="NRHP nomination substitute text (NC HPO/web; NPS PDF placeholder, no photos viewed)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
