#!/usr/bin/env python3
"""Public Market (85000541), 93 Washington St. Dover.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Morrill Block/Public Market: 4.5-story brick, steeply pitched gable roof parallel Washington St (facade SSE), west side extended north by lower 4.5-story gable ell, east side attached row; 4 tall chimneys front/rear slopes against side walls twin-corbelled tops; granite lintels/corner piers, brick dentil friezes double on facade; facade 4 bays above first story, west side 6 bays, ell 3 bays; 1927 storefront central splayed entry plate glass copper-framed, tin/copper shed over granite lintel; 6/1 sash.
MATCH: REJECTED top ddebc0f7 Washington Street Mills 6122m2 211m (named mills). Chosen 409a2066 dist15m area212m2 9.9m front x21.5m deep, floors=4 matching 4.5-story block; assumptive (<=25m, Washington St row). da96659a 300m2 floors4 adjacent row building rejected as neighbour.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 77.9deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='85000541'; NAME='Public Market'; GERS='409a2066-c27d-46a7-9279-e69fffb7dff3'
ANG=77.9; EAVE=13.2; TOTAL=16.8
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.7, 0.68, 0.64, 1]; TEXTURE='brick'
ANCHOR=(-70.874848, 43.19524326)
FOOTPRINTS=[
 {'gersId': '409a2066-c27d-46a7-9279-e69fffb7dff3', 'version': 1, 'outline': [[-70.8749396, 43.1953004], [-70.8749482, 43.1952715], [-70.8749655, 43.1952126], [-70.8747063, 43.195172], [-70.8746804, 43.1952598], [-70.8749396, 43.1953004]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000060000006cfea902ffb751c0a7727f9aff9845406c2cbc26ffb751c0a12b11a8fe98454036e84b6fffb751c03162fab9fc984540bb062230fbb751c0268c6665fb984540f11c80c3fab751c09c9ceb45fe9845406cfea902ffb751c0a7727f9aff984540',-70.874848,43.19524326)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5,5,-1.5,8.6,0,13.2); s.roof_gable(-5,5,-1.5,8.6,13.2,16.8,axis='u',over=0.35)
    s.walls(-5,1.2,-12.6,-1.5,0,12.0); s.roof_gable(-5,1.2,-12.6,-1.5,12.0,14.8,axis='v',over=0.3)
    F=((-5,8.6),(5,8.6)); Lf=((-5,-12.6),(-5,8.6))
    for t in (0.16,0.39,0.61,0.84):
     for h0 in (4.3,7.3,10.3): s.win(F,t,1.05,h0,h0+2.15)
    s.win(F,0.5,1.7,0.1,3.5,'door')
    for t in (0.2,0.8): s.win(F,t,2.3,0.55,3.3)
    for t in (0.08,0.24,0.4,0.56,0.72,0.88):
     for h0 in (4.3,7.3,10.3): s.win(Lf,t,1.0,h0,h0+2.05)
    s.win(Lf,0.5,0.95,13.9,15.3)
    for t in (0.3,0.7): s.win(((-5,-12.6),(1.2,-12.6)),t,0.95,4.2,6.2); s.win(((-5,-12.6),(1.2,-12.6)),t,0.95,7.4,9.4)
    s.band(-5,5,-1.5,8.6,12.55,13.2,mat='accent',off=0.13); s.band(-5,5,-1.5,8.6,3.55,4.05,mat='accent',off=0.1)
    s.box(-4.8,4.8,8.6,9.25,3.75,3.95,mat='accent')
    for uu in (-4.35,4.35):
     for vv in (0.6,6.6): s.chimney(uu,vv,14.2,17.6,0.95,mat='wall')
    s.chimney(0.5,-11.8,13.2,15.7,0.8,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.2m/total 16.8m from nomination dimensions/form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
