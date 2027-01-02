#!/usr/bin/env python3
"""Bradley--Latimer Summer House (87001181), S side SR 1411 E of jct. with US 76, Wrightsville Beach.
Evidence: NPS PDFs not-digitized placeholders. NC HPO nomination extract (files.nc.gov NH0581): c.1855 two-story hipped-roof dwelling, three bays wide by two bays deep, broad one-story veranda encompassing entire structure, square porch posts and balustrades, plain corner boards, boxed eaves, 6/6 sash with simple surrounds, originally open central breezeway (enclosed c.1860-70 with French doors south, panel door+sidelights north). Colour inferred pale weatherboard; no photo viewed.
MATCH: Chosen candidate 0: score 34.0, dist 6.0 m, area 289.3 m2; next candidate 160 m away score 0. Footprint 20.5x14.1 m read as house+encompassing veranda; main block modelled inset.
Frame: u width 20.5m at 147.8deg, v depth 14.1m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87001181"; NAME='Bradley--Latimer Summer House'; GERS="0571f2db-1af0-48f1-9c33-dc73a0a4bda9"
ANG=147.8; EAVE=6.4; TOTAL=9.0; W=20.5; D=14.1
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.3, 0.34, 0.36, 1]; TEXTURE="weatherboard"
ANCHOR=(-77.830529075,34.21543735)
FOOTPRINTS=[{'gersId': '0571f2db-1af0-48f1-9c33-dc73a0a4bda9', 'version': 4, 'outline': [[-77.830664, 34.2154328], [-77.8304767, 34.2153344], [-77.8303941, 34.2154419], [-77.8305815, 34.2155403], [-77.830664, 34.2154328]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bb7d5699297553c02c3e4f4d931b4140c3a5be87267553c016dade13901b4140a6924b2d257553c01458a599931b414068ca4e3f287553c02abc15d3961b4140bb7d5699297553c02c3e4f4d931b4140",-77.830529075,34.21543735)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.6,7.6,-4.9,4.9,0,EAVE)  # main block inset from veranda footprint
    s.roof_hip(-7.6,7.6,-4.9,4.9,EAVE,TOTAL,4.2,over=0.35)
    s.box(-W2,W2,-D2,D2,3.05,3.3,mat='roof')  # veranda roof slab over full footprint
    s.box(-W2,W2,-D2,D2,0,0.35,mat='trim')  # veranda deck
    F=((-7.6,4.9),(7.6,4.9)); Bk=((7.6,-4.9),(-7.6,-4.9))
    Lf=((-7.6,-4.9),(-7.6,4.9)); Rt=((7.6,4.9),(7.6,-4.9))
    for t in (0.18,0.82):
        s.win(F,t,1.0,1.0,2.9); s.win(F,t,1.0,4.0,5.9)
        s.win(Bk,t,1.0,1.0,2.9); s.win(Bk,t,1.0,4.0,5.9)
    s.win(F,0.5,1.7,0.35,2.95,'door'); s.win(Bk,0.5,1.5,0.35,2.95,'door')  # enclosed breezeway ends
    for seg in (Lf,Rt):
        for t in (0.28,0.72):
            s.win(seg,t,1.0,1.0,2.9); s.win(seg,t,1.0,4.0,5.9)
    for u in (-9.9,-6.6,-3.3,0,3.3,6.6,9.9):
        s.column(u,D2-0.25,0.35,3.05,0.11); s.column(u,-D2+0.25,0.35,3.05,0.11)
    for v in (-4.7,0,4.7):
        s.column(-W2+0.25,v,0.35,3.05,0.11); s.column(W2-0.25,v,0.35,3.05,0.11)
    s.rail(((-W2+0.25,D2-0.25),(W2-0.25,D2-0.25)),0.35,1.15,n=17)
    s.rail(((-W2+0.25,-D2+0.25),(W2-0.25,-D2+0.25)),0.35,1.15,n=17)
    s.band(-7.6,7.6,-4.9,4.9,6.05,6.4,mat='trim',off=0.08)  # boxed eaves
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.0m from documented storeys/form and footprint proportion; inference flagged in README.",photo_credit="NPS nomination not digitized; substitute source cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
