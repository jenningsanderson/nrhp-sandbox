#!/usr/bin/env python3
"""Union County Jail (85002088), Blue Ridge Rd., Blairsville.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ga14). 1934 two-story rock/stone jail, raised mortar on front facade, one-story porch across front on square tapered wood columns set on square rock piers, hipped asphalt-shingle roof with vented (wide) eaves, three entrances with original/screen doors to side rooms and central hall, first-floor 6/6 windows, barred second-floor windows, one-story frame wing added to rear, sloping lot with unfinished basement at rear (Photos 1-3 viewed: front, side/rear frame wing with exterior stair, rear).
MATCH: score 90.0 point-in-footprint, margin 73.7; 23.6x23.7m outline (500.8m2) is far larger than the historic stone block + frame wing in 1984 photos — merged/enlarged rear footprint (later city-hall era), flagged identity_held for footprint, not identity. Front porch strip in outline matches documented porch. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 24.4deg from east, v 90deg CCW; dimensions in metres from footprint outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="85002088"; NAME='Union County Jail'; GERS="d2e99f6c-a2a5-4a53-8e13-3085aa11ba5d"
ANG=24.4; EAVE=6.4; TOTAL=8.4
WALL=[0.55, 0.5, 0.44, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.15, 0.17, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-83.9597168,34.87584655)
FOOTPRINTS=[
 {'gersId': 'd2e99f6c-a2a5-4a53-8e13-3085aa11ba5d', 'version': 1, 'outline': [[-83.9596004, 34.8758747], [-83.9596923, 34.8760068], [-83.959909, 34.8759213], [-83.9598141, 34.8757621], [-83.9597676, 34.8757799], [-83.9597459, 34.8757511], [-83.9595881, 34.8758103], [-83.959617, 34.8758662], [-83.9596004, 34.8758747]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000a0cecb176afd54c068f283a91c70414046ae40996bfd54c06c89a6fd20704140b58828266ffd54c056af6c301e704140576f1e986dfd54c0c449f5f818704140ab7015d56cfd54c0407f468e19704140163e117a6cfd54c0d0f7ae9c187041405fc834e469fd54c0feff498d1a704140e1eb6b5d6afd54c0fd5536621c704140a0cecb176afd54c068f283a91c704140",-83.9597168,34.87584655)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: stone main block, rear frame wing (footprint-full-width, see README), front porch roof
    s.walls(-8.0,9.2,-4.8,6.2,0,6.4); s.roof_hip(-8.0,9.2,-4.8,6.2,6.4,8.4,inset=4.0,over=0.75)
    # Stage 5 fix: narrower offset rear frame wing (Photos 2-3); footprint under-filled, flagged
    s.walls(-11.0,0.5,6.2,14.6,0,3.6,mat='trim'); s.roof_gable(-11.0,0.5,6.2,14.6,3.6,5.3,axis='u',over=0.4)
    s.roof_shed_v(-6.8,9.2,-8.5,-4.8,3.05,3.75,over=0.3)
    s.box(-6.8,9.2,-8.5,-4.8,0,0.32,mat='wall')  # porch deck
    F=((9.2,-4.8),(-8.0,-4.8))
    for t in (0.18,0.5,0.82): s.win(F,t,1.25,0.35,2.85,'door')  # three entrances
    for t in (0.34,0.66): s.win(F,t,1.05,1.0,2.8)
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(F,t,0.95,4.15,5.85)  # barred cell windows
    W=((-8.0,-4.8),(-8.0,6.2)); E=((9.2,6.2),(9.2,-4.8))
    for seg in (W,E):
        for t in (0.3,0.7): s.win(seg,t,1.0,1.0,2.8); s.win(seg,t,0.9,4.15,5.85)
    Bk=((-11.0,14.6),(0.5,14.6)); WW=((-11.0,6.2),(-11.0,14.6)); EE=((0.5,14.6),(0.5,6.2))
    for t in (0.2,0.5,0.8): s.win(Bk,t,1.0,1.0,2.8)  # rear wing windows, narrower wing
    for seg in (WW,EE):
        for t in (0.35,0.7): s.win(seg,t,1.0,1.0,2.8)
    for u in (-6.2,-2.2,1.8,5.8,8.8):
        s.box(u-0.34,u+0.34,-8.55,-7.87,0,0.95,mat='wall')  # square rock piers
        s.box(u-0.17,u+0.17,-8.38,-8.04,0.95,3.08,mat='trim')  # square tapered columns (taper not modelled)
    s.band(-8.0,9.2,-4.8,6.2,6.08,6.4,mat='accent',off=0.08)  # vented eave band
    s.chimney(0.6,4.6,7.2,9.3,0.95)
    s.steps(F,0.5,w=2.4,top=0.32,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
