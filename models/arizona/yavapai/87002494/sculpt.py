#!/usr/bin/env python3
"""Kenwill Apartments (87002494), 119--127 E. Goodwin St., Prescott.
Evidence: 1904-05 Kenwill Apartments: 2-story 5-unit rowhouse, Mission Eclectic angular parapet punctuated by six false chimneys, stucco over brick (1937), asymmetrical arched windows/doors repeated per unit, individual Craftsman fishscale-shingle porch roof over each entrance, rear 1-story flat-roof extensions, band course below coping. Photo p.1 viewed.
MATCH: score 90 point-in-footprint, 944m2 complex outline incl rear extensions/courtyards; modelled as two stepped front blocks + rear extensions inside outline. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east; openings placed on modelled sub-block walls, never bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="87002494"; NAME='Kenwill Apartments'; GERS="69bde92c-654a-4ce6-b62a-e4ccd8ad348b"
ANG=0; EAVE=7.0; TOTAL=8.4
WALL=[0.9, 0.84, 0.72, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.3, 0.22, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-112.46777026363635,34.539657299999995)
FOOTPRINTS=[{'gersId': '69bde92c-654a-4ce6-b62a-e4ccd8ad348b', 'version': 2, 'outline': [[-112.467786, 34.5397729], [-112.4677857, 34.5398002], [-112.4678773, 34.5398008], [-112.4679194, 34.5398011], [-112.4680028, 34.5398017], [-112.4680059, 34.5394846], [-112.4679359, 34.5394842], [-112.4679355, 34.5395287], [-112.4678849, 34.5395283], [-112.4678848, 34.5395447], [-112.467783, 34.539544], [-112.4677817, 34.5396755], [-112.467755, 34.5396753], [-112.4677554, 34.5396374], [-112.4676896, 34.539637], [-112.4676892, 34.5396743], [-112.467645, 34.539674], [-112.4676453, 34.5396357], [-112.4675822, 34.5396353], [-112.4675818, 34.5396772], [-112.4675102, 34.5396767], [-112.4675092, 34.539771], [-112.467786, 34.5397729]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000017000000b5e1b034f01d5cc0306244471745414055c26e33f01d5cc0e8af462c184541409c82a1b3f11d5cc0652d4f31184541407e0a3664f21d5cc0236cd33318454140ee1b04c2f31d5cc0a0e9db381845414071b504cff31d5cc00bd9d4d40d454140f5c76aa9f21d5cc0b7da79d10d454140cb48bda7f21d5cc06fe0c4460f454140b4f281d3f11d5cc01ce269430f454140e99216d3f11d5cc0759dfccc0f454140fca71b28f01d5cc063601dc70f454140b5caa722f01d5cc0ea7937161445414097e2aab2ef1d5cc0c0fa891414454140c16158b4ef1d5cc067599cd6124541407a2b5ca0ee1d5cc0145b41d31245414050acae9eee1d5cc0f07e260c14454140d4484be5ed1d5cc03140a2091445414033688de6ed1d5cc085a059c812454140454ce4ddec1d5cc032a2fec4124541401ccd36dcec1d5cc0cc327a2414454140f9e2e6afeb1d5cc0e4744820144541401025b5abeb1d5cc0242a543717454140b5e1b034f01d5cc03062444717454140",-112.46777026363635,34.539657299999995)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-21.4,-1.3,1.0,15.9,0,EAVE); s.box(-21.4,-1.3,1.0,15.9,EAVE,EAVE+0.18,mat='roof')
    s.walls(-1.3,23.9,-2.3,12.7,0,EAVE); s.box(-1.3,23.9,-2.3,12.7,EAVE,EAVE+0.18,mat='roof')
    s.walls(-21.4,-10.5,-19.0,1.0,0,3.4); s.box(-21.4,-10.5,-19.0,1.0,3.4,3.58,mat='roof')
    s.walls(-10.5,-1.3,-12.5,1.0,0,3.4); s.box(-10.5,-1.3,-12.5,1.0,3.4,3.58,mat='roof')
    NA=((-21.4,15.9),(-1.3,15.9)); NB=((-1.3,12.7),(23.9,12.7))
    # five units: doors at u=-17,-8 (block A), 3,12,21 (block B); large window east of door, two arched above
    for seg,ts in ((NA,(0.22,0.67)),(NB,(0.17,0.53,0.88))):
        for t in ts:
            s.win(seg,t,1.05,0.15,2.65,'door'); s.win(seg,min(t+0.09,0.97),1.25,0.95,2.9,'arch')
            s.win(seg,max(t-0.035,0.03),0.85,4.15,6.15,'arch'); s.win(seg,min(t+0.055,0.97),0.85,4.15,6.15,'arch')
    W=((-21.4,15.9),(-21.4,1.0)); E=((23.9,-2.3),(23.9,12.7))
    for t in (0.3,0.7): s.win(W,t,0.9,1.0,2.8); s.win(W,t,0.9,4.2,6.1); s.win(E,t,0.9,1.0,2.8); s.win(E,t,0.9,4.2,6.1)
    # angular mission parapet steps + six false chimneys on modelled north walls
    for u0,u1,v in ((-21.4,-12,15.9),(-12,-1.3,15.9),(-1.3,7,12.7),(7,15,12.7),(15,23.9,12.7)):
        s.box(u0,u1,v-0.35,v,EAVE,EAVE+0.75,mat='wall')
        s.box((u0+u1)/2-1.6,(u0+u1)/2+1.6,v-0.35,v,EAVE+0.75,TOTAL,mat='wall')
    for u,v in ((-21,15.75),(-12,15.75),(-2,13.6),(7,12.55),(15,12.55),(23.5,12.55)):
        s.box(u-0.32,u+0.32,v-0.32,v+0.32,EAVE-0.6,TOTAL-0.15,mat='wall'); s.box(u-0.45,u+0.45,v-0.45,v+0.45,TOTAL-0.3,TOTAL-0.05,mat='trim')
    s.band(-21.4,-1.3,1.0,15.9,6.35,6.6,mat='trim',off=0.08); s.band(-1.3,23.9,-2.3,12.7,6.35,6.6,mat='trim',off=0.08)
    # individual gabled porch roofs over each entrance, attached to north walls
    for u,v in ((-17,15.9),(-8,15.9),(3,12.7),(12,12.7),(21,12.7)):
        s.roof_gable(u-1.0,u+1.0,v,v+1.5,3.05,3.85,axis='v',over=0.12)
        s.column(u-0.85,v+1.35,0,3.05,0.07); s.column(u+0.85,v+1.35,0,3.05,0.07)
        s.box(u-1.0,u+1.0,v,v+1.5,0,0.22,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 8.4m from nomination stories/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
