#!/usr/bin/env python3
"""Walla Theater, 909 Central Ave, Walhalla.
Evidence: Walla Theater (1948), 909 Central Ave, Walhalla. Section 7 (Photos PDF not digitized; exterior photos in Text): one-story rectangular 40x120ft facing SE onto Central Ave, Moderne, flat composition roof, decorative pale pink-beige cast-stone facade with turquoise bottom row, centred entrance with lighted marquee, ticket booth right with curved block glass, display windows either side, clay-tile side walls. Overture footprint point-in but truncated diamond (256m2 vs 40x120ft); modelled within footprint width/depth, facade SE (-v), u NE along Central Ave.
Match: point-in-footprint (score 90) but footprint truncated vs nomination 40x120ft. GERS 0a720eb2-ce2d-4ffc-b8e5-3ecead3408cb v2, score 90.0, 0.0m from NRHP point, 256.1m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-97.9163297, 48.92432483333334), never the NRHP point. Frame u at 35deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='10000266'; NAME='Walla Theater'; GERS='0a720eb2-ce2d-4ffc-b8e5-3ecead3408cb'
ANG=35; EAVE=6.2; TOTAL=7.4
WALL=[0.82, 0.72, 0.62, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.14, 0.42, 0.46, 1]; TEXTURE='ashlar'
ANCHOR=(-97.9163297,48.92432483333334)
FOOTPRINTS=[
 {"gersId": '0a720eb2-ce2d-4ffc-b8e5-3ecead3408cb', "version": 2, "outline": [[-97.9162801, 48.9242794], [-97.9161665, 48.9243334], [-97.9162834, 48.9244395], [-97.9165096, 48.9243318], [-97.9164256, 48.9242557], [-97.916313, 48.9243092], [-97.9162801, 48.9242794]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000700000070de4955a47a58c0eaae91c94e76484036ccd078a27a58c0ddcc8d8e5076484088372163a47a58c0b7d0950854764840159ee117a87a58c08fd3218150764840e64d8fb7a67a58c02052c2024e76484094f947dfa47a58c02bb28cc34f76484070de4955a47a58c0eaae91c94e764840',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-6.2,6.2,-6,8.2,0,6.2)
    s.box(-6.2,6.2,-6,8.2,6.2,6.45,mat="roof")
    s.walls(-6.2,6.2,-6.6,-6,0,7.0)

def identity(s):
    s.win(((-6.2,-6.6),(6.2,-6.6)),0.5,2.4,0.3,3.6,"door")
    s.win(((-6.2,-6.6),(6.2,-6.6)),0.18,2.6,0.8,3.4)
    s.win(((-6.2,-6.6),(6.2,-6.6)),0.82,2.6,0.8,3.4)
    s.win(((-6.2,-6.6),(6.2,-6.6)),0.66,1.2,0.8,2.8)
    row(s,((-6.2,-6.6),(6.2,-6.6)),[0.18,0.5,0.82],1.4,4.6,6.2)

def finish(s):
    s.box(-3.4,3.4,-8.3,-6.5,3.9,4.35,mat="accent")
    s.box(-3.4,3.4,-8.35,-8.1,4.35,5.5,mat="trim")
    s.band(-6.2,6.2,-6.6,-6,6.55,7.0,mat="trim",off=0.1)
    s.band(-6.2,6.2,-6.6,-6,0.15,0.75,mat="accent",off=0.06)
    for u in (-6.2,-2.1,2.1,6.2): s.box(u-0.3,u+0.3,-6.85,-6.45,0,7.0,mat="trim")

def refine(s):
    # Deeper marquee + blade sign, curved-glass ticket booth, rear/side openings
    s.box(-4.3,4.3,-9.7,-6.45,3.75,4.25,mat="accent")
    s.box(-4.3,4.3,-9.85,-9.55,4.25,5.85,mat="trim")
    s.box(-4.0,4.0,-9.92,-9.8,4.55,5.55,mat="accent")
    s.box(-0.38,0.38,-9.75,-8.75,5.85,7.35,mat="trim")
    s.box(-0.44,0.44,-9.55,-8.95,6.1,7.1,mat="accent")
    s.cyl(3.35,-7.15,0.92,0,3.35,mat="accent",seg=12)
    s.cone(3.35,-7.15,1.08,3.35,3.75,mat="trim",seg=12)
    for u in (-5.2,-1.75,1.75,5.2): s.box(u-0.26,u+0.26,-6.9,-6.5,0,7.0,mat="trim")
    s.band(-6.2,6.2,-6.6,-6,0.1,0.95,mat="accent",off=0.12)
    row(s,((6.2,8.2),(-6.2,8.2)),[0.2,0.42,0.64,0.86],1.3,1.6,4.6)
    s.win(((6.2,8.2),(-6.2,8.2)),0.53,1.7,0.25,3.5,"door")
    for seg in (((6.2,-6),(6.2,8.2)),((-6.2,8.2),(-6.2,-6))):
        row(s,seg,[0.3,0.55,0.8],1.25,2.0,5.0)
    s.band(-6.2,6.2,-6,8.2,6.0,6.35,mat="trim",off=0.12)

def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m one tall story, facade parapet 7.4m; Overture height 4.12m is a mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
