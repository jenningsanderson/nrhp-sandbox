#!/usr/bin/env python3
"""Pugh House (82000798), Off US 165, Portland.
Evidence: c.1905 Charles L. Thompson two-story frame foursquare, Classical Revival, hipped roof flared eaves, huge wrap porch halfway both sides, unfluted Ionic columns, full entablature, projecting entry twin columns + upper English neoclassical balustrade, urn balusters, two gable dormers multi-pane, 10/1 sash, plate-glass living window leaded transom. Photo viewed from east: white frame, dark hip roof, two chimneys, two dormers, central entry. Separate Photos PDF not digitized (placeholder); photo plate in Text PDF viewed.
MATCH: score 90.0 point-in-footprint, margin 75.0 over 250m2 neighbour; identity confident but ML footprint 497m2 is skewed/oversize (35x21.6m bbox) vs foursquare+porch, so model is rooted at anchor at documented scale and footprint fit is flagged too-big/distorted, not stretched to polygon. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v 90deg CCW. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="82000798"; NAME='Pugh House'; GERS="db6fb59e-61c4-4b42-9fdb-fa9a7f7510ac"
ANG=0; EAVE=6.8; TOTAL=10.2
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.16, 0.2, 0.22, 1]; TEXTURE="wood"
ANCHOR=(-91.51360166,33.23865552)
FOOTPRINTS=[{'gersId': 'db6fb59e-61c4-4b42-9fdb-fa9a7f7510ac', 'version': 4, 'outline': [[-91.5135307, 33.238583], [-91.5135261, 33.2386011], [-91.5134336, 33.2385849], [-91.513401, 33.238715], [-91.5137632, 33.2387787], [-91.5137772, 33.2387228], [-91.5137146, 33.2387118], [-91.5137378, 33.2386194], [-91.5135307, 33.238583]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000007d7fdeafdde056c0d73043e3899e40401e49939cdde056c012a5187b8a9e4040b92a9a18dce056c0e36833f3899e4040f52ede8fdbe056c046088f368e9e4040da780b7fe1e056c09ebde94c909e40408ddbc3b9e1e056c09f67fd778e9e4040939e33b3e0e056c0ab15b71b8e9e4040046e8214e1e056c077989b148b9e40407d7fdeafdde056c0d73043e3899e4040",-91.51360166,33.23865552)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-6,5,-6.5,6.5,0,EAVE)
    s.roof_hip(-6,5,-6.5,6.5,EAVE,TOTAL,3.2,over=0.55)
    s.box(5,8.2,-6.5,6.5,3.35,3.6,mat='roof')  # east porch roof
    s.box(-1,5,6.5,8.3,3.35,3.6,mat='roof'); s.box(-1,5,-8.3,-6.5,3.35,3.6,mat='roof')  # wrap halfway
    s.box(5,8.2,-6.5,6.5,0,0.45,mat='trim')
def openings(s):
    E=((8.2,-6.5),(8.2,6.5)); Ef=((5,-6.5),(5,6.5)); N=((-6,6.5),(5,6.5)); S=((5,-6.5),(-6,-6.5)); W=((-6,6.5),(-6,-6.5))
    s.win(Ef,0.5,1.5,0.45,2.9,'door')
    for t in (0.16,0.84): s.win(Ef,t,1.5,0.9,2.9); s.win(Ef,t,1.1,4.1,6.2)
    s.win(Ef,0.5,1.2,4.1,6.2,'door')
    for seg in (N,S):
        for t in (0.25,0.55,0.85): s.win(seg,t,1.0,1.0,2.9); s.win(seg,t,1.0,4.1,6.2)
    for t in (0.3,0.7): s.win(W,t,1.0,1.0,2.9); s.win(W,t,1.0,4.1,6.2)
    for v in (-6.2,-3.4,-0.55,0.55,3.4,6.2): s.column(7.9,v,0.45,3.35,0.16)
    for u in (0,2.5,5): s.column(u,8.0,0.45,3.35,0.16); s.column(u,-8.0,0.45,3.35,0.16)
def refine(s):
    s.rail(((8.2,-6.5),(8.2,-1.2)),0.45,1.25,n=10); s.rail(((8.2,1.2),(8.2,6.5)),0.45,1.25,n=10)
    s.rail(((8.2,-1.4),(8.2,1.4)),3.6,4.35,n=7)  # upper entry balustrade
    s.steps(((8.2,-1.2),(8.2,1.2)),0.5,w=2.2,top=0.45,n=3)
    s.dormer(3.2,-3.0,'E',7.6,w=1.3,h=1.4,depth=1.6); s.dormer(3.2,3.0,'E',7.6,w=1.3,h=1.4,depth=1.6)
    s.chimney(-3.5,-3.5,8.0,10.6,0.8); s.chimney(-3.5,3.5,8.0,10.6,0.8)
    s.band(-6,5,-6.5,6.5,6.45,6.8,mat='trim',off=0.08)
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refine(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 10.2m from nomination form, story count and photo proportion; Overture height 4.5659499168396 not used as eave.",photo_credit="NRHP nomination Text PDF photo plates")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
