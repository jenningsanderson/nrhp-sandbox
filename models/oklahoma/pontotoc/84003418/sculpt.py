#!/usr/bin/env python3
"""Pontotoc County Courthouse (84003418), 12th and Broadway, Ada.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok3-0). Four-story faced-stone-block courthouse, projecting cornice + balustraded parapet concealing attic fourth story, rusticated ground floor with false relieving arches over windows, Corinthian pilasters separating second/third floor bays, flat roof. Photo 1 viewed (front facing NW).
MATCH: Chosen fb2781f7 score62.7 dist2.3m area683.2m2 name-sim 1.00 'Pontotoc County Courthouse', margin 39.6; 31.6x22.0m rectangle. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u -15.8..15.8m at 0deg, v -11.0..11.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003418"; NAME="Pontotoc County Courthouse"; GERS="fb2781f7-6291-46eb-96ae-023b93e72756"
ANG=0; EAVE=13.5; TOTAL=15.0; U0=-15.8; U1=15.8; V0=-11.0; V1=11.0
WALL=[0.72, 0.66, 0.56, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.84, 0.8, 0.7, 1]; TEXTURE="stone"
ANCHOR=(-96.67946253,34.77263093)
FOOTPRINTS=[
 {'gersId': 'fb2781f7-6291-46eb-96ae-023b93e72756', 'version': 2, 'outline': [[-96.6792922, 34.7727307], [-96.6796348, 34.7727284], [-96.6796329, 34.7725312], [-96.6792902, 34.7725334], [-96.6792922, 34.7727307]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000063dbfd85792b58c0be8eeed6e86241404ecef5227f2b58c05f58a3c3e862414048b2fd1a7f2b58c0e091674de2624140925f9a7d792b58c0aa08dc5fe262414063dbfd85792b58c0be8eeed6e8624140",-96.67946253,34.77263093)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,TOTAL-0.7,mat='wall'); s.band(U0,U1,V0,V1,TOTAL-0.7,TOTAL,mat='trim',off=0.12)
    # Stage 2: openings/features
    F=((U0,V0),(U1,V0))
    for t in (0.08,0.22,0.36,0.64,0.78,0.92): s.win(F,t,1.7,0.8,3.2,'arch')
    s.win(F,0.5,2.2,0.2,3.5,'door')
    for h0,h1 in ((4.6,7.4),(8.4,11.2)):
        for t in (0.08,0.22,0.36,0.5,0.64,0.78,0.92): s.win(F,t,1.6,h0,h1)
    for seg in (((U0,V1),(U0,V0)),((U1,V0),(U1,V1)),((U1,V1),(U0,V1))):
        for t in (0.15,0.35,0.55,0.75,0.92):
            s.win(seg,t,1.4,0.8,3.2,'arch')
            for h0,h1 in ((4.6,7.4),(8.4,11.2)): s.win(seg,t,1.4,h0,h1)
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,0,3.7,mat='trim',off=0.07); s.band(U0,U1,V0,V1,12.6,13.5,mat='trim',off=0.18)
    for u in (-13.5,-9,-4.5,0,4.5,9,13.5): s.box(u-0.4,u+0.4,V0-0.22,V0,4.2,12.4,mat='trim')
    s.rail(((U0,V0-0.1),(U1,V0-0.1)),14.3,15.0,n=21); s.steps(F,0.5,w=3.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.5m/total 15.0m from nomination stories + photo proportion; Overture height noted in README, not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
