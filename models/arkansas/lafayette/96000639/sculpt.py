#!/usr/bin/env python3
"""First Methodist Church (96000639), NW corner Chestnut and 4th Sts., Lewisville.
Evidence: NPS nomination Section 7 + exterior photos embedded in Text PDF
(south/east/west/north views; separate Photos PDF is a not-digitized PNG
placeholder). 1913 Classical Revival brick Akron-plan church: single-story
section wraps east/south of taller sanctuary, recessed SE corner entrance
with three stone arches on a curved corner, square-headed stained glass,
raised brick parapet, built-up tar flat roof, stone foundation, two narrow
brick flues at north end of original section, later two-story north anteroom
addition stepping down east-to-west with 2/2 windows and parapet.
MATCH: GERS c175ffb3-b045-4662-bd6d-e27d235fb071 v4 score 90.0 point-in-
footprint, dist 0.0m, area 1035.7m2, margin 83.6 over next candidate.
Footprint is a complex/merged ring (40.0x35.4m bbox) around a central notch;
model follows that ring: SE sanctuary+wrap, east connector, north anteroom,
west wing. Identity/complex flagged in README. Anchor = footprint ring
vertex-mean, never NRHP point. Frame u=east, v=north, u at -1.2deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (judge HELD 3/3/3/4/2): undocumented merged west wing and east
connector lowered/blanked to subordinate service masses, sanctuary upper
south/east reduced to small openings near parapet (photos: largely blank
raised wall), extents pulled to footprint bbox (sign removed)."""
import math, sys
from pathlib import Path
REF="96000639"; NAME="First Methodist Church"; GERS="c175ffb3-b045-4662-bd6d-e27d235fb071"
ANG=-1.2; EAVE=7.6; TOTAL=8.4; W=40.0; D=35.4
WALL=[0.52,0.32,0.26,1]; ROOF=[0.24,0.23,0.22,1]; ACCENT=[0.18,0.30,0.34,1]; TEXTURE="brick"
ANCHOR=(-93.57908057, 33.35856342)
FOOTPRINTS=[{'gersId':GERS,'version':4,'outline':[[-93.5791308, 33.3587235], [-93.579297, 33.3587264], [-93.579305, 33.3584107], [-93.5791978, 33.3584088], [-93.5791934, 33.3585822], [-93.5790754, 33.3585801], [-93.5790797, 33.3584099], [-93.5788786, 33.3584063], [-93.5788744, 33.358572], [-93.5789029, 33.3585725], [-93.5789001, 33.3586823], [-93.5791317, 33.3586864], [-93.5791308, 33.3587235]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000ce86a17a106557c04167d2a6eaad4040f06ab933136557c01d1b26bfeaad4040325a4755136557c0ab84dd66e0ad4040923aa693116557c09f4ced56e0ad4040c7c33181116557c0c0f68205e6ad4040c23a44920f6557c08a3fe5f3e5ad4040c2514da40f6557c004882760e0ad4040acd6d3580c6557c01697f441e0ad4040771f36470c6557c073a1f2afe5ad4040d0c3bfbe0c6557c05b5f24b4e5ad4040ac4901b30c6557c0b813364de9ad4040ece4677e106557c08fc29a6fe9ad4040ce86a17a106557c04167d2a6eaad4040",ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def flat(s,u0,u1,v0,v1,h,parapet=0.45,over=0.15):
    s.walls(u0,u1,v0,v1,0,h)
    s.box(u0-over,u1+over,v0-over,v1+over,h,h+0.22,mat='roof')
    s.band(u0,u1,v0,v1,h+0.22,h+0.22+parapet,mat='wall',off=0.10)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (ring plan from ML footprint)
    flat(s,-20.45,-11.0,-16.9,17.55,3.1,parapet=0.15,over=0.05)  # west wing: subordinate, undocumented merged mass (stage5)
    flat(s,-11.0,16.8,13.4,17.55,6.5)           # north two-story anteroom (west part)
    flat(s,6.0,16.8,13.4,17.55,7.1)             # anteroom steps up to east
    flat(s,16.4,19.0,1.0,13.4,3.3,parapet=0.15,over=0.05)  # east connector: subordinate (stage5)
    flat(s,0.0,19.0,-17.3,-11.4,4.35)           # south single-story wrap
    flat(s,14.2,19.0,-11.4,1.0,4.35)            # east single-story wrap
    s.cyl(16.1,-14.4,2.95,0,4.35,mat='wall')    # curved SE corner entrance bay
    flat(s,0.0,14.6,-11.6,1.1,7.6,parapet=0.6)  # taller sanctuary block

    # Stage 2: openings/features
    S=((0.0,-17.3),(19.0,-17.3)); E=((19.0,-11.4),(19.0,1.0))
    for t in (0.13,0.28,0.43,0.58,0.72): s.win(S,t,1.35,1.15,3.45)      # 5 south stained windows
    for t in (0.16,0.34,0.52,0.70,0.88): s.win(E,t,1.35,1.15,3.45)      # 5 east stained windows
    s.win(((15.6,-17.35),(19.05,-13.9)),0.5,1.9,0.25,3.6,'arch')        # SE corner arch entrance, widened to read (stage5)
    s.win(S,0.94,1.1,0.7,3.5,'arch'); s.win(((19.05,-14.2),(19.05,-11.4)),0.5,1.1,0.7,3.5,'arch')  # flanking stone arches
    SU=((0.0,-11.6),(14.6,-11.6)); EU=((14.6,-11.6),(14.6,1.1))
    for t in (0.25,0.5,0.75): s.win(SU,t,0.7,6.45,7.15)                 # sanctuary upper south: small openings only, wall largely blank (stage5)
    for t in (0.35,0.65): s.win(EU,t,0.7,6.45,7.15)                     # sanctuary upper east: small openings only (stage5)
    N=((16.8,17.55),(-4.7,17.55))
    for t in (0.09,0.25,0.42,0.58,0.75,0.92): s.win(N,t,1.05,4.15,5.85) # anteroom upper 2/2, 6 bays
    for t in (0.12,0.3,0.48,0.66,0.84): s.win(N,t,1.05,1.05,2.85)       # anteroom lower
    Wf=((-20.45,13.0),(-20.45,-16.9))
    for t in (0.35,0.65): s.win(Wf,t,0.8,1.9,2.7)                       # west wing: sparse small openings, no invented tall rhythm (stage5)
    EC=((19.0,1.0),(19.0,13.4))
    for t in (0.35,0.65): s.win(EC,t,0.8,1.9,2.7)                       # east connector: sparse small openings (stage5)
    s.win(((0.0,-17.3),(0.0,-11.4)),0.5,1.1,0.25,2.7,'door')            # west end of south wrap door (inferred)

    # Stage 3: materials/refinement
    s.band(0.0,19.0,-17.3,-11.4,0.0,0.55,mat='trim',off=0.08)           # stone foundation, south wrap
    s.band(14.2,19.0,-11.4,1.0,0.0,0.55,mat='trim',off=0.08)            # stone foundation, east wrap
    s.band(0.0,19.0,-17.3,-11.4,4.05,4.35,mat='trim',off=0.09)          # stone cornice below parapet
    s.band(0.0,14.6,-11.6,1.1,7.25,7.6,mat='trim',off=0.09)             # sanctuary cornice
    s.box(3.0,11.6,-11.85,-11.35,8.2,8.55,mat='wall')                   # stepped sanctuary parapet, south
    s.box(14.35,14.85,-8.5,-2.0,8.2,8.55,mat='wall')                    # stepped parapet, east
    s.chimney(15.7,3.6,4.6,9.0,0.62,mat='wall')                         # narrow brick flue, north end
    s.chimney(13.9,1.9,7.6,9.0,0.62,mat='wall')                         # second narrow brick flue
    s.steps(((15.6,-17.35),(19.05,-13.9)),0.5,w=2.6,top=0.55,n=3)       # corner entrance steps
    s.band(-11.0,16.8,13.4,17.55,3.35,3.6,mat='trim',off=0.07)          # anteroom floor band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Sanctuary eave/parapet 7.6-8.4m, low wrap 4.35m, north anteroom 6.5-7.1m, from Section 7 storeys + photo proportion; Overture height 4.88m is a merged-ring average, not used as total.",
 photo_credit="NRHP nomination Text PDF embedded photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
