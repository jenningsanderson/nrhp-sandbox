#!/usr/bin/env python3
"""Loa Tithing Office (100 West and Center St., Loa).
Evidence: Loa Tithing Office (1897), 100 West & Center, Loa. Section 7 + Photos pp.1,3 viewed. One-story brick rectangular temple-form Greek Revival, volcanic rock foundation, gable roof boxed cornice returns, gable end to street (west), centered door hip-roof porch slender piers jigsaw decoration diagonal balusters, 2 windows south, door+window north with gable porch, single east gable window, raised brick arches, 2/2 sash, transoms, brick chimney.
MATCH: Top candidate point-in score 114.3, name 'Loa Tithing Ofice' sim 0.97, 70m2 12.6x5.9m E-W temple form. Decisive margin.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="85000687"; NAME='Loa Tithing Office'; GERS="1a48605c-23ac-423b-890a-f1165ee7c6ae"
ANG=0; EAVE=4.0; TOTAL=6.6
WALL=[0.68, 0.42, 0.32, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-111.64465888888888, 38.40188691111111)
FOOTPRINTS=[
 {'gersId': '1a48605c-23ac-423b-890a-f1165ee7c6ae', 'version': 4, 'outline': [[-111.6446804, 38.4018631], [-111.6445588, 38.4018644], [-111.6445597, 38.4019168], [-111.6446828, 38.4019154], [-111.6446827, 38.4019108], [-111.6447027, 38.4019106], [-111.644702, 38.4018689], [-111.6446805, 38.4018691], [-111.6446804, 38.4018631]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d297947142e95bc00efc03407033434056968d7340e95bc09db6eb4a7033434074f4537740e95bc043db7b0272334340cc92a57b42e95bc01f61bdf67133434002333a7b42e95bc061f426d07133434025091dcf42e95bc0377579ce713343409c6a2dcc42e95bc0c663ab70703343409df7ff7142e95bc0f0e2587270334340d297947142e95bc00efc034070334340",-111.64465888888888,38.40188691111111)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(U0,U1,V0,V1,0,0.7,mat='accent')
    s.walls(U0+2.2,U1,V0,V1,0.7,4.0)
    s.roof_gable(U0+2.2,U1,V0,V1,4.0,6.6,axis='u',over=0.5)
    # STAGE2
    s.roof_hip(U0,U0+2.6,V0+0.4,V1-0.4,3.1,3.9,0.9,over=0.3)
    for v in (V0+0.7,V1-0.7): s.column(U0+0.35,v,0.7,3.1,0.11)
    s.box(U0,U0+2.6,V0+0.4,V1-0.4,0.45,0.72,mat='trim')
    W((U0+2.2,V0),(U0+2.2,V1),[0.5],1.1,0.7,3.1,'door')
    W((U0+2.2,V0),(U1,V0),[0.35,0.75],0.9,1.4,3.4)
    W((U0+2.2,V1),(U1,V1),[0.3],0.9,1.4,3.4); W((U0+2.2,V1),(U1,V1),[0.72],1.0,0.7,3.0,'door')
    W((U1,V0),(U1,V1),[0.5],0.9,1.4,3.4)
    # STAGE3
    s.rail(((U0+0.35,V0+0.7),(U0+0.35,V1-0.7)),0.72,1.65,n=9)
    s.steps(((U0,V0),(U0,V1)),0.5,w=1.5,top=0.72,n=4)
    s.brackets(((U0+0.2,V0+0.4),(U0+0.2,V1-0.4)),3.05,n=7)
    s.chimney(CU+2.5,CV,5.6,7.2,0.65,mat='accent')
    s.band(U0+2.2,U1,V0,V1,3.7,4.0,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.0/ridge 6.6m photo; Overture 3.34m approx. eave undershoot.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
