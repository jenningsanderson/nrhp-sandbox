#!/usr/bin/env python3
"""Pembina County Courthouse, Off ND 5, Cavalier.
Evidence: Pembina County Courthouse (1912), Cavalier. Section 7 + Photos: Buechner & Orth, yellow Hebron brick, Bedford limestone basement/frieze/cornices, no central dome (statuary over front entrance), hooded limestone door surround, front facade north with pedimented central bay, regular rectangular windows, flat/hipped roof behind parapet, sheriff residence/jail SE excluded (separate footprint). Footprint named exact with central north projection.
Match: certain: point-in, Overture name Pembina County Courthouse, score 115. GERS 77bd2a51-8ba7-49c7-8d9d-7862f5f38c48 v2, score 115.0, 0.0m from NRHP point, 664.3m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-97.62555627272727, 48.791313800000005), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='80002923'; NAME='Pembina County Courthouse'; GERS='77bd2a51-8ba7-49c7-8d9d-7862f5f38c48'
ANG=0; EAVE=11.0; TOTAL=15.5
WALL=[0.82, 0.7, 0.52, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.2, 0.24, 0.3, 1]; TEXTURE='brick'
ANCHOR=(-97.62555627272727,48.791313800000005)
FOOTPRINTS=[
 {"gersId": '77bd2a51-8ba7-49c7-8d9d-7862f5f38c48', "version": 2, "outline": [[-97.6253553, 48.7912262], [-97.6253556, 48.7912692], [-97.6253238, 48.7912693], [-97.6253244, 48.7913516], [-97.6253563, 48.7913515], [-97.6253567, 48.7914043], [-97.6254885, 48.7914038], [-97.6254886, 48.7914263], [-97.6255567, 48.7914261], [-97.6256248, 48.7914258], [-97.6256247, 48.7914033], [-97.6257589, 48.7914029], [-97.6257585, 48.7913501], [-97.6257918, 48.79135], [-97.6257911, 48.7912677], [-97.6257579, 48.7912678], [-97.6257575, 48.7912248], [-97.6255967, 48.7912253], [-97.6255966, 48.7912105], [-97.6255533, 48.7912107], [-97.6255101, 48.7912108], [-97.6255102, 48.7912256], [-97.6253553, 48.7912262]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001700000056783cd2056858c0825e6ee646654840b6977ed3056858c0822a244f48654840459a1d4e056858c017eafa4f4865484003d9a150056858c092d15c024b6548403f366ed6056858c0fd1186014b65484068b51bd8056858c0f73471bc4c6548408be1ea00086858c00e773fb84c65484055415601086858c0ded8fd744d654840cc12f81e096858c0b55950734d65484042e4993c0a6858c0f61acc704d65484078842e3c0a6858c026b90db44c65484094ab0e6f0c6858c0d3bab2b04c6548406b2c616d0c6858c0da97c7f54a654840b8c60cf90c6858c045d8f0f44a6548402f281df60c6858c0c9f08e4248654840aceddc6a0c6858c05eb0654348654840836e2f690c6858c05fe4afda4665484013bfbdc6096858c047a2e1de46654840485f52c6096858c03be0ba6246654840ea59b510096858c0655f68644665484055b4835b086858c0fa1e3f65466548401f14ef5b086858c005e165e14665484056783cd2056858c0825e6ee646654840',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-15,15,-10,10,0,11)
    s.box(-15,15,-10,10,11,11.3,mat="roof")
    s.walls(-5,5,10,12.4,0,11.8)
    s.roof_gable(-5,5,10,12.4,11.8,14.2,axis="v",over=0.3)
    s.walls(-17,-15,-5,4,0,9.5)
    s.walls(15,17,-5,4,0,9.5)

def identity(s):
    for seg in [((-15,10),(15,10)),((15,-10),(-15,-10))]:
        row(s,seg,[0.1,0.22,0.34,0.66,0.78,0.9],1.4,1.6,4.2)
        row(s,seg,[0.1,0.22,0.34,0.66,0.78,0.9],1.4,5.2,7.8)
        row(s,seg,[0.1,0.22,0.34,0.66,0.78,0.9],1.4,8.6,10.4)
    s.win(((-5,12.4),(5,12.4)),0.5,2.4,0.4,4.4,"door")
    row(s,((-5,12.4),(5,12.4)),[0.2,0.5,0.8],1.4,5.6,8.6)
    row(s,((-5,12.4),(5,12.4)),[0.2,0.5,0.8],1.2,9.2,11.0)
    for seg in [((15,-10),(15,10)),((-15,10),(-15,-10))]:
        row(s,seg,[0.25,0.5,0.75],1.4,5.2,7.8)
        row(s,seg,[0.25,0.5,0.75],1.4,8.6,10.4)

def finish(s):
    s.band(-15,15,-10,10,10.55,11.05,mat="trim",off=0.14)
    s.band(-15,15,-10,10,4.6,4.9,mat="trim",off=0.08)
    for u in (-3.6,-1.2,1.2,3.6): s.column(u,12.9,0.5,11.6,0.32)
    s.box(-0.5,0.5,11.8,12.6,14.2,15.5,mat="trim")
    s.steps(((-5,12.4),(5,12.4)),0.5,w=4.0,top=0.6,n=4)
    s.chimney(11,-6,11.3,15.0,1.0,mat="wall")

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/parapet 11m 3 stories over basement, pediment 15.5m from photo; Overture height 8.99m mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
