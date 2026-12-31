#!/usr/bin/env python3
"""Cabot, Louis, House (83004015), Windmill Hill Rd., Dublin.
Evidence read/viewed: NPS nomination Text (Section 7 inventory form) + Photos PDF, cache-cheshire-4. 1887-88 massive square Shingle Style house, 3.5 stories, 2.5-story gabled wing at angle to rear, verandahs and bay windows, large projecting gabled double dormer on front, bordered 2/2 sash, white painted surfaces (orig dark), dark shutters in photo, two tall brick chimneys, clipped/steep gables. Massive 4-story barn in complex is a separate footprint, not modelled. Photo viewed facing NE: front gable left, verandah wrapping front+side.
MATCH: assumptive identity_held: 26.2m (just over 25m) but massive 385.8m2 complex outline converges with massive square 3.5-story house + angled rear wing; next candidate 168m rejected by distance/size. GERS 157ae96e-39ce-49e4-b9d0-e1fb413982b4 v4, score 13.8, dist 26.2m, area 385.8m2, Overture 2026-12-16.0. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004015"; NAME="Cabot, Louis, House"; GERS="157ae96e-39ce-49e4-b9d0-e1fb413982b4"
ANG=0; EAVE=9.0; TOTAL=13.0
WALL=[0.92, 0.9, 0.86, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.38, 0.24, 0.19, 1]; TEXTURE="shingle"
ANCHOR=(-72.0364388125, 42.89068574375)
FOOTPRINTS=[
 {'gersId': '157ae96e-39ce-49e4-b9d0-e1fb413982b4', 'version': 4, 'outline': [[-72.0363863, 42.8905497], [-72.0363275, 42.8905694], [-72.0362711, 42.8905693], [-72.0362711, 42.890701], [-72.0363537, 42.890701], [-72.036413, 42.8907963], [-72.0364743, 42.8907758], [-72.036495, 42.8908092], [-72.0365499, 42.8908092], [-72.03655, 42.8908009], [-72.0365108, 42.890738], [-72.0365109, 42.8907182], [-72.036491, 42.8906863], [-72.036491, 42.8906217], [-72.0364627, 42.8905761], [-72.0364627, 42.8905498], [-72.0363863, 42.8905497]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001100000070213427540252c0377b5688fd714540821c9430530252c0bfe8972dfe7145408e120544520252c02b29c12cfe7145408e120544520252c0dbc1887d02724540ac25789e530252c0dbc1887d027245408d093197540252c0ebf2f79c057245403f694d98550252c0bc8800f104724540ecdd1fef550252c0eb7c2e0906724540034b64d5560252c0eb7c2e0906724540ceaacfd5560252c0aa5f8ec305724540dafc6431560252c0f8a6e9b303724540a45cd031560252c0db79d10d037245404be658de550252c064bf3802027245404be658de550252c0d04d51e4ff7145408701a667550252c0b30ccc65fe7145408701a667550252c0cc3a2d89fd71454070213427540252c0377b5688fd714540",-72.0364388125,42.89068574375)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: square 13x13m main mass (was 18x16.7) inside oversize complex
    # footprint, narrower 2.5-storey rear wing, real wrapping verandah with
    # deck+depth, projecting bay windows, shuttered regular sash.
    s.walls(0.2,13.2,-14.5,-1.5,0,9.0)  # square 3.5-storey main
    s.roof_gable(0.2,13.2,-14.5,-1.5,9.0,12.7,axis="v",over=0.4)
    s.walls(-6.2,1.8,-1.5,9.0,0,6.8)  # 2.5-storey rear wing, NW arm
    s.roof_gable(-6.2,1.8,-1.5,9.0,6.8,9.7,axis="v",over=0.35)
    # wrapping verandah: deck, roof, columns front (south) + east
    s.box(0.2,15.0,-16.4,-14.5,0,0.4,mat='trim')
    s.box(13.2,15.0,-16.4,-1.5,0,0.4,mat='trim')
    s.roof_shed_v(0.0,15.1,-16.5,-14.4,3.15,3.65,over=0.1)
    s.roof_shed_u(13.1,15.1,-16.5,-1.4,3.65,3.15,over=0.1)
    for u in (0.6,3.6,6.7,9.8,12.8,14.7): s.column(u,-16.1,0.4,3.2,0.13)
    for v in (-12.5,-8.5,-4.5,-1.9): s.column(14.7,v,0.4,3.2,0.13)
    s.rail(((0.4,-16.25),(14.8,-16.25)),0.4,1.15,n=18)
    # bay windows: two-storey front bay + east bay, capped
    s.walls(8.6,11.6,-15.7,-14.5,0.4,6.3)
    s.roof_hip(8.6,11.6,-15.7,-14.5,6.3,7.1,0.7,over=0.2)
    for t in (0.22,0.5,0.78):
        s.win(((8.6,-15.7),(11.6,-15.7)),t,0.8,1.1,2.9)
        s.win(((8.6,-15.7),(11.6,-15.7)),t,0.8,4.2,6.0)
    s.walls(13.2,14.4,-9.5,-6.0,0.4,6.3)
    s.roof_hip(13.2,14.4,-9.5,-6.0,6.3,7.1,0.7,over=0.2)
    for t in (0.25,0.55,0.85):
        s.win(((14.4,-9.5),(14.4,-6.0)),t,0.8,1.1,2.9)
        s.win(((14.4,-9.5),(14.4,-6.0)),t,0.8,4.2,6.0)
    F=((0.2,-14.5),(13.2,-14.5)); E=((13.2,-14.5),(13.2,-1.5)); W=((0.2,-1.5),(0.2,-14.5))
    for t in (0.14,0.34,0.54):
        s.win(F,t,1.0,1.0,2.9); s.win(F,t,1.0,4.2,6.1); s.win(F,t,0.95,6.9,8.6)
        # dark shutters flanking upper front sash
        u=0.2+t*13.0
        for du in (-0.72,0.72): s.box(u+du-0.16,u+du+0.16,-14.62,-14.5,4.2,6.1,mat='accent')
    s.win(F,0.44,1.2,0.4,2.9,'door')
    for t in (0.18,0.82):
        s.win(E,t,1.0,4.2,6.1); s.win(E,t,0.95,6.9,8.6)
    for t in (0.25,0.55,0.85):
        s.win(W,t,0.95,1.0,2.9); s.win(W,t,0.95,4.2,6.1)
    for t in (0.3,0.6):
        s.win(((-6.2,9.0),(1.8,9.0)),t,0.95,1.0,2.8)
        s.win(((-6.2,9.0),(1.8,9.0)),t,0.95,3.9,5.8)
    s.dormer(4.2,-13.4,'S',8.4,w=2.8,h=2.0,depth=2.2)  # projecting gabled double dormer
    s.dormer(10.0,-13.4,'S',8.4,w=1.4,h=1.7,depth=1.8)
    s.chimney(3.6,-8.0,10.6,13.8,w=1.0,mat='accent')  # tall brick chimneys
    s.chimney(9.6,-4.0,10.2,13.2,w=1.0,mat='accent')
    s.band(0.2,13.2,-14.5,-1.5,6.55,6.8,mat='trim',off=0.07)
    s.steps(((0.2,-16.4),(15.0,-16.4)),0.4,w=2.2,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 13.0m from 3.5-story form + photo; Overture height 5.2m rejected as ML underestimate for 3.5 stories.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
