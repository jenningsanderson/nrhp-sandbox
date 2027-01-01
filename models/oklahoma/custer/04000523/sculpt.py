#!/usr/bin/env python3
"""Y Service Station and Cafe (04000523), 1733 Neptune Dr., Clinton.
Evidence read/viewed: 1937 Mission Revival Y Service Station and Cafe, white stucco, flat roof, curved/raised parapet, blue metal-tile mansard canopies and blue rowlock coping. North point two stories (office above plate-glass station front, Route 66 shield sign, casements wrapping east), dropping to one story for south two-thirds: enclosed service bay centre-west with small windows, cafe plate glass south-west, south door+horizontal window, east rear with restroom doors and exterior stair to upper door. Photos 1-3 viewed (north and east elevations).
MATCH: score 90.0 point-in-footprint, margin 90 over 243m neighbour; 23.9x9.4m rectangle on NE-SW axis fits the trapezoidal plan approximately; clipped corners not in ML outline, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 70.2deg from east, u -12.0..12.0m, v -4.7..4.7m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="04000523"; NAME="Y Service Station and Cafe"; GERS="4afbb3a8-cf12-4389-80eb-6269d704eb03"
ANG=70.2; EAVE=3.9; TOTAL=7.2; U0,U1=-12.0,12.0; V0,V1=-4.7,4.7
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.16, 0.32, 0.58, 1]; ACCENT=[0.12, 0.2, 0.38, 1]; TEXTURE="stucco"
ANCHOR=(-98.9800812,35.4825633)
FOOTPRINTS=[{'gersId': '4afbb3a8-cf12-4389-80eb-6269d704eb03', 'version': 4, 'outline': [[-98.9799879, 35.4826509], [-98.9800855, 35.4826792], [-98.9801745, 35.4824757], [-98.9800769, 35.4824474], [-98.9799879, 35.4826509]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000723e2b1fb8be58c047713381c7bd41402a7288b8b9be58c0cf3a996ec8bd4140e277d32dbbbe58c0af4e84c3c1bd41402a447694b9be58c026851ed6c0bd4140723e2b1fb8be58c047713381c7bd4140",-98.9800812,35.4825633)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))

def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: massing - two-story north point, one-story south two-thirds, flat roofs
    s.walls(U0,3.5,V0,V1,0,3.9)
    s.walls(3.5,U1,V0,V1,0,7.0)
    s.box(U0,3.5,V0,V1,3.9,4.05,mat='trim')
    s.box(3.5,U1,V0,V1,7.0,7.15,mat='trim')
    # Stage 2: openings
    s.win(E,0.5,5.0,0.4,2.9)                 # north plate glass
    s.win(E,0.28,1.2,4.6,6.2); s.win(E,0.72,1.2,4.6,6.2)   # upper casements
    s.win(N,0.85,4.0,0.4,2.9)                # west station plate glass
    s.win(N,0.96,1.1,0.15,2.7,'door')        # truncated-corner entry (approx)
    s.win(N,0.85,3.4,4.6,6.2)                # west upper casements
    s.win(N,0.47,0.8,1.6,2.4); s.win(N,0.53,0.8,1.6,2.4)   # enclosed service bay
    s.win(N,0.16,5.0,0.4,2.9)                # cafe plate glass
    s.win(S,0.82,1.1,0.15,2.7,'door'); s.win(S,0.45,2.6,1.5,2.5)  # south door+window
    s.win(Wd,0.30,1.4,1.4,2.6)               # south-end west window (rear side)
    # east rear: restroom doors + upper door
    s.win(((3.5,V0),(U1,V0)),0.55,1.0,0.15,2.5,'door')
    s.win(((3.5,V0),(U1,V0)),0.80,1.0,0.15,2.5,'door')
    s.win(((3.5,V0),(U1,V0)),0.30,1.2,4.4,6.0,'door')
    # Stage 3: blue tile mansard canopies, pilasters, parapet, shield sign, stair
    s.box(U1,U1+0.75,-2.8,2.8,2.95,3.45,mat='roof')        # north canopy
    s.box(5.2,11.0,V1,V1+0.75,2.95,3.45,mat='roof')        # west station canopy
    s.box(-11.0,-5.0,V1,V1+0.75,2.95,3.45,mat='roof')      # cafe awning
    s.box(U0-0.7,U0,-3.2,1.2,2.95,3.45,mat='roof')         # south awning
    for u in (-11.8,-2.0,3.5,11.8):
        s.box(u-0.28,u+0.28,V1-0.05,V1+0.22,0,3.9,mat='trim')   # west pilasters
    s.box(11.7,12.25,V1-0.3,V1+0.05,0,7.0,mat='trim')
    s.box(11.7,12.25,V0-0.05,V0+0.3,0,3.9,mat='trim')
    s.band(U0,3.5,V0,V1,3.75,4.05,mat='accent',off=0.10)    # blue coping
    s.band(3.5,U1,V0,V1,6.85,7.15,mat='accent',off=0.10)
    s.box(U1,U1+0.18,-0.95,0.95,4.15,6.35,mat='trim')       # Route 66 shield panel (lettering not modelled)
    s.win(E,0.5,1.5,4.5,6.0,'disc')
    for i in range(7):                                       # exterior stair, east side
        s.box(4.2+i*0.55,4.75+i*0.55,V0-1.0,V0,0,0.55+i*0.55,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 7.2m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
