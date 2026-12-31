#!/usr/bin/env python3
"""Jacobson House (100007931), 5645 North Campbell Ave., Tucson.
Evidence: Judith Chafee Jacobson House 1975-77 Modern Movement: rectangular E-W elongated geometric volumes, painted concrete slump block + exposed site-cast concrete beams, aluminum window walls/sliding glass/clerestory ribbons, south elevation 9ft, central living/weaving/reading volume 18ft4 south/16ft4 north, dining 12ft8/10ft4, entrance south, large north windows to Catalinas, courtyards outdoor rooms, garage west. NPS PDFs not digitized; City of Tucson nomination form Section 7 used.
MATCH: score 90.0 point-in-footprint, area 421.6m2, no near rival; stepped volumes shrunk centred. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 27m at 0deg, v depth 22m; openings on modelled walls, panelized walls/roofs.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100007931"; NAME='Jacobson House'; GERS="91f07a06-d6ba-49a1-9c65-d8b2663d6481"
ANG=0; EAVE=5.6; TOTAL=5.9; W=27; D=22
WALL=[0.90, 0.86, 0.79, 1]; ROOF=[0.83, 0.80, 0.74, 1]; ACCENT=[0.06, 0.09, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-110.93668937,32.30885265)
FOOTPRINTS=[
 {'gersId': '91f07a06-d6ba-49a1-9c65-d8b2663d6481', 'version': 2, 'outline': [[-110.9366924, 32.3088869], [-110.93666, 32.3089177], [-110.9367263, 32.3089475], [-110.9367566, 32.3089201], [-110.9367565, 32.308904], [-110.9367941, 32.3089039], [-110.936794, 32.3088503], [-110.9368265, 32.3088502], [-110.9368263, 32.3087168], [-110.9367606, 32.3087169], [-110.9367608, 32.3087711], [-110.9365178, 32.3087715], [-110.9365179, 32.308808], [-110.9365508, 32.308808], [-110.9365511, 32.3089102], [-110.936634, 32.3089101], [-110.9366412, 32.3088931], [-110.9366399, 32.3088577], [-110.9366913, 32.3088564], [-110.9366924, 32.3088869]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000140000005a1aaec4f2bb5bc0d7d41e9b892740402bdec83cf2bb5bc0e9537d9d8a27404066f3dd52f3bb5bc02a5778978b274040fa53f4d1f3bb5bc0dd499fb18a27404030f488d1f3bb5bc042cd902a8a2740407da53d6ff4bb5bc0ad0dba298a274040b345d26ef4bb5bc00eee186888274040ace122f7f4bb5bc0792e42678827404018224cf6f4bb5bc0e6dc3708842740409b4bbbe2f3bb5bc07b9c0e0984274040300b92e3f3bb5bc09839b8cf85274040cdc75ae8efbb5bc0eb3713d3852740409727c6e8efbb5bc0205f420587274040bb42c472f0bb5bc0205f4205872740401a620674f0bb5bc04e33935e8a2740409694bbcff1bb5bc0b973bc5d8a2740408485eeedf1bb5bc0e33a21cf892740403da87ae8f1bb5bc0134f2ca688274040a8fc10c0f2bb5bc08594449b882740405a1aaec4f2bb5bc0d7d41e9b89274040",-110.93668937,32.30885265)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def pwalls(s,u0,u1,v0,v1,h0,h1):
    nu=max(1,int(abs(u1-u0)/3.5)); nv=max(1,int(abs(v1-v0)/3.5))
    for i in range(nu):
        a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
        s.seg((a,v1),(b,v1),h0,h1); s.seg((b,v0),(a,v0),h0,h1)
    for i in range(nv):
        a=v0+(v1-v0)*i/nv; b=v0+(v1-v0)*(i+1)/nv
        s.seg((u1,a),(u1,b),h0,h1); s.seg((u0,b),(u0,a),h0,h1)
def flat(s,u0,u1,v0,v1,h):
    n=max(1,int(abs(u1-u0)/3.0))
    for i in range(n):
        a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
        s.box(a,b,v0,v1,h-0.18,h,mat='roof')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.5,shed_v_step=1.4)
    # Stage 5 fix: west garage distinct, courtyard/outdoor-room voids between
    # stepped volumes (paving + low slump-block walls), north glass hierarchy.
    pwalls(s,-13.5,-9.5,-7,5,0,2.9); flat(s,-13.5,-9.5,-7,5,3.05)     # west garage, low
    pwalls(s,-7.5,1.5,-9,9,0,5.6); flat(s,-7.5,1.5,-9,9,5.8)          # central tall volume
    pwalls(s,3.5,13.5,-7,9,0,3.9); flat(s,3.5,13.5,-7,9,4.05)         # dining/east volume
    # outdoor rooms: south court garage|central, north court central|east
    s.box(-9.5,-7.5,-9,1,0,0.18,mat='trim'); s.box(-9.5,-7.5,-9.2,-8.9,0,1.5,mat='wall')
    s.box(1.5,3.5,-1,9,0,0.18,mat='trim'); s.box(1.5,3.5,8.9,9.2,0,1.5,mat='wall')
    for v in (-7,-4.5,-2): s.box(-9.5,-7.5,v-0.09,v+0.09,2.55,2.72,mat='accent')  # court pergola beams
    for v in (1,3.5,6): s.box(1.5,3.5,v-0.09,v+0.09,3.15,3.32,mat='accent')
    # cast-concrete beam bands (documented heights step down east/west)
    s.band(-7.5,1.5,-9,9,5.22,5.62,mat='accent',off=0.1); s.band(3.5,13.5,-7,9,3.52,3.92,mat='accent',off=0.1)
    s.band(-13.5,-9.5,-7,5,2.52,2.92,mat='accent',off=0.1)
    # garage opening west + south, dark
    s.win(((-13.5,5),(-13.5,-7)),0.5,4.6,0.2,2.45)
    s.win(((-13.5,-7),(-9.5,-7)),0.5,2.6,0.2,2.45)
    # north glass hierarchy: tall window walls + clerestory ribbon above beam band line
    for t in (0.2,0.5,0.8): s.win(((-7.5,9),(1.5,9)),t,2.5,0.3,4.85)
    for t in (0.25,0.75): s.win(((3.5,9),(13.5,9)),t,3.6,0.3,3.2)
    for t in (0.28,0.72): s.win(((-7.5,9),(1.5,9)),t,3.4,4.95,5.45)
    # south entry (from south court) + smaller south openings
    s.win(((1.5,-9),(-7.5,-9)),0.78,1.5,0.2,2.6,'door')
    for t in (0.22,0.48): s.win(((1.5,-9),(-7.5,-9)),t,1.7,1.0,2.7)
    for t in (0.3,0.7): s.win(((13.5,-7),(3.5,-7)),t,1.9,0.9,3.0)
    for t in (0.3,0.7): s.win(((13.5,-7),(13.5,9)),t,1.7,1.0,2.8)
    s.win(((-7.5,-9),(-7.5,1)),0.5,3.2,0.3,2.7)  # sliding glass to south outdoor room
    s.win(((1.5,9),(1.5,-1)),0.5,3.2,0.3,3.1)     # sliding glass to north outdoor room
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 5.9m from nomination stories/dimensions and text proportion; Overture height 3.511103391647339 not used as sole source.",photo_credit="NRHP nomination / substitute evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
