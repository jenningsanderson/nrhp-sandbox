#!/usr/bin/env python3
"""Fernley and Lassen Railway Depot (05000513), Fernley, Nevada.
Evidence: 1914 SP Common Standard #22 combination depot, 187x26 ft, wood drop siding, colonial yellow/brown trim, east open porch on 3 square posts, central 2nd-story stationmaster quarters piercing 1st roof with pyramidal hip roof + 3 chimneys, low hip 1st roof wide overhang, north rectangular bay window (5 tall windows), freight doors 2+2 N/S west + baggage doors, loading dock wrap west ~3 ft high, tall 4/1 windows. Photo 1: bay, porch, 2nd story pairs.
Match: cand0 score 44.9, name exact, 20.1 m, 566 m2, 46.4x12.2 m incl dock south/porch east; model length to footprint (nomination 57 m incl dock), main depth 8 m, dock south-west, porch east (+u).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (2026-12-30, HELD judge): model extended to nomination 57 m centred on anchor (footprint too-small), projecting north bay with 5 tall windows, 2+2 freight/baggage doors per side as plain panels, colonial yellow/brown palette, raised hip/pyramidal pitches."""
import math, sys
from pathlib import Path
REF="05000513"; NAME='Fernley and Lassen Railway Depot'; GERS="3312dc24-9e8d-4588-9b6b-217de504a5cd"
ANG=0; EAVE=4.0; TOTAL=9.6
WALL=[0.92,0.74,0.36,1]; ROOF=[0.46,0.38,0.31,1]; ACCENT=[0.24,0.17,0.11,1]; TEXTURE="clapboard"
ANCHOR=(-119.23764291666667,39.6055196)
FOOTPRINTS=[
 {'gersId': '3312dc24-9e8d-4588-9b6b-217de504a5cd', 'version': 1, 'outline': [[-119.2376244, 39.6055562], [-119.2379491, 39.605556], [-119.237949, 39.6054461], [-119.2374083, 39.6054466], [-119.2374085, 39.6055564], [-119.2375182, 39.6055563], [-119.2376244, 39.6055562]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d3aef83c35cf5dc0ed7195dd82cd434035a7dc8e3acf5dc0c3f2e7db82cd43406b47718e3acf5dc0d17eff417fcd4340221395b231cf5dc0b93c31467fcd4340b7d26bb331cf5dc016f142df82cd43401b4d897f33cf5dc082316cde82cd4340d3aef83c35cf5dc0ed7195dd82cd4340",-119.23764291666667,39.6055196)
T,_th=uv_transform(ANG)

def massing(s):
    # Nomination 187 ft (57 m) overall, centred on footprint anchor; footprint
    # outline (46 m) is too small / dock-truncated, flagged in README.
    s.walls(-25.5,19.5,-4,4,0.5,4.0); s.roof_hip(-25.5,19.5,-4,4,4.0,6.1,inset=4,over=0.9)
    s.walls(-2,10,-3.6,3.6,4.0,7.2); s.roof_hip(-2,10,-3.6,3.6,7.2,9.2,inset=3.4,over=0.7)
    s.box(-28.5,14,-8,-4,0,0.9,mat='accent'); s.box(-28.5,-25.5,-4,4,0,0.9,mat='accent')
    s.walls(19.5,28.5,-4,4,0.5,3.6,sides='NSW')
    s.walls(2,7,4,5.3,0.5,3.7,sides='NEW'); s.roof_hip(2,7,3.8,5.3,3.7,4.6,inset=1.2,over=0.35)
def openings(s):
    # 2 freight + 2 baggage doors each side, west half; plain dark panels (no X/transom)
    for u in (-22,-17,-12,-7.5):
     s.win(((19.5,4),(-25.5,4)),(19.5-u)/45,2.1,0.9,3.5,'rect')
     s.win(((-25.5,-4),(19.5,-4)),(u+25.5)/45,2.1,0.9,3.5,'rect')
    for u in (-3,0.5,12,16):
     s.win(((19.5,4),(-25.5,4)),(19.5-u)/45,1.0,1.3,3.4)
    for u in (-3,1,12,16):
     s.win(((-25.5,-4),(19.5,-4)),(u+25.5)/45,1.0,1.3,3.4)
    s.win(((19.5,-4),(19.5,4)),0.5,1.6,0.5,3.4,'rect')
    # north bay: 3 front + 1 each side = 5 tall windows
    for u in (3.0,4.5,6.0): s.win(((7,5.3),(2,5.3)),(7-u)/5,0.95,1.1,3.4)
    s.win(((7,4),(7,5.3)),0.5,0.8,1.1,3.4); s.win(((2,5.3),(2,4)),0.5,0.8,1.1,3.4)
    for u in (0,2.2,6,8.2): s.win(((10,3.6),(-2,3.6)),(10-u)/12,0.95,4.9,6.8)
    for u in (0,2.2,6,8.2): s.win(((-2,-3.6),(10,-3.6)),(u+2)/12,0.95,4.9,6.8)
def refine(s):
    for v in (-3.4,0,3.4): s.column(28.1,v,0.5,3.6,0.18,mat='accent')
    s.roof_hip(19.5,28.9,-4,4,3.6,5.1,inset=3,over=0.5)
    for u in (0,4,8): s.chimney(u,0,8.0,9.7,w=0.6,mat='accent')
    s.band(-25.5,19.5,-4,4,3.7,4.0,mat='accent',off=0.09)
    s.band(-2,10,-3.6,3.6,6.9,7.2,mat='accent',off=0.09)
    s.steps(((-25.5,-8),(19.5,-8)),0.85,w=1.6,top=0.9,n=4)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.0/2nd ridge 8.6 m: 2-story centre + 1-story wings, Photo 1 proportions.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
