#!/usr/bin/env python3
"""Minden Inn (1594 Esmeralda Ave., Minden).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
1912-16 Minden Inn 3-story beige brick N/E/W red rear, stylized quoins ornate bracketed cornice N/W, plate glass 1st 1/1 sash upper wood surrounds brick lug sills, wooden cornice between 1st/2nd, recessed central entry N, Minden Inn sign NW corner (Photo 1).
MATCH: score 37.7 at 2.3m margin 19.6. Chosen GERS 171eec1e-323c-4c6d-8c6c-33ef1dc729b0 v2, 679.8 m2,
dist 2.3 m, score 37.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 2.3m'].
Anchor = footprint ring vertex-mean (-119.7635487, 38.95298795), never NRHP point.
Frame u at -24 deg (footprint long axis), front -v. Heights eave 10.2 /
total 10.8 m from text/photos/Overture height 8.382186889648438.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled."""
import math, sys
from pathlib import Path
REF="86002262"; NAME="Minden Inn"; GERS="171eec1e-323c-4c6d-8c6c-33ef1dc729b0"
ANG=-24; EAVE=10.2; TOTAL=10.8
WALL=[0.8, 0.66, 0.5, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.60,0.32,0.24,1]; TEXTURE="brick"
ANCHOR=(-119.7635487, 38.95298795)
FOOTPRINTS=[
 {'gersId': '171eec1e-323c-4c6d-8c6c-33ef1dc729b0', 'version': 2, 'outline': [[-119.7637529, 38.9529386], [-119.7634605, 38.9528364], [-119.7633445, 38.9530373], [-119.7636369, 38.9531395], [-119.7637529, 38.9529386]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000069eed753e1f05dc04b0c5de4f97943406bd26d89dcf05dc01d380c8bf679434037c5e3a2daf05dc01faf5120fd79434034e14d6ddff05dc04d83a279007a434069eed753e1f05dc04b0c5de4f9794340",-119.7635487,38.95298795)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage5: street-facade hierarchy. Plan 25.6x22.4 m retained vs footprint.
    s.box(-13.07,13.07,-11.47,11.47,0,0.35,mat='trim')
    s.walls(-12.82,12.82,-11.22,11.22,0.35,10.20)  # beige brick N/E/W
    s.seg((-12.82,11.22),(12.82,11.22),0.35,10.20,'accent',off=0.03)  # red rear elevation
    s.box(-12.82,12.82,-11.22,11.22,10.20,10.65,mat='roof')
    for t in [0.16,0.36,0.64,0.84]: s.win(((12.82,-11.22),(-12.82,-11.22)),t,3.4,0.55,3.25,'rect')  # plate glass
    s.box(-1.55,1.55,-11.85,-11.22,0.35,3.45,mat='trim')  # recessed-entry surround
    s.win(((12.82,-11.85),(-12.82,-11.85)),0.5,1.9,0.35,3.20,'door')
    s.band(-12.82,12.82,-11.22,11.22,3.45,3.85,mat='accent',off=0.14)  # wooden cornice 1st/2nd
    for h0,h1 in [(4.25,6.15),(7.35,9.25)]:
        for t in [0.1,0.26,0.42,0.58,0.74,0.9]: s.win(((12.82,-11.22),(-12.82,-11.22)),t,1.15,h0,h1,'rect')
        for t in [0.18,0.5,0.82]:
            s.win(((-12.82,-11.22),(-12.82,11.22)),t,1.1,h0,h1,'rect')
            s.win(((12.82,11.22),(12.82,-11.22)),t,1.1,h0,h1,'rect')
    for t in [0.25,0.75]: s.win(((-12.82,11.35),(12.82,11.35)),t,1.1,4.25,6.15,'rect')  # rear reduced
    s.band(-12.82,12.82,-11.22,11.22,9.70,10.20,mat='trim',off=0.16)  # bracketed cornice
    s.brackets(((-12.82,-11.60),(12.82,-11.60)),9.70,n=14)
    s.brackets(((-13.20,-11.22),(-13.20,11.22)),9.70,n=12)
    for cx,cy in [(-12.82,-11.22),(12.82,-11.22)]:  # stylized quoins
        for i in range(8): s.box(cx-0.38,cx+0.38,cy-0.38,cy+0.38,0.6+i*1.18,1.15+i*1.18,mat='trim')
    s.box(-13.55,-12.95,-11.55,-11.15,4.2,9.6,mat='accent')  # vertical Minden Inn sign blade, NW corner
    s.box(-13.62,-12.88,-11.62,-11.08,9.6,10.05,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.2/total 10.8 m from Section 7/photos; Overture height 8.382186889648438. Match: score 37.7 at 2.3m margin 19.6",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
