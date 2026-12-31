#!/usr/bin/env python3
"""First State Bank of Buxton (78001995), 423 Broadway St., Buxton.
Evidence read/viewed 2026-12-30: 1-story granite bank 26x46ft, flat roof, 3-bay east facade, corbeled granite cornice, round arches over door + two windows, stained-glass BANK lunette, glass-block infill, four small north windows, blank south/rear, tall brick chimney rear. Photo viewed (facade E + N). Footprint 671m2 is merged block; modelled bank-sized portion at east edge.
Match: merged/oversize footprint; portion modelled, held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='78001995'; NAME='First State Bank of Buxton'; GERS='27b878da-f068-4caa-9ea7-c637fb2bf1ea'
ANG=0; EAVE=4.6; TOTAL=5.3
WALL=[0.62, 0.58, 0.54, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.3, 0.42, 0.48, 1]; TEXTURE='ashlar'
ANCHOR=(-97.0981009, 47.6026798)
FOOTPRINTS=[
 {"gersId": '27b878da-f068-4caa-9ea7-c637fb2bf1ea', "version": 2, "outline": [[-97.098146, 47.6026575], [-97.0981339, 47.6025934], [-97.0978145, 47.6026207], [-97.0978488, 47.6028035], [-97.0983422, 47.6027614], [-97.0983199, 47.6026426], [-97.098146, 47.6026575]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000ed0e2906484658c0359886e123cd474040c868d3474658c08ae4d0c721cd4740c6a4bf97424658c04232d3ac22cd4740fbfc9c27434658c0093543aa28cd47404534153d4b4658c045251a4927cd4740f2c28cdf4a4658c09516896423cd4740ed0e2906484658c0359886e123cd4740',-97.0981009,47.6026798)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.58),X(0.94),Y(0.30),Y(0.70),0,4.6)
    s.box(X(0.58),X(0.94),Y(0.30),Y(0.70),4.6,5.3,mat='roof')

def identity(s):
    s.win(((X(0.94),Y(0.30)),(X(0.94),Y(0.70))),0.167,1.3,0.9,3.9,"arch")
    s.win(((X(0.94),Y(0.30)),(X(0.94),Y(0.70))),0.500,1.3,0.9,3.9,"arch")
    s.win(((X(0.94),Y(0.30)),(X(0.94),Y(0.70))),0.820,1.3,0.15,3.10,"door")
    s.win(((X(0.58),Y(0.70)),(X(0.94),Y(0.70))),0.125,0.7,2.4,3.6,"rect")
    s.win(((X(0.58),Y(0.70)),(X(0.94),Y(0.70))),0.375,0.7,2.4,3.6,"rect")
    s.win(((X(0.58),Y(0.70)),(X(0.94),Y(0.70))),0.625,0.7,2.4,3.6,"rect")
    s.win(((X(0.58),Y(0.70)),(X(0.94),Y(0.70))),0.875,0.7,2.4,3.6,"rect")

def finish(s):
    s.band(X(0.58),X(0.94),Y(0.30),Y(0.70),4.35,4.85,mat='trim',off=0.10)
    s.chimney(X(0.62),Y(0.50),4.6,7.2,0.8)
    s.steps(((X(0.94),Y(0.30)),(X(0.94),Y(0.70))),0.82,w=1.8,top=0.5,n=3)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    for f in (0.20,0.50,0.80): s.box(X(0.930),X(0.955),Y(0.30+f*0.40)-0.28,Y(0.30+f*0.40)+0.28,0.5,4.6,mat='trim')  # granite facade piers (3-bay)
    s.win(((X(0.94),Y(0.30)),(X(0.94),Y(0.70))),0.5,1.9,1.0,4.3,'arch')  # central arch enlarged
    s.win(((X(0.94),Y(0.30)),(X(0.94),Y(0.70))),0.5,1.3,3.55,4.45,'disc')  # BANK lunette
    s.brackets(((X(0.96),Y(0.30)),(X(0.96),Y(0.70))),4.45,n=8)  # corbelled cornice
    s.band(X(0.58),X(0.94),Y(0.30),Y(0.70),4.55,5.05,mat='trim',off=0.16)
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m, total 5.3m from Section 7/photo proportions; Overture height 4.497549057006836.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
