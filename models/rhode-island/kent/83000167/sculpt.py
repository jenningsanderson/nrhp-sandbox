#!/usr/bin/env python3
"""Gardiner, Capt. Oliver, House (83000167), Warwick, Kent County, RI.
Evidence: ca.1750, 2.5-story gambrel-roofed timber-framed clapboard Colonial, irregular six-bay east facade, central doorway with transom/Federal interlace frieze behind early-20th-c. entrance portico (east), open porch south, 1.5-story gambrel ell north, two brick end chimneys (20th-c. exterior south, original interior north, massive), 12/12 windows. Photo ph-1 street/east facade facing NW: long gambrel slope, portico centre, south exterior chimney left, north chimney with date plaque right, ell beyond.
Match: Chosen 0f62d40e score 90.0 point-in-footprint dist 0.0m area 191.0m2, 23.4x8.2m NNE rectangle converging with east facade + north ell in one merged outline; margin over 489fdbe3 (18.4, 21.6m, 76.9m2 NW neighbour). Identity confident; footprint merged main+ell.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 76 deg.
No procedural generator; explicit dimensions from evidence above. Final model only (stage-5 judge fix folded in; earlier stages in rounds/)."""
import sys
from pathlib import Path
REF="83000167"; NAME="Gardiner, Capt. Oliver, House"; GERS="0f62d40e-d5ab-4aad-8596-eba2331ffe88"
ANG=76; EAVE=5.6; TOTAL=9.2
WALL=[0.94, 0.93, 0.89]; ROOF=[0.32, 0.3, 0.28]; ACCENT=[0.52, 0.27, 0.21]; TEXTURE="clapboard"
ANCHOR=(-71.44875480, 41.66972540)
FOOTPRINTS=[
 {'gersId': '0f62d40e-d5ab-4aad-8596-eba2331ffe88', 'version': 2, 'outline': [[-71.4488376, 41.6696319], [-71.4487414, 41.6696138], [-71.448672, 41.6698189], [-71.4487682, 41.669837], [-71.4488376, 41.6696319]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000c54d57c1b9dc51c0de6d837fb6d544401f57d92db8dc51c0a3f9ade7b5d5444061a8c30ab7dc51c011df2ea0bcd54440079f419eb8dc51c04c530438bdd54440c54d57c1b9dc51c0de6d837fb6d54440",-71.44875480,41.66972540)
T,_th=uv_transform(ANG)
def gambrel(s,u0,u1,eave,breakh,ridge,hw=4.45):
    # gambrel profile across v (-hw..hw), ridge along u; explicit to this building
    prof=[(-hw,eave),(-hw*0.61,breakh),(0,ridge),(hw*0.61,breakh),(hw,eave)]
    for (v0,h0),(v1,h1) in zip(prof,prof[1:]):
        s.B.roof_quad("roof",(s.T(u0,v0),h0),(s.T(u1,v0),h0),(s.T(u1,v1),h1),(s.T(u0,v1),h1))
    for u in (u0+0.25,u1-0.25):
        pts=[(v,h) for v,h in prof]
        for i in range(1,len(pts)-1):
            s.B.g.triangle("wall",P(s.T(u,pts[0][0]+0.25),eave),P(s.T(u,pts[i][0]),pts[i][1]),P(s.T(u,pts[i+1][0]),pts[i+1][1]))

def build():
    s=UVSculptor(PTS,T,_th)
    win=lambda *a,**k: s.win(*a,mat="roof",**k)  # dark sash; accent = brick/stone/teal
    # stage-1 massing: main block south (u -11.7..2.5), gambrel ell north (u 2.5..11.7); east facade v=-4.2
    s.walls(-11.7,2.5,-4.2,4.2,0,5.6); gambrel(s,-11.7,2.5,5.6,8.0,9.2)
    s.walls(2.5,11.2,-3.4,3.4,0,3.9); gambrel(s,2.5,11.2,3.9,5.6,6.5,hw=3.65)  # 1.5-story ell, subordinate to main
    for u in (-10.0,-7.8,-2.2,0.1,1.9):  # irregular six-bay east facade (5 windows + central door)
        win(((-11.7,-4.2),(2.5,-4.2)),(u+11.7)/14.2,0.95,1.0,3.0); win(((-11.7,-4.2),(2.5,-4.2)),(u+11.7)/14.2,0.95,3.7,5.3)
    win(((-11.7,-4.2),(2.5,-4.2)),0.5,1.15,0.15,2.75,"door"); win(((-11.7,-4.2),(2.5,-4.2)),0.5,0.95,3.7,5.3)
    for u in (5.2,8.6):
        win(((2.5,-3.4),(11.2,-3.4)),(u-2.5)/8.7,0.9,0.9,2.7)
    for u in (-8.5,-4.6,0.0,6.5):
        win(((2.5,4.2),(-11.7,4.2)),(u+11.7)/14.2 if u<2.5 else 0.7,0.9,1.0,3.0)
    for v in (-2.0,2.0):
        win(((-11.7,-4.2),(-11.7,4.2)),(v+4.2)/8.4,0.9,1.0,3.0); win(((-11.7,-4.2),(-11.7,4.2)),(v+4.2)/8.4,0.9,3.7,5.3)
    s.chimney(-11.9,0,0,10.4,w=1.15,mat="accent")  # south exterior brick chimney
    s.chimney(2.2,0,7.4,10.2,w=1.35,mat="accent")  # massive north interior chimney
    for u in (-5.9,-3.1):
        s.column(u,-6.55,0,3.1,r=0.13); s.column(u,-4.7,0,3.1,r=0.13)  # 4-column east portico
    s.box(-6.2,-2.8,-6.9,-4.2,3.1,3.45,mat="trim"); s.roof_gable(-6.2,-2.8,-6.9,-4.2,3.45,4.35,axis="v",over=0.15)
    for v in (-2.8,0.0,2.8): s.column(-13.5,v,0,2.9,r=0.11)  # south open porch on south end wall
    s.box(-13.8,-11.7,-3.2,3.2,2.9,3.15,mat="trim")
    s.band(-11.7,2.5,-4.2,4.2,5.35,5.62,mat="trim",off=0.09); s.band(-11.7,2.5,-4.2,4.2,0,0.5,mat="roof",off=0.07)  # stone foundation
    s.box(-5.35,-3.65,-4.35,-4.15,2.8,3.15,mat="trim")  # Federal interlace frieze band over door
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m/gambrel ridge 9.2m from 2.5 stories + photo gambrel proportion; Overture h6.17 is ML roof under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
