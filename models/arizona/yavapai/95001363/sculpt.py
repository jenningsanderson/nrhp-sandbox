#!/usr/bin/env python3
"""Arizona Pioneers' Home (95001363), 300 S. McCormick St., Prescott.
Evidence: Arizona Pioneers' Home: 3-story Classical Revival red brick common bond, granite ashlar foundation, cross-shaped original with central block, large covered east front porch, square side wings, hipped composition-shingle roofs, central hipped dormer with paired windows, one brick chimney at main/north hip intersection, 1/1 windows evenly spaced, Classical columns in threes, 1916/1926/1929 wings same treatment. Photo p.1 viewed.
MATCH: score 90 point-in-footprint, 2784m2 merged complex of main+annex wings; modelled as three hipped wings following L outline, openings on outer modelled walls only. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 15deg from east; openings placed on modelled sub-block walls, never bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95001363"; NAME="Arizona Pioneers' Home"; GERS="b5c23e0b-2e7a-4d0a-9803-5269cfeb817c"
ANG=15; EAVE=10.5; TOTAL=13.6
WALL=[0.5, 0.24, 0.18, 1]; ROOF=[0.34, 0.3, 0.28, 1]; ACCENT=[0.93, 0.91, 0.86, 1]; TEXTURE="brick"
ANCHOR=(-112.4743358125,34.537355937499996)
FOOTPRINTS=[{'gersId': 'b5c23e0b-2e7a-4d0a-9803-5269cfeb817c', 'version': 2, 'outline': [[-112.474405, 34.537061], [-112.473908, 34.537175], [-112.473956, 34.537318], [-112.473997, 34.537309], [-112.474079, 34.537552], [-112.474156, 34.537535], [-112.474215, 34.53771], [-112.474592, 34.537624], [-112.474547, 34.537491], [-112.474482, 34.537506], [-112.474438, 34.537376], [-112.474546, 34.537352], [-112.474502, 34.537223], [-112.474574, 34.537206], [-112.474544, 34.537116], [-112.474432, 34.537141], [-112.474405, 34.537061]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000c503caa65c1e5cc0817a336abe44414004543882541e5cc0499d8026c24441408def8b4b551e5cc0acc612d6c6444140bc5983f7551e5cc0596c938ac64441401b2e724f571e5cc01ff30181ce444140f04c6892581e5cc049ba66f2cd4441407311df89591e5cc0b75d68aed34441405ebc1fb75f1e5cc0b9c5fcdcd04441408e5a61fa5e1e5cc07a724d81cc4441409a22c0e95d1e5cc0afb321ffcc444140b37e33315d1e5cc0e1d39cbcc8444140a69c2ff65e1e5cc0583849f3c7444140bef8a23d5e1e5cc05ad427b9c34441400b62a06b5f1e5cc0849b8c2ac3444140d520cced5e1e5cc044149337c0444140410b09185d1e5cc09d2b4a09c1444140c503caa65c1e5cc0817a336abe444140",-112.4743358125,34.537355937499996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-14.8,20.8,19.5,34.8,0,EAVE); s.roof_hip(-14.8,20.8,19.5,34.8,EAVE,TOTAL,7.0,over=0.5)
    s.walls(-8.5,28.4,-13.1,19.5,0,EAVE); s.roof_hip(-8.5,28.4,-13.1,19.5,EAVE,TOTAL,10.0,over=0.5)
    s.walls(-14.7,32.6,-29.7,-13.1,0,EAVE); s.roof_hip(-14.7,32.6,-29.7,-13.1,EAVE,TOTAL,7.5,over=0.5)
    s.walls(-25.4,-14.7,-20.7,-10.4,0,6.5); s.roof_hip(-25.4,-14.7,-20.7,-10.4,6.5,8.6,4.0,over=0.4)
    E=((28.4,-13.1),(28.4,19.5)); N=((-14.8,34.8),(20.8,34.8)); Sth=((32.6,-29.7),(-14.7,-29.7)); W=((-14.8,34.8),(-14.8,19.5))
    for seg,n in ((E,7),(N,9),(Sth,11)):
        for i in range(n):
            t=(i+0.5)/n
            for h0,h1 in ((1.2,3.0),(4.4,6.4),(7.8,9.8)): s.win(seg,t,0.95,h0,h1)
    for t in (0.3,0.7):
        for h0,h1 in ((1.2,3.0),(4.4,6.4),(7.8,9.8)): s.win(W,t,0.95,h0,h1)
    s.win(E,0.5,1.8,3.4,6.2,'door')
    # two-level front porch attached to east wall of central wing, Classical columns + railings
    for lvl,(z0,z1) in enumerate(((3.3,6.6),(6.6,9.9))):
        s.box(28.4,31.6,-6,13,z0-0.25,z0,mat='trim')
        for v in (-5,-1,3,7,12): s.column(31.2,v,z0,z1,0.16)
        s.rail(((31.45,-5.8),(31.45,12.8)),z0+0.1,z0+1.0,n=18)
    s.box(28.4,31.8,-6.2,13.2,9.9,10.25,mat='roof')
    s.dormer(24.5,3.0,'E',11.0,w=2.2,h=1.7,depth=2.2)
    s.chimney(12,19.5,11.5,14.8,1.0)
    s.band(-8.5,28.4,-13.1,19.5,0,1.1,mat='trim',off=0.15)
    s.band(-14.8,20.8,19.5,34.8,9.9,10.5,mat='trim',off=0.12)
    s.steps(((31.6,-6),(31.6,13)),0.5,w=3.2,top=3.3,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 13.6m from nomination stories/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
