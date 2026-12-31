#!/usr/bin/env python3
"""Starr House (71000232).
Evidence: NPS Text Sec.7 + Photos exterior street elevation p.11. 2.5-storey brick house, three windows wide, Flemish bond front above 14th course, marble belt course between floors, single dormer, marble voussoirs/sills, shutters; summer kitchen NE encased in brick, rear addition; connected to 1312 King St. MATCH: top candidate named Jacob Starr House, score 43.9, dist 15.7m, area 154.8m2. Footprint merges 1310 (NW block u-7.3..0.8,v-6.5..4.2, front SW v=-6.5) with attached 1312 (SE block u0.8..8.4,v-1..6.5, recessed front); 1312 modelled only as attached massing to fill footprint and flagged not the NRHP house. Anchor unverified.
Frame u at 153.9 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="71000232"; NAME="Starr House"; GERS="f1828fd2-81eb-44e8-bdc5-414663f19b0f"
ANG=153.9; EAVE=6.8; TOTAL=10.2
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.3, 0.29, 0.29, 1]; ACCENT=[0.13, 0.15, 0.17, 1]; TEXTURE="brick"
ANCHOR=(-75.54471054545455, 39.748138)
FOOTPRINTS=[{'gersId': 'f1828fd2-81eb-44e8-bdc5-414663f19b0f', 'version': 1, 'outline': [[-75.5447079, 39.7480979], [-75.5446972, 39.7480938], [-75.5446563, 39.7480793], [-75.544601, 39.748161], [-75.5446731, 39.7481897], [-75.5446824, 39.7481753], [-75.544716, 39.7481887], [-75.5447361, 39.7481577], [-75.5447938, 39.7481794], [-75.5448322, 39.7481189], [-75.54472, 39.7480763], [-75.5447079, 39.7480979]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('0103000000010000000c000000dd17867edce252c0675a07acc1df4340420ea551dce252c091aba289c1df4340dd0319a6dbe252c044280010c1df43409c1727bedae252c0439259bdc3df4340b3e08fecdbe252c01e5a1aaec4df43403cad9113dce252c066964e35c4df4340e8667fa0dce252c04edeb6a5c4df4340d69ccdf4dce252c013e0aaa1c3df43401184d0e6dde252c03c45b357c4df4340b233e087dee252c07f82305cc2df4340895e46b1dce252c0d3b4d5f6c0df4340dd17867edce252c0675a07acc1df4340',-75.54471054545455,39.748138)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-7.5,1,-6.7,4.4,0,0.3,mat='trim'); s.box(0.6,8.6,-1.2,6.7,0,0.3,mat='trim')
    s.walls(-7.3,0.8,-6.5,4.2,0,6.8)  # Starr House 1310, NW block
    s.roof_gable(-7.3,0.8,-6.5,4.2,6.8,9.8,axis='u',over=0.4)
    # Stage 5: attached 1312 lowered and kept plain (no dormer/belt course/
    # shutters) so it reads as subordinate attached massing, not a twin of
    # the Starr House; identity detail concentrated on 1310.
    s.walls(0.8,8.4,-1,6.5,0,5.8)  # attached 1312 King (in footprint, NOT the NRHP house)
    s.roof_gable(0.8,8.4,-1,6.5,5.8,8.2,axis='u',over=0.35)

def openings(s):
    s.win(((-7,-6.5),(-5,-6.5)),0.5,1.15,0.15,3.1,'door')
    for u in (-3.6,-0.6): s.win(((u-1,-6.5),(u+1,-6.5)),0.5,1.0,1.0,3.5)
    for u in (-6,-3.6,-0.6): s.win(((u-1,-6.5),(u+1,-6.5)),0.5,1.0,4.2,6.4)
    s.win(((3.4,-1),(5,-1)),0.5,1.15,0.15,3.0,'arch')
    for u in (1.8,6.8): s.win(((u-1,-1),(u+1,-1)),0.5,0.95,1.0,3.1); s.win(((u-1,-1),(u+1,-1)),0.5,0.95,3.8,5.5)
    for u in (-5,-2): s.win(((u+1,4.2),(u-1,4.2)),0.5,0.9,1.2,3.4); s.win(((u+1,4.2),(u-1,4.2)),0.5,0.9,4.2,6.2)
    for u in (3,6): s.win(((u+1,6.5),(u-1,6.5)),0.5,0.9,1.2,3.1); s.win(((u+1,6.5),(u-1,6.5)),0.5,0.9,3.8,5.5)
    # formerly blank side/gable walls, regular bays only
    for v in (-4,-1): s.win(((-7.3,v+1),(-7.3,v-1)),0.5,0.9,1.2,3.4); s.win(((-7.3,v+1),(-7.3,v-1)),0.5,0.9,4.2,6.2)
    s.win(((-7.3,0),(-7.3,-2.2)),0.5,0.65,7.3,8.5)  # Starr gable attic window
    for v in (1,4): s.win(((8.4,v-1),(8.4,v+1)),0.5,0.9,1.2,3.1); s.win(((8.4,v-1),(8.4,v+1)),0.5,0.9,3.8,5.5)

def refine(s):
    s.dormer(-3.4,-5.4,'S',7.0,w=1.15,h=1.45,depth=1.6)  # single front dormer
    s.band(-7.3,0.8,-6.5,4.2,3.75,3.95,mat='trim',off=0.09)  # marble belt course
    s.band(-7.3,0.8,-6.5,4.2,6.55,6.8,mat='trim',off=0.1)
    # Starr front identity (Sec.7/photo): shutters + marble sills/voussoir
    # lintels on every front window, marble door surround; none on 1312.
    for u,h0,h1 in ((-3.6,1.0,3.5),(-0.6,1.0,3.5),(-6,4.2,6.4),(-3.6,4.2,6.4),(-0.6,4.2,6.4)):
        s.box(u-0.85,u-0.52,-6.62,-6.5,h0,h1,mat='accent'); s.box(u+0.52,u+0.85,-6.62,-6.5,h0,h1,mat='accent')
        s.box(u-0.6,u+0.6,-6.64,-6.5,h0-0.14,h0,mat='trim'); s.box(u-0.6,u+0.6,-6.64,-6.5,h1,h1+0.16,mat='trim')
    s.box(-6.85,-6.65,-6.64,-6.5,0.1,3.3,mat='trim'); s.box(-5.35,-5.15,-6.64,-6.5,0.1,3.3,mat='trim')
    s.box(-6.85,-5.15,-6.64,-6.5,3.1,3.35,mat='trim')
    s.chimney(0.4,-1,8.4,10.4,w=0.95); s.chimney(7.8,2.7,7.0,8.8,w=0.9)
    s.steps(((-7,-6.5),(-5,-6.5)),0.5,w=1.7,top=0.4,n=2)


def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8/ridge 9.8m, chimney 10.4m from 2.5-storey street Photo p.11; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
