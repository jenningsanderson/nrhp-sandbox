#!/usr/bin/env python3
"""Tuftonboro United Methodist Church (97000505), N side of NH 171, E of jct. with Durgan Rd., Tuftonboro.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Greek Revival church c1853, tall gable main block SW front 2-story, sides 1-story tall, granite foundation clapboard paneled pilasters heavy box cornice returns, asphalt roof, 2 stucco chimneys rear slopes; 3-bay front two entries pilasters/sidelights pseudo-pedimental cornices, three 6/6 second windows shutters; sides three tall 12/12; two-stage belfry astride front ridge, octagonal metal spire globe/weathervane; 1-story rear wing offset. Photo 1 viewed.
MATCH: Chosen 11d1d1b2 score90 point-in-footprint 313.1m2 main+rear wing L shape; confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -31.6deg, v depth/rear as noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="97000505"; NAME="Tuftonboro United Methodist Church"; GERS="11d1d1b2-7088-4d25-9800-5d9e29e1f375"
ANG=-31.6; EAVE=6.8; TOTAL=20.0
WALL=[0.94, 0.92, 0.88, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.3, 0.34, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-71.2206354,43.6958615)
FOOTPRINTS=[
 {'gersId': '11d1d1b2-7088-4d25-9800-5d9e29e1f375', 'version': 4, 'outline': [[-71.2205782, 43.6959728], [-71.2206552, 43.6958833], [-71.2206803, 43.6958946], [-71.2207813, 43.695777], [-71.2206478, 43.6957171], [-71.2204698, 43.6959242], [-71.2205782, 43.6959728]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000007acd06f41dce51c0e973ffa215d945404fecfc361fce51c091aa37b412d94540c6d743a01fce51c0443b021313d9454060c4e34721ce51c08d2782380fd94540cc3bf3171fce51c04de207420dd945405d305d2d1cce51c05bbf4f0b14d945407acd06f41dce51c0e973ffa215d94540",-71.2206354,43.6958615)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing / Stage 2 openings / Stage 3 refinement (final script folds all)
    s.walls(-5.1,7.6,-14.1,1.2,0,6.8); s.roof_gable(-5.1,7.6,-14.1,1.2,6.8,10.5,axis='v',over=0.4)
    s.walls(-2.6,7.7,1.2,12.9,0,3.6); s.roof_gable(-2.6,7.7,1.2,12.9,3.6,6.0,axis='v',over=0.3)
    s.walls(-0.6,3.1,-14.1,-10.4,6.8,11.6); s.walls(0.0,2.5,-13.6,-10.9,11.6,14.8)
    s.band(-5.1,7.6,-14.1,1.2,0,0.8,mat='accent',off=0.05)
    # Openings/features
    F=((-5.1,-14.1),(7.6,-14.1))
    for t in (0.2,0.8): s.win(F,t,1.25,0.8,3.6,'door')
    for t in (0.2,0.5,0.8): s.win(F,t,0.95,4.4,6.3)
    for seg in (((-5.1,1.2),(-5.1,-14.1)),((7.6,-14.1),(7.6,1.2))):
        for t in (0.2,0.5,0.8): s.win(seg,t,1.05,2.0,5.6)
    Bk=((7.7,12.9),(-2.6,12.9))
    for t in (0.25,0.5,0.75): s.win(Bk,t,0.85,1.2,2.9)
    for seg in (((-0.6,-14.1),(3.1,-14.1)),((0.0,-13.6),(2.5,-13.6))):
        s.win(seg,0.5,0.9,8.2 if seg[0][1]==-14.1 else 12.4,10.6 if seg[0][1]==-14.1 else 14.2,'arch')
    # Materials/refinement
    s.cone(1.25,-12.25,1.85,14.8,19.6,mat='roof',seg=8); s.cyl(1.25,-12.25,0.16,19.6,20.0,mat='accent',seg=8)
    s.band(-0.6,3.1,-14.1,-10.4,11.25,11.6,mat='trim',off=0.12)
    s.band(0.0,2.5,-13.6,-10.9,14.45,14.8,mat='trim',off=0.12)
    s.band(-5.1,7.6,-14.1,1.2,6.3,6.8,mat='trim',off=0.1)
    s.chimney(-3.4,-0.5,7.6,10.2,w=0.7,mat='trim'); s.chimney(5.9,-0.5,7.6,10.2,w=0.7,mat='trim')
    for t in (0.2,0.8): s.steps(F,t,w=2.0,top=0.8,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.8m/ridge 10.5m; total 20.0m incl octagonal spire, photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
