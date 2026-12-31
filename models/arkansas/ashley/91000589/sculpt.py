#!/usr/bin/env python3
"""Hamburg Presbyterian Church (91000589), Jct. of Cherry and Lincoln Sts., Hamburg.
Evidence: 1871, Craftsman remodelling c.1920, single-story wood frame, rectangular plan sanctuary/vestibule west, vestry east, gable asphalt roof, square hipped tower/belfry near northern slope at west end, weatherboard/novelty/half-timbering, cypress blocks. West front large semicircular leaded stained transom over pair 4/4 sash, double-leaf entry near north wall, five 4/4 windows each N/S side, east two windows + door, Craftsman brackets/knee braces, rafter tails. Photo viewed: white, west gable, arched window, belfry left/north. Photos PDF placeholder; plates in Text viewed.
MATCH: score 37.6, dist 2.4m, area 315.7m2, margin 23.6; 25.6x12.7m rectangle fits church plan; identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v 90deg CCW. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="91000589"; NAME='Hamburg Presbyterian Church'; GERS="172da090-bab3-444b-b542-a54fd60de7a0"
ANG=0; EAVE=4.4; TOTAL=7.4
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.28, 0.27, 0.26, 1]; ACCENT=[0.35, 0.45, 0.55, 1]; TEXTURE="wood"
ANCHOR=(-91.79470930,33.22551544)
FOOTPRINTS=[{'gersId': '172da090-bab3-444b-b542-a54fd60de7a0', 'version': 4, 'outline': [[-91.7948194, 33.2254718], [-91.7945459, 33.2254688], [-91.7945441, 33.2255809], [-91.7948177, 33.2255839], [-91.7948194, 33.2254718]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007c4e3052def256c0cb958b42dc9c4040f0ea0bd7d9f256c05a226129dc9c4040b42e7fcfd9f256c0160dbed5df9c40400bf20e4bdef256c08780e8eedf9c40407c4e3052def256c0cb958b42dc9c4040",-91.79470930,33.22551544)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-12.6,12.6,-6.2,6.2,0,EAVE)
    s.roof_gable(-12.6,12.6,-6.2,6.2,EAVE,TOTAL,axis='u',over=0.55)
    s.walls(-11.2,-8.2,3.2,6.2,4.0,8.2)  # square tower north-west slope
    s.pyramid(-9.7,4.7,1.9,1.9,8.2,9.4)  # low hipped belfry roof (truncated read)
    s.box(-11.6,-7.8,2.8,6.6,7.85,8.2,mat='trim')
def openings(s):
    Wf=((-12.6,6.2),(-12.6,-6.2)); Ef=((12.6,-6.2),(12.6,6.2)); N=((-12.6,6.2),(12.6,6.2)); S=((12.6,-6.2),(-12.6,-6.2))
    s.win(Wf,0.42,2.6,1.1,4.15,'arch')  # stained semicircular transom + pair sash
    s.win(Wf,0.82,1.5,0.25,2.7,'door')
    for seg in (N,S):
        for t in (0.14,0.32,0.5,0.68,0.86): s.win(seg,t,1.05,1.25,3.55)
    s.win(Ef,0.28,1.0,1.25,3.4); s.win(Ef,0.72,1.0,1.25,3.4); s.win(Ef,0.52,1.05,0.25,2.6,'door')
    s.win(((-11.2,6.2),(-8.2,6.2)),0.5,1.7,6.7,7.85)  # belfry opening north
    s.win(((-11.2,3.2),(-11.2,6.2)),0.5,1.7,6.7,7.85)
def refine(s):
    s.brackets(((-12.6,6.2),(12.6,6.2)),4.4,n=14); s.brackets(((12.6,-6.2),(-12.6,-6.2)),4.4,n=14); s.brackets(((-12.6,6.2),(-12.6,-6.2)),4.4,n=7)
    s.band(-12.6,12.6,-6.2,6.2,0.95,1.15,mat='trim',off=0.05)  # half-timber field line
    s.band(-12.6,12.6,-6.2,6.2,3.65,3.82,mat='trim',off=0.05)
    s.box(-13.1,-12.5,3.4,5.6,2.75,2.95,mat='roof')  # entry hood
    s.steps(((-12.6,3.2),(-12.6,5.8)),0.5,w=1.8,top=0.35,n=3)
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refine(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 7.4m from nomination form, story count and photo proportion; Overture height 4.863229751586914 not used as eave.",photo_credit="NRHP nomination Text PDF photo plates")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
