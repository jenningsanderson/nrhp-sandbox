#!/usr/bin/env python3
"""Grace Episcopal Church, 152 Ramsey St. W., Pembina.
Evidence: Grace Episcopal Church, 152 Ramsey St W, Pembina. Section 7 + Photos 1-3: one-story brick Gothic Revival, asymmetrical plan, bell-tower entrance with spire, steep gable nave, offset chancel, lancet stained windows, 1937 frame rear addition. Town grid rotated; u NE along nave, front NW. Overture footprint point-in but merged with hall/additions (480m2); church nave+tower modelled in north strip of uv outline, south hall excluded.
Match: point-in merged footprint (score 90); principal church in north strip. GERS 4a317b2f-c00c-4d9f-b5f4-9e812a6b824c v2, score 90.0, 0.0m from NRHP point, 480.1m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-97.2461537625, 48.965943525), never the NRHP point. Frame u at -30deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='94001075'; NAME='Grace Episcopal Church'; GERS='4a317b2f-c00c-4d9f-b5f4-9e812a6b824c'
ANG=-30; EAVE=5.4; TOTAL=15.0
WALL=[0.62, 0.44, 0.36, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.24, 0.32, 0.4, 1]; TEXTURE='brick'
ANCHOR=(-97.2461537625,48.965943525)
FOOTPRINTS=[
 {"gersId": '4a317b2f-c00c-4d9f-b5f4-9e812a6b824c', "version": 2, "outline": [[-97.2458922, 48.9659361], [-97.2460359, 48.9659902], [-97.2460638, 48.9659582], [-97.2463316, 48.9660588], [-97.246379, 48.9660044], [-97.2462197, 48.9659445], [-97.24628, 48.9658754], [-97.2460279, 48.9657806], [-97.2458922, 48.9659361]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000db55a3b2bc4f58c04dc34bcba37b484015095c0dbf4f58c0d5a01e91a57b4840b06e6182bf4f58c0ca26af84a47b48402b7e9de5c34f58c0aa0194d0a77b4840f5da6cacc44f58c064e53c08a67b484061c84510c24f58c023a0c211a47b48402b6a300dc34f58c066811bcea17b4840d419ceebbe4f58c03e0edeb29e7b4840db55a3b2bc4f58c04dc34bcba37b4840',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-16,3,-2.3,4.5,0,5.4)
    s.roof_gable(-16,3,-2.3,4.5,5.4,9.6,axis="u",over=0.35)
    s.walls(3,7,-1,3.5,0,4.8)
    s.roof_gable(3,7,-1,3.5,4.8,8.0,axis="u",over=0.3)
    s.walls(-17.5,-13.5,0.5,4.5,0,9.5)
    s.cone(-15.5,2.5,2.6,9.5,14.6,mat="roof",seg=8)

def identity(s):
    row(s,((-16,4.5),(3,4.5)),[0.2,0.42,0.64,0.86],1.3,1.8,4.9,"gothic")
    row(s,((3,-2.3),(-16,-2.3)),[0.18,0.4,0.62,0.84],1.3,1.8,4.9,"gothic")
    s.win(((-17.5,4.5),(-13.5,4.5)),0.5,1.7,0.3,3.4,"door")
    s.win(((-17.5,4.5),(-13.5,4.5)),0.5,1.2,6.0,8.8,"gothic")
    s.win(((7,-1),(7,3.5)),0.5,1.8,1.8,6.4,"gothic")

def finish(s):
    s.band(-17.5,-13.5,0.5,4.5,9.1,9.55,mat="trim",off=0.12)
    s.cone(-15.5,2.5,0.16,14.6,15.3,mat="trim",seg=6)
    for u in (-11,-6,-1):
        s.box(u-0.38,u+0.38,4.1,4.8,0,4.0,mat="wall")
    s.steps(((-17.5,4.5),(-13.5,4.5)),0.5,w=2.0,top=0.45,n=3)

def refine(s):
    # Tower/spire tiers, buttresses, rear addition, lancet trim (merged hall trap unchanged)
    s.band(-17.5,-13.5,0.5,4.5,5.15,5.6,mat="trim",off=0.13)
    s.win(((-17.5,0.5),(-13.5,0.5)),0.5,1.15,6.0,8.8,"gothic")
    s.win(((-13.5,0.5),(-13.5,4.5)),0.5,1.15,6.0,8.8,"gothic")
    s.cone(-15.5,2.5,2.05,11.35,14.85,mat="roof",seg=8)
    s.band(-16,3,-2.3,4.5,0.1,0.8,mat="trim",off=0.11)
    for u in (-11,-6,-1):
        s.box(u-0.5,u+0.5,4.05,4.85,3.7,4.35,mat="trim")
        s.box(u-0.38,u+0.38,-2.95,-2.25,0,4.0,mat="wall")
        s.box(u-0.5,u+0.5,-3.05,-2.2,3.7,4.35,mat="trim")
        s.box(u-0.82,u+0.82,4.52,4.78,4.72,5.15,mat="trim")
    s.walls(7,10.5,-0.6,3.1,0,3.9)
    s.roof_gable(7,10.5,-0.6,3.1,3.9,5.9,axis="u",over=0.25)
    row(s,((7,-0.6),(10.5,-0.6)),[0.3,0.7],1.0,1.4,3.2)
    s.win(((10.5,-0.6),(10.5,3.1)),0.5,1.1,1.4,3.2)

def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 5.4m, ridge 9.6m, spire 15m from Photos; Overture height 4.75m mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
