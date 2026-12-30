#!/usr/bin/env python3
"""Tonapah Mining Company House (Queen St., Tonopah).
Evidence: 1904 frame L-plan 1-story intersecting hipped shingled roof, one brick+two stone original chimneys, splayed entrance porch at L niche large gable ventilator window above, triple 1-over-1 windows central wall below porch, other evenly located 1-over-1, boxed eaves/moulded cornices/routed porch posts (survey+photo looking south viewed).
MATCH: Same point as Cottage; top 3.6m score36.4 383m2 merged outline assigned here, L sub-volume centred, anchor unverified.
Frame u at -105.93 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -7.38..8.62 m, V -6.44..6.56 m from the Overture footprint extents in that
frame (capped to documented sub-volume, merged footprint); unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003251"; NAME='Tonapah Mining Company House'; GERS="abc84f77-2ac6-4fad-b374-800a51d61ee8"
ANG=-105.93; EAVE=3.8; TOTAL=6.6
U0,U1,V0,V1=-7.38,8.62,-6.44,6.56
WALL=[0.74, 0.66, 0.54, 1]; ROOF=[0.36, 0.31, 0.27, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-117.22523266666667, 38.068816)
FOOTPRINTS=[
 {'gersId': 'abc84f77-2ac6-4fad-b374-800a51d61ee8', 'version': 2, 'outline': [[-117.225106, 38.0688], [-117.225074, 38.068889], [-117.225318, 38.068943], [-117.225394, 38.068732], [-117.225274, 38.068705], [-117.22523, 38.068827], [-117.225106, 38.0688]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000008908ff22684e5dc07ffb3a70ce084340844bc79c674e5dc0ee06d15ad1084340cf4c309c6b4e5dc0e124cd1fd3084340bcadf4da6c4e5dc02618ce35cc084340e7a8a3e36a4e5dc02d095053cb084340ff04172b6a4e5dc0780ab952cf0843408908ff22684e5dc07ffb3a70ce084340",-117.22523266666667,38.068816)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.walls(-8,2,-6.5,6.5,0,EAVE); s.walls(2,8,0.5,6.5,0,EAVE)
    s.roof_hip(-8,2,-6.5,6.5,EAVE,TOTAL,3.0,over=0.45); s.roof_hip(2,8,0.5,6.5,EAVE,TOTAL-0.4,2.4,over=0.45)
    #2
    W(((-8,-6.5),(2,-6.5)),[0.25,0.55,0.85],1.0,1.1,3.1); W(((-8,6.5),(8,6.5)),[0.2,0.5,0.8],1.0,1.1,3.1)
    W(((2,-6.5),(2,0.5)),[0.35,0.5,0.65],0.85,1.1,3.1); W(((8,0.5),(8,6.5)),[0.5],1.0,1.1,3.1)
    s.box(2,5.4,-2.4,0.5,0.2,0.45,mat='trim')
    for u,v in [(2.4,-2.0),(5.0,-2.0),(5.0,0.1)]: s.column(u,v,0.45,3.3,0.12)
    s.roof_gable(1.8,5.6,-2.6,0.7,3.3,5.0,axis='v',over=0.25); W(((2,0.5),(8,0.5)),[0.25],1.15,0.45,2.9,'door')
    s.win(((2.4,-2.6),(5.0,-2.6)),0.5,0.8,3.9,4.7)
    #3
    s.band(-8,2,-6.5,6.5,EAVE-0.3,EAVE-0.02); s.chimney(-5,3,EAVE+1.2,TOTAL+0.6,0.75,mat='trim'); s.chimney(0,-3,EAVE+1.2,TOTAL+0.6,0.75); s.chimney(5,4,EAVE+0.9,TOTAL+0.3,0.75)

    #5 judge fix: L-plan splayed porch at niche, triple windows, large gable
    # ventilator (merged outline recorded, L sub-volume centred)
    s.prism([(2.0,-2.7),(5.7,-2.7),(6.6,0.6),(2.0,0.6)],0.18,0.48,mat='trim',cap='trim')
    for u,v in [(2.35,-2.35),(5.35,-2.35),(6.15,0.25)]: s.column(u,v,0.45,3.35,0.19,mat='trim')
    s.roof_gable(1.75,5.85,-2.95,0.8,3.35,5.15,axis='v',over=0.22)
    W(((2.45,-3.02),(5.15,-3.02)),[0.5],1.35,3.85,4.95)
    for v in (-4.05,-3.0,-1.95): s.box(1.82,2.24,v-0.58,v+0.58,3.14,3.4,mat='trim')
    s.band(2,8,0.5,6.5,EAVE-0.3,EAVE-0.02)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1 story; heights inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
