#!/usr/bin/env python3
"""Vikur Lutheran Church at Mountain, 290 Main Ave., Mountain.
Evidence: Vikur Lutheran Church at Mountain, 290 Main Ave. Section 7 + Text photos (Photos PDF not digitized): approx 28x70ft, white lap siding, concrete basement (1947 relocation), centred narthex with paired doors, Gothic transom + roundel, flanking roundels, tiered bell tower/steeple with louvers and roundel, Gothic lancet nave windows with stained glass, steep gable roof. Overture footprint merged 1552m2 (church + hall east); church modelled at west portion near NRHP point, hall excluded. Front west.
Match: assumptive nearest 13.7m (score 26.3) merged footprint; church west portion. GERS bf09cd4f-b9f9-44a9-a76c-11ef83a31042 v2, score 26.3, 13.7m from NRHP point, 1552.0m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-97.86659973333333, 48.685797666666666), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='13000862'; NAME='Vikur Lutheran Church at Mountain'; GERS='bf09cd4f-b9f9-44a9-a76c-11ef83a31042'
ANG=0; EAVE=5.2; TOTAL=17.0
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.24, 0.3, 0.38, 1]; TEXTURE='clapboard'
ANCHOR=(-97.86659973333333,48.685797666666666)
FOOTPRINTS=[
 {"gersId": 'bf09cd4f-b9f9-44a9-a76c-11ef83a31042', "version": 2, "outline": [[-97.8664979, 48.6858892], [-97.8670371, 48.6858888], [-97.8670366, 48.6856365], [-97.8662642, 48.6856372], [-97.8662647, 48.6858672], [-97.8664979, 48.6858671], [-97.8664979, 48.6858892]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000005fa39bb3747758c0fd56a137cb574840cc3a2d897d7758c0aa584634cb574840d85b14877d7758c0d238d4efc2574840852c66df707758c0e475b3f5c2574840790b7fe1707758c015b3147fca5748405fa39bb3747758c081f33d7eca5748405fa39bb3747758c0fd56a137cb574840',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-30,-11,-4.4,4.4,0,5.2)
    s.roof_gable(-30,-11,-4.4,4.4,5.2,9.8,axis="u",over=0.35)
    s.walls(-32,-29,-3.2,3.2,0,4.8)
    s.roof_gable(-32,-29,-3.2,3.2,4.8,7.6,axis="u",over=0.3)
    s.walls(-31.6,-29.2,-1.7,1.7,4.8,11.5)
    s.cone(-30.4,0,2.0,11.5,16.6,mat="roof",seg=8)

def identity(s):
    s.win(((-32,3.2),(-32,-3.2)),0.5,1.9,0.3,3.3,"door")
    s.win(((-32,3.2),(-32,-3.2)),0.5,1.3,5.2,7.0,"disc")
    row(s,((-30,4.4),(-11,4.4)),[0.18,0.38,0.58,0.78,0.93],1.2,1.8,4.7,"gothic")
    row(s,((-11,-4.4),(-30,-4.4)),[0.15,0.35,0.55,0.75,0.92],1.2,1.8,4.7,"gothic")
    s.win(((-31.6,-1.7),(-31.6,1.7)),0.5,1.1,8.6,11.0,"gothic")

def finish(s):
    s.band(-31.6,-29.2,-1.7,1.7,11.15,11.55,mat="trim",off=0.1)
    s.band(-31.6,-29.2,-1.7,1.7,7.3,7.65,mat="trim",off=0.08)
    s.cone(-30.4,0,0.16,16.6,17.3,mat="trim",seg=6)
    s.steps(((-32,3.2),(-32,-3.2)),0.5,w=2.4,top=0.7,n=4)

def refine(s):
    # Tiered tower/steeple, roundels, paired doors, concrete basement (hall trap unchanged)
    s.band(-30,-11,-4.4,4.4,0.1,1.05,mat="trim",off=0.12)
    s.band(-32,-29,-3.2,3.2,0.1,1.05,mat="trim",off=0.12)
    s.box(-32.15,-31.85,-1.15,-0.08,0.25,3.35,mat="accent")
    s.box(-32.15,-31.85,0.08,1.15,0.25,3.35,mat="accent")
    s.win(((-32,3.2),(-32,-3.2)),0.5,1.5,3.55,4.75,"gothic")
    for v in (-2.35,2.35): s.win(((-32,v-0.55),(-32,v+0.55)),0.5,0.95,4.55,5.5,"disc")
    for h0,h1,w in ((7.55,8.5,1.95),(9.35,10.3,1.75),(10.95,11.5,2.0)):
        s.band(-31.6,-29.2,-1.7,1.7,h0,h1,mat="accent",off=0.07)
    s.win(((-31.6,1.7),(-29.2,1.7)),0.5,1.05,8.6,11.0,"gothic")
    s.win(((-29.2,-1.7),(-31.6,-1.7)),0.5,1.05,8.6,11.0,"gothic")
    s.cone(-30.4,0,1.55,12.6,16.9,mat="roof",seg=8)
    s.box(-30.52,-30.28,-0.09,0.09,16.75,17.55,mat="trim")
    s.box(-30.75,-30.05,-0.09,0.09,17.15,17.32,mat="trim")
    for u in (-25.5,-20.5,-15.5):
        s.box(u-0.34,u+0.34,-5.05,-4.35,0,3.9,mat="wall")
        s.box(u-0.34,u+0.34,4.35,5.05,0,3.9,mat="wall")

def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 5.2m, ridge 9.8m, steeple 17m from photos; Overture height is complex mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
