#!/usr/bin/env python3
"""Barratt's Chapel (N of Frederica on U.S. 113, Frederica). Evidence: NPS Text Sec.7 + Photos pp.1-4 viewed (south facade, SW view). Sec.7: 'two-story brick meeting house with a west gable-end frontage'; south wall Flemish bond glazed headers, center double door flanked by two windows, three second-story gallery windows; west front unglazed Flemish bond with glazed-brick diaper patterns in attic story, two belt courses, three first-floor doors, three second-story windows, attic window cut into diaper design; north wall common bond, three windows each story; east gable stucco with off-center chancel doorway; solid shutters first floor, louvered above; elaborately moulded box cornices north/south returning onto gable ends. Scharf quoted: 42 by 48 feet, two stories.
MATCH: Top candidate point-in-footprint, score 90, dist 0, area 206.4 m2 (15.7x13.1 m vs quoted 14.6x12.8 m - ML slightly oversize). Second candidate 9.5 m north (259.9 m2, irregular) is the later museum/vestry complex, rejected. Long axis runs NE-SW in footprint; west gable modelled at the SW (u-min) end, south facade on v-min side. Anchor unverified.
Frame u at -53 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72000281"; NAME="Barratt's Chapel"; GERS="1edb9942-51fa-4575-87ab-14edbd470dc7"
ANG=-53; EAVE=6.5; TOTAL=10.3
WALL=[0.54, 0.32, 0.26, 1]; ROOF=[0.28, 0.28, 0.3, 1]; ACCENT=[0.15, 0.17, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.45913625, 39.024665825)
FOOTPRINTS=[
 {'gersId': '1edb9942-51fa-4575-87ab-14edbd470dc7', 'version': 4, 'outline': [[-75.4591292, 39.0247579], [-75.4592516, 39.0246878], [-75.4591433, 39.0245737], [-75.4590209, 39.0246439], [-75.4591292, 39.0247579]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000e0a8705f62dd52c0a86851442b834340afa8d26064dd52c01bce46f8288343405c6b949a62dd52c0bdeb223b258343408d6b329960dd52c0e045048827834340e0a8705f62dd52c0a86851442b834340",-75.45913625,39.024665825)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-8.0,8.0,-6.7,6.7,0,0.4,mat='trim')
    s.walls(-7.9,7.9,-6.6,6.6,0,6.5)                   # two-story brick meeting house, W gable u=-7.9
    s.roof_gable(-7.9,7.9,-6.6,6.6,6.5,10.3,axis="u",over=0.35)
def openings(s):
    S=((-7.9,-6.6),(7.9,-6.6)); N=((7.9,6.6),(-7.9,6.6)); W=((-7.9,6.6),(-7.9,-6.6)); E=((7.9,-6.6),(7.9,6.6))
    for t in (0.18,0.5,0.82): s.win(S,t,1.1,3.9,6.0)    # south gallery windows
    for t in (0.18,0.82): s.win(S,t,1.1,1.1,3.2)
    s.win(S,0.5,1.7,0.35,3.1,"door")                    # south center double door
    for t in (0.18,0.5,0.82): s.win(N,t,1.1,1.1,3.2); s.win(N,t,1.1,3.9,6.0)  # north 3+3
    for t in (0.20,0.5,0.80): s.win(W,t,1.25,0.35,3.0,"door")   # west front three doors
    for t in (0.20,0.5,0.80): s.win(W,t,1.05,3.9,6.0)           # west second-story windows
    s.win(W,0.5,0.85,7.6,9.2)                           # attic window cut into diaper work
    s.win(E,0.38,1.15,0.35,2.9,"door")                  # east off-center chancel door
    s.win(E,0.68,1.0,1.2,3.1); s.win(E,0.5,0.85,7.4,9.0)
def refine(s):
    s.seg((7.9,-6.6),(7.9,6.6),0,6.5,mat='trim',off=0.05)        # stuccoed east gable wall
    s.band(-7.9,7.9,-6.6,6.6,6.15,6.5,mat='trim',off=0.10)       # moulded box cornice
    s.seg((-7.9,6.6),(-7.9,-6.6),3.35,3.58,mat='trim',off=0.07)  # west lower belt course
    s.seg((-7.9,6.6),(-7.9,-6.6),6.15,6.38,mat='trim',off=0.07)  # west upper belt course
    # glazed-brick diaper diamonds in west attic gable (small dark squares, photo pattern)
    for v,h in ((-3.6,7.6),(-1.8,8.5),(0,7.6),(1.8,8.5),(3.6,7.6),(-0.9,9.3),(0.9,9.3)):
        s.box(-8.02,-7.82,v-0.22,v+0.22,h-0.22,h+0.22,mat='accent')
    # solid/louvered shutters flanking south + west windows
    for u in (-5.05,-1.55,1.55,5.05):
        for h0,h1 in ((1.1,3.2),(3.9,6.0)):
            if h0<2 and abs(u)<2: continue
            s.box(u-0.85,u-0.58,-6.78,-6.58,h0,h1,mat='trim'); s.box(u+0.58,u+0.85,-6.78,-6.58,h0,h1,mat='trim')
    s.chimney(6.6,0,9.0,10.9,w=0.7)                     # small stack near east ridge (south photo)
    s.steps(((-7.9,-6.6),(7.9,-6.6)),0.5,w=2.4,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.5 m, ridge 10.3 m (two-story meeting house + attic gable; Photos south/SW proportions; nomination quotes 42x48 ft plan). No Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
