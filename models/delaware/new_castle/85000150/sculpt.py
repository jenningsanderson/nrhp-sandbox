#!/usr/bin/env python3
"""Govatos'/McVey Building (800 N. Market St., Wilmington).
Evidence: 1895, 3-story Queen Anne commercial, rectangular bearing-wall brick, tan brick upper floors; Market 1st: 3 small display cases, black granite foundation, 2 recessed doorways, canopy, ashlar stucco arch + Govatos sign; pressed-copper half-octagonal bay floors 2-3, 30/1 double-hung, pediment on brackets; flat roof, pressed-metal denticulated cornice + parapet. E 8th facade: storefront wraps ~20ft, 1/3/5 E8th bricked/stuccoed, 7 E8th display+recessed door; upper half-octagonal bays separated by paired 30/1 windows, rusticated lintel, corbelled dentils. Photo p1 corner view confirms corner bay + long 8th St row of bays/pediments.
MATCH: REASSIGNED from top 5136f58e (score90 point-in, 536m2, ~12m wide = merged with neighbour) to named bdafb092 score64.8 dist0.2m 290.3m2: exact name, 6.6m Market front vs 20ft parcel frontage, 43.8m depth along 8th. Identity confident.
Frame u at -28 deg (depth ESE from Market/Poplar), v NE along front; anchor = footprint ring vertex-mean, never NRHP point. Bespoke, explicit dims."""
import sys
from pathlib import Path
REF="85000150"; NAME="Govatos'/McVey Building"; GERS="bdafb092-61d1-42f8-a0f2-fb06e9632207"
ANG=-28; EAVE=11.2; TOTAL=12.0
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.2, 0.24, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-75.5489326, 39.74338926)
FOOTPRINTS=[{'gersId': 'bdafb092-61d1-42f8-a0f2-fb06e9632207', 'version': 1, 'outline': [[-75.5491008, 39.7434848], [-75.5491372, 39.7434322], [-75.548684, 39.7432479], [-75.5486488, 39.7433002], [-75.5490922, 39.7434812], [-75.5491008, 39.7434848]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000006000000478dae7724e352c05b898a822adf434017c15a1025e352c08ce54cc928df4340a9f57ea31de352c00ca947bf22df4340563fdb0f1de352c01d0e017624df4340475f9c5324e352c06d9857642adf4340478dae7724e352c05b898a822adf4340',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-17.7,26.1,-4.0,2.7,0,11.2)
    s.box(-17.7,26.1,-4.0,2.7,11.2,11.5,mat='roof')
def bay(s,u,vface,sgn):
    # half-octagonal pressed-copper bay floors 2-3, pediment cap
    s.prism([(u-1.5,vface),(u-1.0,vface+sgn*0.85),(u+1.0,vface+sgn*0.85),(u+1.5,vface)],4.4,10.3,mat='accent',cap='accent')
    s.box(u-1.7,u+1.7,min(vface,vface+sgn*1.0),max(vface,vface+sgn*1.0),10.3,10.75,mat='trim')
    seg=((u-1.0,vface+sgn*0.87),(u+1.0,vface+sgn*0.87))
    s.win(seg,0.28,0.75,5.0,7.2); s.win(seg,0.72,0.75,5.0,7.2)
    s.win(seg,0.28,0.75,7.9,10.0); s.win(seg,0.72,0.75,7.9,10.0)
def openings(s):
    F=((-17.7,-4.0),(-17.7,2.7))  # Market, 6.7m
    for t in (0.18,0.5,0.82): s.win(F,t,1.3,0.8,3.4)
    for t in (0.34,0.66): s.win(F,t,0.95,0.1,3.2,"door")
    S=((-17.7,-4.0),(26.1,-4.0))  # E 8th St long facade
    s.win(S,0.07,4.5,0.8,3.6)  # wrapped corner storefront
    for t in (0.22,0.38,0.54): s.win(S,t,2.6,1.2,3.4)  # bricked/stuccoed storefronts (dark panels)
    s.win(S,0.78,3.4,0.8,3.6); s.win(S,0.88,1.1,0.1,3.2,"door")  # 7 E 8th
    for u in (-6,4,14,22):  # paired windows between bays, upper floors
        for h0,h1 in ((5.0,7.2),(7.9,10.0)):
            s.win(S,(u-0.8+17.7)/43.8,0.85,h0,h1); s.win(S,(u+0.8+17.7)/43.8,0.85,h0,h1)
def refine(s):
    # Market bay as projecting box on front face
    s.box(-18.6,-17.6,-2.2,0.9,4.4,10.3,mat='accent'); s.box(-18.8,-17.5,-2.4,1.1,10.3,10.8,mat='trim')
    for t in (0.3,0.7):
        s.win(((-18.62,-2.2),(-18.62,0.9)),t,0.8,5.0,7.2); s.win(((-18.62,-2.2),(-18.62,0.9)),t,0.8,7.9,10.0)
    for u in (-11,-1,9,19): bay(s,u,-4.0,-1)  # 8th St bays
    s.band(-17.7,26.1,-4.0,2.7,10.75,11.2,mat='trim',off=0.16)  # denticulated cornice
    s.band(-17.7,26.1,-4.0,2.7,0,0.65,mat='accent',off=0.1)  # black granite
    s.band(-17.7,26.1,-4.0,2.7,3.9,4.4,mat='trim',off=0.1)  # sign/arch band
    s.box(-18.7,-17.6,-3.6,2.3,3.55,3.85,mat='accent')  # Market canopy

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.2 total 12.0 m from nomination storeys/photo proportions; see README.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
