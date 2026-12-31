#!/usr/bin/env python3
"""St. Alban's Episcopal Church, Jct. of Hammond and Eastern Aves., SW corner, Lidgerwood.
Evidence: St. Alban's Episcopal Church, Hammond & Eastern, Lidgerwood. Section 7 + Photos 1-3: one-story fieldstone Late Gothic Revival, steep gable nave, side porch west end of south side, prominent entry tower with steep hipped wood-shingle roof/crenellations, wood-shingle gable ends, pointed-arch windows with stone voussoirs, stepped buttresses, rose window back of nave. Overture footprint merged with hall (606m2) south of offset NRHP point; church modelled west portion, hall east excluded.
Match: assumptive nearest 21.9m merged footprint; church west portion. GERS 9e3b2c29-2393-4313-9e6c-99563eed4180 v2, score 18.1, 21.9m from NRHP point, 606.3m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-97.14560697857142, 46.07525312142857), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='92001607'; NAME="St. Alban's Episcopal Church"; GERS='9e3b2c29-2393-4313-9e6c-99563eed4180'
ANG=0; EAVE=5.6; TOTAL=12.5
WALL=[0.54, 0.48, 0.42, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.24, 0.32, 0.4, 1]; TEXTURE='stone'
ANCHOR=(-97.14560697857142,46.07525312142857)
FOOTPRINTS=[
 {"gersId": '9e3b2c29-2393-4313-9e6c-99563eed4180', "version": 2, "outline": [[-97.1454742, 46.0752411], [-97.1454739, 46.0752788], [-97.1455197, 46.075279], [-97.1455193, 46.0753227], [-97.1455728, 46.075323], [-97.1455725, 46.0753491], [-97.1458269, 46.0753503], [-97.1458293, 46.075102], [-97.1455186, 46.0751006], [-97.1455175, 46.0752225], [-97.1457542, 46.0752236], [-97.1457539, 46.0752551], [-97.1455824, 46.0752543], [-97.1455825, 46.0752416], [-97.1454742, 46.0752411]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f0000005ada04734f4958c054e81780a1094740fbbac2714f4958c0830a58bca20947401e1bdc31504958c0ad8905bea2094740f59b2e30504958c0be929a2ca4094740facb9310514958c07cd11e2fa40947409bac510f514958c03a24100aa50947402298593a554958c0341f2114a50947401c936a44554958c09eee3cf19c0947406cfd3e2d504958c07a747ee59c094740b9dfa128504958c031b610e4a00947404c906c09544958c096f14aeda0094740ed702a08544958c0b9ad88f5a1094740e2b7d738514958c012b1d2eea1094740ad174339514958c03ca64984a10947405ada04734f4958c054e81780a1094740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-16,2,-6,4,0,5.6)
    s.roof_gable(-16,2,-6,4,5.6,9.8,axis="u",over=0.35)
    s.walls(-16,-11,-10,-6,0,4.6)
    s.roof_gable(-16,-11,-10,-6,4.6,7.4,axis="v",over=0.3)
    s.walls(-17.2,-13,-6,-1,0,10.5)
    s.pyramid(-15.1,-3.5,2.6,3.0,10.5,12.5)

def identity(s):
    row(s,((-16,-6),(2,-6)),[0.3,0.52,0.74,0.92],1.3,1.9,5.0,"gothic")
    row(s,((2,4),(-16,4)),[0.18,0.42,0.66,0.88],1.3,1.9,5.0,"gothic")
    s.win(((-17.2,-6),(-17.2,-1)),0.5,1.7,0.3,3.4,"door")
    s.win(((-17.2,-6),(-17.2,-1)),0.5,1.2,6.4,9.6,"gothic")
    s.win(((-16,-10),(-11,-10)),0.5,1.4,1.6,4.0,"gothic")
    s.win(((2,-6),(2,4)),0.5,1.7,5.8,8.2,"disc")

def finish(s):
    s.band(-17.2,-13,-6,-1,10.1,10.55,mat="trim",off=0.12)
    for u in (-12,-7,-2):
        s.box(u-0.4,u+0.4,-6.6,-5.9,0,4.4,mat="wall")
        s.box(u-0.4,u+0.4,3.9,4.6,0,4.4,mat="wall")
    s.chimney(-4,0,8.8,11.0,0.7,mat="wall")
    s.steps(((-17.2,-6),(-17.2,-1)),0.5,w=2.0,top=0.5,n=3)

def refine(s):
    # Tower crenellations, buttress caps, rose window, voussoirs (merged hall trap unchanged)
    for u in (-17.0,-15.85,-14.7,-13.35):
        s.box(u-0.34,u+0.34,-6.32,-5.85,10.45,11.25,mat="wall")
        s.box(u-0.34,u+0.34,-1.15,-0.68,10.45,11.25,mat="wall")
    for v in (-5.2,-3.9,-2.6,-1.5):
        s.box(-17.52,-17.05,v-0.34,v+0.34,10.45,11.25,mat="wall")
        s.box(-13.25,-12.78,v-0.34,v+0.34,10.45,11.25,mat="wall")
    s.band(-17.2,-13,-6,-1,9.75,10.2,mat="trim",off=0.16)
    s.win(((2.15,-6),(2.15,4)),0.5,2.15,5.55,8.45,"disc")
    for u in (-12,-7,-2):
        s.box(u-0.52,u+0.52,-6.7,-5.85,4.05,4.75,mat="trim")
        s.box(u-0.52,u+0.52,3.85,4.7,4.05,4.75,mat="trim")
        s.box(u-0.85,u+0.85,-6.28,-6.02,4.85,5.3,mat="trim")
        s.box(u-0.85,u+0.85,4.02,4.28,4.85,5.3,mat="trim")
    s.band(-16,2,-6,4,0.1,0.8,mat="trim",off=0.11)
    s.win(((-16,-10),(-11,-10)),0.5,1.5,0.3,3.3,"door")

def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 5.6m, ridge 9.8m, tower 12.5m from Photos; Overture height complex mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
