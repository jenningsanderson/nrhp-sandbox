#!/usr/bin/env python3
"""Corbit-Sharp House (SW corner of Main and 2nd Sts., Odessa).
Evidence: NPS Text + Photos pp.1-4 viewed. 'two-and-a-half story brick structure, 46 feet long and 36 feet deep, Flemish bond, molded water table, granite beltcourse and carved granite window lintels, pedimented doorway with arched transom, white paneled shutters lower / green louvered blinds second story, cornice with mutule blocks under low hipped roof, arched dormer windows front, lattice railing around roof deck between massive capped chimneys, two-story brick kitchen wing on south end added prior to 1800.' Photos: five-bay east front, two arched dormers, wing to left.
MATCH: Top candidate chosen despite NRHP point 214.1 m away: exact Overture name 'Corbit-Sharp House', polygon-overlap 1.00, score 55.0, area 280.8 m2. Footprint = main block u-1.8..13.0 (14.8 m ~46 ft) x v-5.9..6.3 (12.2 m ~36 ft) + kitchen wing u-16.3..-1.8/v-2.0..4.6. Locator point is displaced; identity by name+polygon.
Frame u at 56.5 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="67000004"; NAME="Corbit-Sharp House"; GERS="dd5c15fd-7142-41f2-9ee3-7b8273fd1ccd"
ANG=56.5; EAVE=7.0; TOTAL=10.6
WALL=[0.5, 0.27, 0.21, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.13, 0.18, 0.15, 1]; TEXTURE="brick"
ANCHOR=(-75.65709938888888, 39.453832222222225)
FOOTPRINTS=[
 {'gersId': 'dd5c15fd-7142-41f2-9ee3-7b8273fd1ccd', 'version': 1, 'outline': [[-75.6569574, 39.453901], [-75.6570771, 39.4539621], [-75.657171, 39.4538524], [-75.657154, 39.4538437], [-75.6572492, 39.4537325], [-75.6571844, 39.4536994], [-75.6570909, 39.4538086], [-75.6570531, 39.4537893], [-75.6569574, 39.453901]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000005ff70c970bea52c0944f8f6d19ba4340d5dc1b8d0dea52c0ce8f1a6e1bba43404c38f4160fea52c0069bdfd517ba4340e19ba6cf0eea52c0717fe48c17ba43409ed4f25e10ea52c0f05014e813ba4340405c284f0fea52c07f9b6ad212ba4340f37ffdc60dea52c060d2736616ba4340110f72280dea52c02a638dc415ba43405ff70c970bea52c0944f8f6d19ba4340",-75.65709938888888,39.453832222222225)
T,_th=uv_transform(ANG)
def _t(a,b,x): return (x-a)/(b-a)
def winE(s,u,v0,v1,v,w,h0,h1,k="rect"): s.win(((u,v1),(u,v0)),_t(v1,v0,v),w,h0,h1,k)
def winW(s,u,v0,v1,v,w,h0,h1,k="rect"): s.win(((u,v0),(u,v1)),_t(v0,v1,v),w,h0,h1,k)
def winN(s,v,u0,u1,u,w,h0,h1,k="rect"): s.win(((u0,v),(u1,v)),_t(u0,u1,u),w,h0,h1,k)
def winS(s,v,u0,u1,u,w,h0,h1,k="rect"): s.win(((u1,v),(u0,v)),_t(u1,u0,u),w,h0,h1,k)

def massing(s):
    s.walls(-1.8,13.0,-5.9,6.3,0,7.0); s.roof_hip(-1.8,13.0,-5.9,6.3,7.0,9.8,inset=3.4,over=0.4)
    s.walls(-16.3,-1.8,-2.0,4.6,0,5.6); s.roof_gable(-16.3,-1.8,-2.0,4.6,5.6,7.8,axis="u",over=0.35)
def openings(s):
    for v in (-4.3,-2.1,2.5,4.7): winE(s,13.0,-5.9,6.3,v,1.05,1.05,3.0); winE(s,13.0,-5.9,6.3,v,1.05,4.0,6.1)
    winE(s,13.0,-5.9,6.3,0.2,1.3,0.15,3.2,"arch"); winE(s,13.0,-5.9,6.3,0.2,1.05,4.0,6.1)
    for u in (2.0,5.6,9.2):
        winN(s,6.3,-1.8,13.0,u,1.0,1.1,3.0); winN(s,6.3,-1.8,13.0,u,1.0,4.0,6.0)
        winS(s,-5.9,-1.8,13.0,u,1.0,1.1,3.0); winS(s,-5.9,-1.8,13.0,u,1.0,4.0,6.0)
    for u in (-13.5,-9.5,-5.5):
        winS(s,-2.0,-16.3,-1.8,u,0.95,1.1,2.8); winS(s,-2.0,-16.3,-1.8,u,0.95,3.6,5.2)
        winN(s,4.6,-16.3,-1.8,u,0.95,1.1,2.8); winN(s,4.6,-16.3,-1.8,u,0.95,3.6,5.2)
    winW(s,-16.3,-2.0,4.6,1.3,1.0,1.1,2.8); winW(s,-16.3,-2.0,4.6,1.3,0.8,3.6,5.2)
def refine(s):
    s.band(-1.8,13.0,-5.9,6.3,3.45,3.68,mat='trim',off=0.09); s.band(-1.8,13.0,-5.9,6.3,6.65,7.0,mat='trim',off=0.13)
    s.dormer(11.9,-2.1,"E",7.15,w=1.25,h=1.45,depth=1.3); s.dormer(11.9,2.5,"E",7.15,w=1.25,h=1.45,depth=1.3)
    s.chimney(5.6,-5.15,7.0,10.6,w=1.15); s.chimney(5.6,5.55,7.0,10.6,w=1.15); s.chimney(-14.6,1.3,5.6,8.6,w=0.95)
    s.box(2.6,8.6,-1.9,2.7,9.35,9.5,mat='trim')
    s.rail(((2.6,2.7),(8.6,2.7)),9.5,9.95,n=10); s.rail(((8.6,-1.9),(2.6,-1.9)),9.5,9.95,n=10)
    for v in (-4.3,-2.1,0.2,2.5,4.7):
        s.box(13.0,13.13,v-1.0,v-0.6,1.05,3.0,mat='trim'); s.box(13.0,13.13,v+0.6,v+1.0,1.05,3.0,mat='trim')
        s.box(13.0,13.13,v-1.0,v-0.6,4.0,6.1,mat='accent'); s.box(13.0,13.13,v+0.6,v+1.0,4.0,6.1,mat='accent')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 7.0/hip top 9.8 m, chimneys 10.6 m, wing eave 5.6/ridge 7.8 m from photos; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
