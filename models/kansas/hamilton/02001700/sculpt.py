#!/usr/bin/env python3
"""Menno Community Hall (02001700), NE4, NE4, NE4, NE4, S. 15, T. 26S, R. 49W, Kendall.
Evidence: NPS nomination Section 7 + Photos viewed (SE view). 1937 WPA one-story native limestone hall over cement basement, coursed ashlar, light brown stone with rose streaks, water table at ~4 ft, wood-framed cedar-shingle roof, approx 36x76 ft, small cross-gabled wing projecting south near rear (west). East front: stepped-gabled vestibule, two doors with large paned lights + transoms under projecting gable, high oculus with double arched stone frame/keystones above. North/south: four tall 15-light steel windows evenly spaced with dressed stone lintels/keystones, small 6-light basement windows below water table (4 south, 5 north + shorter 9-light fifth north window). Wing south face two small windows + basement window, east face basement door with fanlight. Chimney rising from center of west wall. Cornerstone tablets NE corner.
MATCH: Sole candidate, score 27.9 (<34), dist 12.1 m - assumptive nearest<=25 m, identity_held per brief. Convergence is strong: isolated rural site, footprint 26.9x14.4 m with south-west wing notch matching the documented cross-gabled rear wing, main block depth 11.6 m vs stated 36 ft (11.0 m); length oversize vs stated 76 ft (23.2 m) is ML/OSM outline slack. No competing candidate. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east, v north (angle 0, footprint axes are cardinal). No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02001700"; NAME="Menno Community Hall"; GERS="bfc42afb-fe05-407a-8189-06b31f8a208c"
ANG=0.0; EAVE=4.7; TOTAL=7.4
WALL=[0.7, 0.58, 0.45, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.3, 0.27, 0.23, 1]; TEXTURE="stone"
ANCHOR=(-101.56442406666667,37.79427196666666)
FOOTPRINTS=[
 {'gersId': 'bfc42afb-fe05-407a-8189-06b31f8a208c', 'version': 2, 'outline': [[-101.5642509, 37.7942489], [-101.5642534, 37.7943504], [-101.5645564, 37.7943457], [-101.5645533, 37.7942199], [-101.5644649, 37.7942213], [-101.5644655, 37.7942456], [-101.5642509, 37.7942489]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000458fceaf1c6459c02631adf2a9e5424009ea4aba1c6459c042c81e46ade54240d7af2ab1216459c0ef9bb11eade5424054162aa4216459c08c2a68ffa8e542405b4f6331206459c0afa4260ba9e54240198ee733206459c0f77efed6a9e54240458fceaf1c6459c02631adf2a9e54240",-101.56442406666667,37.79427196666666)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing - main hall + south-west cross-gabled wing
    s.walls(-11.64,15.23,-2.9,8.67,0,EAVE)
    s.roof_gable(-11.64,15.23,-2.9,8.67,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(-11.64,-3.6,-5.76,-2.9,0,3.9)
    s.roof_gable(-11.64,-3.6,-5.76,-2.9,3.9,5.6,axis='v',over=0.3)
    # Stage 2: openings - east front, tall side windows, basement lights
    E=((15.23,-2.9),(15.23,8.67)); S=((15.23,-2.9),(-11.64,-2.9)); N=((-11.64,8.67),(15.23,8.67))
    WS=((-3.6,-5.76),(-11.64,-5.76)); WE=((-3.6,-5.76),(-3.6,-2.9)); W=((-11.64,8.67),(-11.64,-2.9))
    # East entrance doors on the vestibule's OUTER east face (u=16.15), not hidden
    # behind it on the main wall; transoms above each door.
    VE=((16.15,0.6),(16.15,5.2))
    s.win(VE,0.32,1.15,0.25,2.95,'door'); s.win(VE,0.68,1.15,0.25,2.95,'door')
    s.win(VE,0.32,1.15,3.0,3.35); s.win(VE,0.68,1.15,3.0,3.35)
    s.win(E,0.5,1.0,4.85,5.85,'disc')  # oculus seated fully in the east gable
    for u in (-1.0,4.0,9.0,13.5):  # four south tall windows, all east of/clear of wing
        seg=((u+1.0,-2.9),(u-1.0,-2.9)); s.win(seg,0.5,1.15,1.5,4.15); s.win(seg,0.5,0.85,0.25,1.05)
    for t in (0.22,0.45,0.68,0.88):
        s.win(N,t,1.15,1.5,4.15); s.win(N,t,0.85,0.25,1.05)
    s.win(N,0.07,0.95,1.9,4.0)  # shorter westernmost north window
    s.win(WS,0.35,0.9,1.6,3.2); s.win(WS,0.7,0.9,1.6,3.2); s.win(WS,0.5,0.8,0.25,1.0)
    s.win(WE,0.5,1.05,0.1,2.5,'door')
    # Stage 3: water table, stepped vestibule gable, chimney, cornerstone
    s.band(-11.64,15.23,-2.9,8.67,1.15,1.35,mat='trim',off=0.1)
    s.box(15.23,16.15,0.6,5.2,0,3.6,mat='wall')  # vestibule projection
    s.roof_gable(15.23,16.15,0.6,5.2,3.6,5.0,axis='u',over=0.2)
    s.box(15.23,15.45,7.6,8.67,1.35,2.3,mat='accent')  # cornerstone tablets NE
    s.chimney(-11.64,2.9,4.2,7.9,0.85)
    s.steps(VE,0.5,w=3.2,top=0.35,n=2)  # steps at vestibule doors
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.7m/total 7.4m; see README evidence/heights note.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
