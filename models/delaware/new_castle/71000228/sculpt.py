#!/usr/bin/env python3
"""Buena Vista (71000228).
Evidence: NPS Text Sec.7 + Photos p.1 front. Five-bay two-storey Greek Revival brick dwelling c.1845-47, verandah across front with Doric columns, double chimneys at ends connected by balustrades, service wing west from north end, long wing added south side (hall/library + bedrooms). MATCH: top candidate, exact name, score 55, polygon-overlap 1.00, area 738.7m2, dist 218.6m from polygon point. Footprint T-complex (u=ESE, v=NNE; front faces SE/+u): main u0..14.5,v-1..14, recessed south long wing u-4.5..10,v-26.7..-1, NW service wing u-16..0,v6..17.8. Split inferred from footprint+photo, anchor unverified.
Frame u at -24 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="71000228"; NAME="Buena Vista"; GERS="20e770ee-77ba-40b1-8ed7-6164070ad11c"
ANG=-24; EAVE=7.0; TOTAL=9.6
WALL=[0.54, 0.32, 0.25, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.14, 0.16, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-75.63956352142857, 39.63368714285714)
FOOTPRINTS=[{'gersId': '20e770ee-77ba-40b1-8ed7-6164070ad11c', 'version': 2, 'outline': [[-75.639649, 39.6338937], [-75.6397107, 39.6337987], [-75.6395497, 39.6337326], [-75.6395819, 39.6336851], [-75.6395578, 39.6336727], [-75.639598, 39.6336086], [-75.639649, 39.6336293], [-75.6397348, 39.6334888], [-75.6395819, 39.6334289], [-75.6394639, 39.6336417], [-75.6394156, 39.6336252], [-75.6393432, 39.6337491], [-75.6395336, 39.6338173], [-75.6395202, 39.6338483], [-75.639649, 39.6338937]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('0103000000010000000f000000d3fa5b02f0e852c0fa51c36d23d14340aed92505f1e852c0a85fd85020d14340aa6add61eee852c05cb45b261ed1434044e7ebe8eee852c0333be6971cd14340b6b9d683eee852c01b6fe12f1cd143409225732cefe852c070bb2b161ad14340d3fa5b02f0e852c0c9a4d0c31ad143403d073b6af1e852c0ef30372916d1434044e7ebe8eee852c0aeebbc3214d143403f5efef9ece852c0e070d52b1bd1434058a3682fece852c0f2f56ba11ad14340e1babdffeae852c04a2fc5b01ed143405c2c561eeee852c0cb91dfec20d14340690822e6ede852c00690ebf021d14340d3fa5b02f0e852c0fa51c36d23d14340',-75.63956352142857,39.63368714285714)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-0.2,14.7,-1.2,14.2,0,0.3,mat='trim'); s.box(-4.7,10.2,-26.9,-0.8,0,0.3,mat='trim'); s.box(-16.2,0.2,5.8,18,0,0.3,mat='trim')
    s.walls(0,12,-1,14,0,7.0)  # main five-bay block, front wall recessed behind verandah
    s.roof_hip(0,12,-1,14,7.0,8.1,inset=4.2,over=0.4)  # low hip behind balustrade deck (photo), not steep
    s.box(12,14.6,-1,14,4.55,5.0,mat='roof')  # verandah roof across front
    # Stage 5: long south wing lowered/recessed under a shallower roof so it
    # no longer rivals the main house (photo: wing eave and ridge both well
    # below main parapet/balustrade).
    s.walls(-4.5,9.2,-26.7,-1,0,5.7)  # long south wing, front recessed behind main front
    s.roof_gable(-4.5,9.2,-26.7,-1,5.7,7.3,axis='v',over=0.4)
    s.walls(-16,0,6,17.8,0,5.6)  # service wing west from north end
    s.roof_gable(-16,0,6,17.8,5.6,7.4,axis='u',over=0.4)

def openings(s):
    for v in (1,3.8,9.2,12): s.win(((12,v-1),(12,v+1)),0.5,1.05,0.9,3.6); s.win(((12,v-1),(12,v+1)),0.5,1.05,4.3,6.7)
    s.win(((12,5.4),(12,7.6)),0.5,1.3,0.15,3.4,'door'); s.win(((12,5.4),(12,7.6)),0.5,1.05,4.3,6.7)
    for v in (-24,-20,-16,-12,-8,-4):
        s.win(((9.2,v-1),(9.2,v+1)),0.5,1.05,0.9,3.1); s.win(((9.2,v-1),(9.2,v+1)),0.5,1.05,3.7,5.4)  # regular six-bay wing front (photo)
        for h0,h1 in ((0.9,3.1),(3.7,5.4)): s.box(9.2,9.32,v-0.9,v-0.55,h0,h1,mat='accent'); s.box(9.2,9.32,v+0.55,v+0.9,h0,h1,mat='accent')  # shutters (photo)
    for u in (-13,-9,-5): s.win(((u,17.8),(u+2,17.8)),0.5,0.9,1.1,3.2); s.win(((u,17.8),(u+2,17.8)),0.5,0.9,3.8,5.3)
    for v in (3,7,11): s.win(((0,v+1),(0,v-1)),0.5,0.95,1.1,3.4)
    s.win(((-4.5,-24),(-4.5,-6)),0.5,0.95,1.1,3.3)

def refine(s):
    for v in (-0.4,2.2,4.8,7.4,10,12.6,13.7): s.column(14.25,v,0.3,4.55,0.21)  # Doric verandah columns
    s.band(0,12,-1,14,6.7,7.0,mat='trim',off=0.12); s.band(-4.5,9.2,-26.7,-1,5.45,5.7,mat='trim',off=0.1)
    s.rail(((12.2,-0.5),(12.2,13.5)),7.1,8.05,n=21)  # roof balustrade between end chimneys (photo)
    s.rail(((12.2,-0.5),(0.2,-0.5)),7.1,8.05,n=15); s.rail(((0.2,13.5),(12.2,13.5)),7.1,8.05,n=15)
    s.chimney(6,0.2,7.4,9.4,w=1.0); s.chimney(6,12.8,7.4,9.4,w=1.0)
    s.chimney(2.35,-24,6.6,8.2,w=0.9); s.chimney(2.35,-4,6.6,8.2,w=0.9); s.chimney(-14,12,6.4,8.0,w=0.85)
    s.steps(((12,5.4),(12,7.6)),0.5,w=2.0,top=0.4,n=2)


def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 7.0/hip 9.3m, chimneys 9.8m from two-storey Photo p.1 proportions; Overture height 5.90m below eave, not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
