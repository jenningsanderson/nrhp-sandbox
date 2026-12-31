#!/usr/bin/env python3
"""Voorhees Chapel, Jamestown College campus, Jamestown.
Evidence: Voorhees Chapel and Music Department, Jamestown College. Section 7 + Photos 1-3: cruciform auditorium/main block 81.5x43.5ft, raised basement, transept projecting NE, music wing SW, bell tower on SE elevation of wing, parapet gable roofs, dark red common-bond brick, segmental pointed stained-glass windows, compound concrete entrance arch with recessed porch, 5-stage buttresses with finials flanking entrance, wing 6/6 windows and pediment dormers with quatrefoil. Footprint named Voorhees Chapel, diagonal campus axis; u toward SE facade.
Match: certain: point-in-footprint, Overture name Voorhees Chapel, cruciform plan matches. GERS f4abebe3-f248-4af5-bf7d-e0e6afe8207e v1, score 115.0, 0.0m from NRHP point, 651.2m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-98.69977411666666, 46.914483383333334), never the NRHP point. Frame u at -41deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='77001030'; NAME='Voorhees Chapel'; GERS='f4abebe3-f248-4af5-bf7d-e0e6afe8207e'
ANG=-41; EAVE=8.5; TOTAL=17.0
WALL=[0.45, 0.26, 0.2, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE='brick'
ANCHOR=(-98.69977411666666,46.914483383333334)
FOOTPRINTS=[
 {"gersId": 'f4abebe3-f248-4af5-bf7d-e0e6afe8207e', "version": 1, "outline": [[-98.6996234, 46.9143395], [-98.6994988, 46.9144369], [-98.6996741, 46.9145415], [-98.6996485, 46.9145615], [-98.6997335, 46.9146122], [-98.699763, 46.9145891], [-98.6998194, 46.9146227], [-98.7000659, 46.9144299], [-98.6999617, 46.9143677], [-98.6998704, 46.9144392], [-98.6998326, 46.9144167], [-98.6997981, 46.9144437], [-98.6996234, 46.9143395]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d0000000ba139a1c6ac58c072f8a41309754740d7659d96c4ac58c0b8e0b1440c754740ed56e075c7ac58c0daaa24b20f754740828c800ac7ac58c02157ea5910754740999a046fc8ac58c0e5c2370312754740dbfcbfeac8ac58c098e3704111754740ce064fd7c9ac58c0f1564c5b12754740de6234e1cdac58c0067ef9090c754740f77c282cccac58c0660234000a7547400fdc37adcaac58c01717fd570c7547402d6bac0ecaac58c047b53e9b0b7547406353f87dc9ac58c041c4bc7d0c7547400ba139a1c6ac58c072f8a41309754740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(2,19,-4.5,9.5,0,8.5)
    s.roof_gable(2,19,-4.5,9.5,8.5,13.0,axis="u",over=0.35)
    s.walls(6,13,9.5,12.8,0,7.5)
    s.roof_gable(6,13,9.5,12.8,7.5,10.5,axis="v",over=0.3)
    s.walls(-13,2,-14,9.5,0,7.0)
    s.roof_gable(-13,2,-14,9.5,7.0,10.5,axis="u",over=0.35)
    s.walls(-3,2,-19,-14,0,13.5)
    s.pyramid(-0.5,-16.5,3.0,3.0,13.5,17.0)

def identity(s):
    s.win(((19,-4.5),(19,9.5)),0.5,3.4,2.2,7.8,"gothic")
    s.win(((19,-4.5),(19,9.5)),0.5,2.2,0.3,2.6,"door")
    row(s,((2,-4.5),(19,-4.5)),[0.2,0.4,0.6,0.8],1.5,2.4,6.8,"gothic")
    row(s,((19,9.5),(2,9.5)),[0.2,0.4,0.6,0.8],1.5,2.4,6.8,"gothic")
    row(s,((-13,-14),(2,-14)),[0.2,0.4,0.6,0.85],1.2,1.8,4.2)
    row(s,((-13,-14),(2,-14)),[0.2,0.4,0.6,0.85],1.2,4.8,6.6)
    row(s,((-13,9.5),(2,9.5)),[0.25,0.5,0.75],1.2,1.8,4.2)
    s.win(((2,-19),(2,-14)),0.5,1.4,8.5,12.2,"gothic")
    s.win(((-3,-19),(2,-19)),0.5,1.6,0.3,3.0,"door")

def finish(s):
    for v in (-4.2,9.2):
        s.box(18.6,19.5,v-0.45,v+0.45,0,9.2,mat="wall")
        s.cone(19.05,v,0.5,9.2,10.4,mat="trim",seg=8)
    s.band(2,19,-4.5,9.5,8.15,8.55,mat="trim",off=0.1)
    s.band(-3,2,-19,-14,13.1,13.55,mat="trim",off=0.1)
    for u in (-9,-5,-1): s.dormer(u,-13.2,face="S",h_base=7.4,w=1.1,h=1.3,depth=1.4)
    s.steps(((19,-4.5),(19,9.5)),0.5,w=2.8,top=0.6,n=3)
    s.chimney(-10,4,9.5,12.0,0.8,mat="wall")

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Chapel eave 8.5m, ridge 13m, bell tower 17m from Photos; no Overture height.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
