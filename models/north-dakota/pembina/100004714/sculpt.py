#!/usr/bin/env python3
"""Icelandic Evangelical Lutheran Church, 415 Beaupre St. (AKA Adelaide St.), Pembina.
Evidence: Icelandic Evangelical Lutheran Church, 415 Beaupre St, Pembina. Section 7 + Text photos (Photos PDF not digitized): approx 27x52ft overall incl. front narthex, nave, chancel, SW service addition; white lap siding, 12:12 grey asphalt gable roof, square bell tower over narthex with tiered steeple and onion dome (lukovitsa), paired entry doors with arched transom, three Gothic lancet nave windows north, chancel lancet, shed-roof service addition. Footprint 17.3x9.7m matches 52x27ft; front west.
Match: certain: score 39.5, 0.5m, dims = nomination 27x52ft. GERS 56ac817a-1a79-4e53-8b94-9e3794c76e1f v1, score 39.5, 0.5m from NRHP point, 144.0m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-97.24285615833332, 48.96199860833334), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='100004714'; NAME='Icelandic Evangelical Lutheran Church'; GERS='56ac817a-1a79-4e53-8b94-9e3794c76e1f'
ANG=0; EAVE=4.6; TOTAL=12.5
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.3, 0.36, 0.42, 1]; TEXTURE='clapboard'
ANCHOR=(-97.24285615833332,48.96199860833334)
FOOTPRINTS=[
 {"gersId": '56ac817a-1a79-4e53-8b94-9e3794c76e1f', "version": 1, "outline": [[-97.2429326, 48.9620408], [-97.2429323, 48.9620322], [-97.2429796, 48.9620315], [-97.2429773, 48.9619628], [-97.2429301, 48.9619635], [-97.2429298, 48.9619557], [-97.2427749, 48.9619579], [-97.2427756, 48.9619797], [-97.2427429, 48.9619801], [-97.2427442, 48.9620183], [-97.2427769, 48.9620178], [-97.2427777, 48.962043], [-97.2429326, 48.9620408]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d00000077082d358c4f58c076b52627247b484018e9ea338c4f58c0775902df237b484017e64efa8c4f58c0651c23d9237b4840e84aa9f08c4f58c0fbfbd698217b4840b2adb02a8c4f58c00d39b69e217b4840538e6e298c4f58c0b3d9475d217b48408af2bb9f894f58c07e50bc6f217b48401391aba2894f58c03c759b26227b484084358419894f58c08f73f629227b4840cc12f81e894f58c0a653686a237b48405a6e1fa8894f58c0be953666237b4840ae6c7aab894f58c0412c9b39247b484077082d358c4f58c076b52627247b4840',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-5.5,5.8,-4.6,4.6,0,4.6)
    s.roof_gable(-5.5,5.8,-4.6,4.6,4.6,8.6,axis="u",over=0.35)
    s.walls(5.8,8.3,-2.2,2.2,0,3.9)
    s.roof_gable(5.8,8.3,-2.2,2.2,3.9,6.6,axis="u",over=0.3)
    s.walls(-9,-5.5,-3.8,3.8,0,4.2)
    s.roof_gable(-9,-5.5,-3.8,3.8,4.2,6.8,axis="u",over=0.3)
    s.walls(-8.6,-5.9,-1.6,1.6,4.2,8.8)
    s.cyl(-7.25,0,1.25,8.8,10.0,mat="wall",seg=10)
    s.cone(-7.25,0,1.45,10.0,12.2,mat="roof",seg=10)
    s.walls(3.5,5.8,-4.6,-2.5,0,3.2)
    s.roof_shed_v(3.5,5.8,-4.6,-2.5,3.2,4.0)

def identity(s):
    s.win(((-9,3.8),(-9,-3.8)),0.5,1.9,0.3,3.2,"door")
    s.win(((-9,3.8),(-9,-3.8)),0.5,1.4,3.5,5.4,"gothic")
    row(s,((-5.5,4.6),(5.8,4.6)),[0.22,0.5,0.78],1.1,1.6,4.1,"gothic")
    row(s,((5.8,-4.6),(-5.5,-4.6)),[0.25,0.55,0.82],1.1,1.6,4.1,"gothic")
    s.win(((5.8,2.2),(8.3,2.2)),0.5,1.0,1.4,3.5,"gothic")
    s.win(((-8.6,-1.6),(-8.6,1.6)),0.5,0.9,6.2,8.2,"arch")

def finish(s):
    s.band(-8.6,-5.9,-1.6,1.6,8.45,8.85,mat="trim",off=0.1)
    s.cone(-7.25,0,0.16,12.2,12.9,mat="trim",seg=6)
    s.chimney(2.5,-1.5,7.2,9.2,0.55,mat="wall")
    s.steps(((-9,3.8),(-9,-3.8)),0.5,w=2.4,top=0.5,n=3)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 4.6m, ridge 8.6m, onion dome top 12.5m from photos.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
