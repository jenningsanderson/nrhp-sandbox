#!/usr/bin/env python3
"""Hampstead Meetinghouse (80000301), Emerson Ave., Hampstead.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1749 two-story gable frame meetinghouse, originally 40x50ft, five-bay south facade, centre door; 1793 west tower 11ft square, 48ft to bell deck, arcaded octagonal belfry, ogee dome, spire +50ft, weathervane; enclosed hip-roof porch east end; 1936 two-story NW addition flush with tower; white clapboard, tall multi-pane sash, pedimented doors. Photo 1 (south facade, tower left) viewed.
MATCH: confident (exact name match). Chosen 3c8b678b v2 score29.2 dist35.2m area242.6 name 'Hampstead Meeting House' (name-sim 0.98) - name convergence overrides distance. REJECTED nearer a8d66564 Saint Annes Church 1173.9m2 dist22.5 (wrong identity/size) and 2ecfbd11 Hampstead Town Hall 451m2 dist74.7 (wrong identity). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 33.1deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000301"; NAME="Hampstead Meetinghouse"; GERS="3c8b678b-2cb5-40ca-bc78-a102a1a2aade"
ANG=33.1; EAVE=7.0; TOTAL=29.9
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-71.17938171,42.87537822)
FOOTPRINTS=[
 {'gersId': '3c8b678b-2cb5-40ca-bc78-a102a1a2aade', 'version': 2, 'outline': [[-71.1793729, 42.8754558], [-71.1795626, 42.8753645], [-71.1794974, 42.8753013], [-71.1794571, 42.8753163], [-71.1794267, 42.8752883], [-71.1792787, 42.8753614], [-71.179307, 42.8753972], [-71.1792695, 42.8754164], [-71.1793007, 42.8754527], [-71.1793445, 42.8754283], [-71.1793729, 42.8754558]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000007ad278d87acb51c0f80b87ef0e7045406ca521f47dcb51c02acaa5f10b704540e4ada9e27ccb51c0b9d27cdf097045403de2a1397ccb51c0ef13515d0a704540de2120ba7bcb51c025896f7209704540a4575e4d79cb51c02497a4d70b704540683c11c479cb51c04781f4030d704540e6eac72679cb51c0e73004a50d70454098a9a4a979cb51c0f2d885d50e704540eb8d5a617acb51c0173fd7080e7045407ad278d87acb51c0f80b87ef0e704540",-71.17938171,42.87537822)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.5,6.0,-6.1,6.5,0,7.0)  # main 14.5x12.6m ~ 50x40ft
    s.roof_gable(-8.5,6.0,-6.1,6.5,7.0,10.2,axis='u',over=0.35)
    s.walls(-12.5,-8.5,-1.8,1.8,0,14.6)  # west tower 11ft sq, 48ft to bell deck, centred on gable
    s.walls(-13.0,-8.5,1.8,6.8,0,6.6)  # 1936 NW addition
    s.roof_gable(-13.0,-8.5,1.8,6.8,6.6,8.6,axis='u',over=0.25)
    s.walls(6.0,10.0,-1.5,3.3,0,3.6)  # enclosed east porch
    s.roof_hip(6.0,10.0,-1.5,3.3,3.6,5.2,1.6,over=0.25)
    s.cyl(-10.5,0.0,1.55,14.6,17.6,mat='wall',seg=8)  # arcaded octagonal belfry
    s.cone(-10.5,0.0,1.85,17.6,19.6,mat='roof',seg=8)  # ogee dome approx
    s.cone(-10.5,0.0,1.05,19.6,29.9,mat='wall',seg=8)  # tall spire

    F=((-8.5,-6.1),(6.0,-6.1)); Bk=((6.0,6.5),(-8.5,6.5))
    for u in (-6.6,-3.7,-1.25,1.2,3.9): s.win(F,(u+8.5)/14.5,1.05,3.9,6.3)
    for u in (-6.6,-3.7,1.2,3.9): s.win(F,(u+8.5)/14.5,1.05,1.0,3.2)
    s.win(F,(-1.25+8.5)/14.5,1.5,0.15,3.1,'door')
    for u in (-6,-2,2,4.5): s.win(Bk,(6.0-u)/14.5,1.0,1.2,3.4); s.win(Bk,(6.0-u)/14.5,1.0,4.0,6.2)
    s.win(((-12.5,-1.8),(-8.5,-1.8)),0.5,1.4,0.15,2.9,'door')  # tower door
    s.win(((10.0,-1.5),(10.0,3.3)),0.5,1.0,1.1,2.9)
    for k in range(4):
        a=math.radians(45+90*k); s.win(((-10.5+1.5*math.cos(a)-0.5,-1.5*math.sin(a)),(-10.5+1.5*math.cos(a)+0.5,-1.5*math.sin(a))),0.5,0.7,15.0,17.2,'arch')

    s.band(-8.5,6.0,-6.1,6.5,6.55,7.0,mat='trim',off=0.1)
    s.band(-12.7,-8.3,-2.0,2.0,14.25,14.65,mat='trim',off=0.12)  # bell-deck cornice
    s.rail(((-12.4,-1.9),(-8.6,-1.9)),14.65,15.55,n=9)  # belfry balcony rail, front
    s.box(-2.3,-0.2,-6.45,-6.05,3.15,3.75,mat='trim')  # door pediment block
    s.box(-11.5,-9.5,-2.15,-1.75,2.95,3.5,mat='trim')
    s.chimney(4.8,4.6,8.6,11.4,w=0.85,mat='accent')  # east rear chimney in photo
    s.column(-10.5,0.0,29.7,30.7,r=0.05,mat='accent')  # weathervane rod
    s.steps(F,(-1.25+8.5)/14.5,w=2.0,top=0.35,n=2)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m two stories; total 29.9m = 48ft tower to bell deck + 50ft spire per nomination.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
