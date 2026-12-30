#!/usr/bin/env python3
"""Richland County Courthouse, Off ND 13, Wahpeton.
Evidence: Richland County Courthouse (1912), 418 2nd Ave N, Wahpeton. Section 7 + Photos 1-3: Bedford limestone over rusticated Kettle River sandstone basement, paired fluted Corinthian columns supporting entablature/pediment on south front facade, tall octagonal limestone tower with windows on eight sides, metal dome with bull's-eye windows, belvedere/ball finial, stone cornices/crenelated parapets, three-pane rectangular windows. NRHP GIS point offset ~225m north among houses (rejected by size); chosen Overture footprint at courthouse address, 39x34m, height 10.5m.
Match: reassignment: NRHP point offset ~225m, house candidates rejected; footprint at 418 2nd Ave N converges size/height. GERS db121935-38f7-4c25-8322-1577daa88bf0 v2, score 0.0, 222.5m from NRHP point, 940.2m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-96.60618308, 46.265460843999996), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='80002926'; NAME='Richland County Courthouse'; GERS='db121935-38f7-4c25-8322-1577daa88bf0'
ANG=0; EAVE=12.5; TOTAL=24.0
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.36, 0.38, 0.4, 1]; ACCENT=[0.2, 0.24, 0.3, 1]; TEXTURE='ashlar'
ANCHOR=(-96.60618308,46.265460843999996)
FOOTPRINTS=[
 {"gersId": 'db121935-38f7-4c25-8322-1577daa88bf0', "version": 2, "outline": [[-96.6059477, 46.265501], [-96.6059619, 46.2655011], [-96.6059615, 46.2655588], [-96.6060527, 46.2655591], [-96.6060522, 46.265626], [-96.606137, 46.2656263], [-96.6061374, 46.2655723], [-96.6062565, 46.2655728], [-96.6062566, 46.2655599], [-96.6064206, 46.2655606], [-96.6064211, 46.2655028], [-96.6064366, 46.2655029], [-96.606437, 46.2654527], [-96.6064375, 46.2654025], [-96.6064219, 46.2654024], [-96.6064223, 46.2653465], [-96.6062583, 46.2653458], [-96.6062585, 46.2653287], [-96.6061988, 46.2653285], [-96.6061392, 46.2653283], [-96.6061391, 46.2653454], [-96.6059632, 46.2653447], [-96.6059628, 46.2654006], [-96.6059485, 46.2654006], [-96.6059481, 46.2654508], [-96.6059477, 46.265501]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001a00000088a5dcd8c72658c01407d0effb214740cfc76b14c82658c0a9c6a6f0fb214740a648be12c82658c01f95acd4fd214740c3894391c92658c0ddd330d7fd214740ceaa2a8fc92658c0d07b63080022474051f9d7f2ca2658c08fbae70a002247407a7885f4ca2658c09c9ceb45fe214740321f10e8cc2658c0845a1d4afe214740fc7e7be8cc2658c084d0e6ddfd214740ba275998cf2658c0960dc6e3fd214740ae06729acf2658c08b7fe9fefb2147403c0675dbcf2658c0203fc0fffb214740668522ddcf2658c04491a45afa2147405a643bdfcf2658c069e388b5f82147400105cd9dcf2658c0d423b2b4f82147402b847a9fcf2658c0d5cdc5dff62147406ddb9cefcc2658c0c390e6d9f6214740029b73f0cc2658c05898744af6214740f7370df6cb2658c02f19c748f6214740b63412fcca2658c0059a1947f6214740ebd4a6fbca2658c070928bd6f621474017a5df19c82658c05e55acd0f6214740ed253218c82658c05dab98a5f8214740dba337dcc72658c05dab98a5f8214740b2248adac72658c03959b44afa21474088a5dcd8c72658c01407d0effb214740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-18,18,-15,15,0,12.5)
    s.box(-18,18,-15,15,12.5,12.8,mat="roof")
    s.walls(-7,7,-17,-15,0,13.2)
    s.roof_gable(-7,7,-17,-15,13.2,16.0,axis="v",over=0.3)
    s.cyl(0,0,4.7,12.8,19.4,mat="wall",seg=8)
    s.cone(0,0,5.25,19.4,22.75,mat="trim",seg=8)

def identity(s):
    for seg in [((-18,-15),(18,-15)),((18,15),(-18,15))]:
        row(s,seg,[0.09,0.2,0.31,0.69,0.8,0.91],1.5,1.8,4.8)
        row(s,seg,[0.09,0.2,0.31,0.69,0.8,0.91],1.5,5.8,8.8)
        row(s,seg,[0.09,0.2,0.31,0.69,0.8,0.91],1.4,9.6,11.8)
    s.win(((-7,-17),(7,-17)),0.5,2.6,0.4,5.0,"door")
    row(s,((-7,-17),(7,-17)),[0.2,0.5,0.8],1.5,6.2,9.6)
    for seg in [((18,-15),(18,15)),((-18,15),(-18,-15))]:
        row(s,seg,[0.2,0.4,0.6,0.8],1.5,5.8,8.8)
        row(s,seg,[0.2,0.4,0.6,0.8],1.5,1.8,4.8)

def finish(s):
    s.band(-18,18,-15,15,11.9,12.55,mat="trim",off=0.16)
    s.band(-18,18,-15,15,5.1,5.45,mat="trim",off=0.1)
    for u in (-5.4,-1.8,1.8,5.4): s.column(u,-17.7,0.6,13.0,0.42)
    s.cyl(0,0,1.05,22.75,23.55,mat="trim",seg=8)
    s.cone(0,0,0.42,23.55,24.0,mat="trim",seg=8)
    s.steps(((-7,-17),(7,-17)),0.5,w=5.0,top=0.7,n=4)
    for u in (-16,-11,-6,6,11,16): s.box(u-0.4,u+0.4,-15.35,-14.9,12.5,13.3,mat="wall")

def refine(s):
    # Taller octagonal tower/dome, paired Corinthian portico, crenelated parapet, hip roof
    s.roof_hip(-18,18,-15,15,12.75,14.35,8.5,over=0.25)
    s.cyl(0,0,5.05,12.75,13.35,mat="trim",seg=8)
    s.cyl(0,0,4.95,18.9,19.45,mat="trim",seg=8)
    for seg in (((-3.35,-3.35),(3.35,-3.35)),((3.35,3.35),(-3.35,3.35)),((3.35,-3.35),(3.35,3.35)),((-3.35,3.35),(-3.35,-3.35))):
        s.win(seg,0.5,1.15,15.2,18.3)
        s.win(seg,0.5,0.95,19.75,21.15,"disc")
    for u in (-6.1,-4.7,-1.9,-0.55,0.55,1.9,4.7,6.1):
        s.column(u,-17.85,0.55,12.65,0.34)
        s.box(u-0.42,u+0.42,-18.25,-17.45,12.15,12.75,mat="trim")
        s.box(u-0.42,u+0.42,-18.25,-17.45,0.25,0.85,mat="trim")
    s.box(-7.3,7.3,-18.35,-16.9,12.65,13.45,mat="trim")
    s.pyramid(0,-17.6,7.3,0.85,13.45,15.65,mat="trim")
    s.brackets(((-7,-18.3),(7,-18.3)),12.65,n=15)
    for u in range(-17,18,3):
        s.box(u-0.55,u+0.55,-15.35,-14.75,12.75,13.55,mat="wall")
        s.box(u-0.55,u+0.55,14.75,15.35,12.75,13.55,mat="wall")
    for v in range(-13,14,3):
        s.box(-18.35,-17.75,v-0.55,v+0.55,12.75,13.55,mat="wall")
        s.box(17.75,18.35,v-0.55,v+0.55,12.75,13.55,mat="wall")
    s.band(-18,18,-15,15,0.12,1.25,mat="accent",off=0.12)

def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/parapet 12.5m, dome top 24m from Photos; Overture height 10.55m corroborates eave.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
