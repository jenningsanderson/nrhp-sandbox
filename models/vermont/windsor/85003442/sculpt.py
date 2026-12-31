#!/usr/bin/env python3
"""Greenwood House (85003442), Chester, Windsor County, VT.
Evidence: Wood-frame clapboard gable-roof Greek Revival house superimposed Queen Anne features (Section 7).
Evidence: Elaborate two-story Queen Anne porch with circular corner tower southeast, two-story bay window emulating tower, gabled entrance pavilion spindlework pediment.
Evidence: Porch high slate hip roof, second story above entrance, turns east eaves one bay; front/rear chimneys flared caps. Photos viewed.
Match: confident (point-in-footprint, score 90; current name Gingerbread Apartments). Chosen 06671ec1-c8dd-4aa6-8422-8442c4ca004f score 90.0 dist 0.0m.
Footprint problem: footprint merges house+porch+rear; sub-blocks + tower modelled, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 74.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="85003442"; NAME='Greenwood House'; GERS="06671ec1-c8dd-4aa6-8422-8442c4ca004f"
ANG=74.6; EAVE=7.0; TOTAL=10.4
WALL=[0.92, 0.9, 0.85]; ROOF=[0.42, 0.44, 0.48]; ACCENT=[0.36, 0.48, 0.42]; TEXTURE="clapboard"
ANCHOR=(-72.58666697931035, 43.25784655862069)
FOOTPRINTS=[
 {'gersId': '06671ec1-c8dd-4aa6-8422-8442c4ca004f', 'version': 1, 'outline': [[-72.5868061, 43.2577627], [-72.5866921, 43.2577433], [-72.5866837, 43.2577356], [-72.5866784, 43.2577342], [-72.5866641, 43.2577319], [-72.5866533, 43.2577353], [-72.586643, 43.2577439], [-72.5866421, 43.2577525], [-72.5866449, 43.25776], [-72.5866343, 43.2577858], [-72.5866641, 43.2577898], [-72.586657, 43.2578102], [-72.5866446, 43.257814], [-72.5866368, 43.2578197], [-72.5866334, 43.2578297], [-72.5866368, 43.2578392], [-72.5866489, 43.2578425], [-72.5866433, 43.2578541], [-72.5866728, 43.2578597], [-72.5866437, 43.2579574], [-72.586543, 43.2579387], [-72.5865123, 43.2580203], [-72.5866328, 43.2580414], [-72.5866427, 43.2580106], [-72.5867095, 43.258021], [-72.5867437, 43.2579133], [-72.586784, 43.2579206], [-72.5867924, 43.2578937], [-72.5867586, 43.2578891], [-72.5868061, 43.2577627]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001e000000f9252c3b8e2552c078503f5efea045409494055d8c2552c0ae2182bbfda045402926ca398c2552c0e981ea7afda0454041518f238c2552c0c6072c6ffda045402fcf94e78b2552c067d1e05bfda04540ca6548ba8b2552c02b436678fda0454059db148f8b2552c02b9f8ac0fda045403c7d4e8b8b2552c02bfbae08fea045405ff70c978b2552c0c51b9947fea045408f4d976a8b2552c0c52f0620ffa045402fcf94e78b2552c0061f9441ffa045400c3ecdc98b2552c0a1c9b4ecffa0454000d8ca958b2552c0b939950c00a1454053a813758b2552c0dce1653c00a1454071efd0668b2552c000b8489000a1454053a813758b2552c03bd0f9df00a1454000efd3a78b2552c06b82a8fb00a14540b9fa56908b2552c0dc51f75c01a14540fa5c120c8c2552c06a3af18b01a14540e27904928b2552c06f6182bf04a14540a8aca6eb892552c0b66fa42204a14540e9cce26a892552c0201a27cf06a14540b3b04c648b2552c0cd01278007a14540fabbd28d8b2552c0bb82c87d06a1454029b000a68c2552c0325706d506a1454094a872358d2552c00a5a924d03a145403a747ade8d2552c07bfbce8a03a14540a5e2b5018e2552c016ac27a902a145406469f1738d2552c0583f918202a14540f9252c3b8e2552c078503f5efea04540",-72.58666697931035,43.25784655862069)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-12.2,12.5,-4.9,11.3,0,7.0)
    s.roof_gable(-12.2,12.5,-4.9,11.3,7.0,10.4,axis='u')
    s.walls(12.3,21.8,-7.0,8.4,0,5.8,mat='trim')
    s.roof_gable(12.3,21.8,-7.0,8.4,5.8,8.4,axis='u',gable='trim')
    # openings / identity features
    W(((-12.2,-4.9),(12.5,-4.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2)
    W(((12.5,11.3),(-12.2,11.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2)
    W(((-12.2,11.3),(-12.2,-4.9)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.2)
    W(((12.5,-4.9),(12.5,11.3)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.2)
    W(((-12.2,-4.9),(12.5,-4.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.2,6.6)
    W(((12.5,11.3),(-12.2,11.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.2,6.6)
    W(((-12.2,11.3),(-12.2,-4.9)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.6)
    W(((12.5,-4.9),(12.5,11.3)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.6)
    W(((12.3,-7.0),(21.8,-7.0)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((21.8,8.4),(12.3,8.4)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((12.3,8.4),(12.3,-7.0)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0)
    W(((21.8,-7.0),(21.8,8.4)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0)
    W(((12.3,-7.0),(21.8,-7.0)),[0.167, 0.5, 0.833],1.05,3.9,5.6)
    W(((21.8,8.4),(12.3,8.4)),[0.167, 0.5, 0.833],1.05,3.9,5.6)
    W(((12.3,8.4),(12.3,-7.0)),[0.125, 0.375, 0.625, 0.875],1.05,3.9,5.6)
    W(((21.8,-7.0),(21.8,8.4)),[0.125, 0.375, 0.625, 0.875],1.05,3.9,5.6)
    s.win(((-12.2,-4.9),(12.5,-4.9)),0.6,1.25,0.25,2.85,'door')
    s.cyl(11.0,-3.5,2.3,0,10.8,mat='wall',seg=14); s.cone(11.0,-3.5,2.8,10.8,13.8,mat='roof',seg=14)
    s.box(-12.2,12.5,-6.7,-4.9,3.4,3.7,mat='roof'); s.box(-2,12.5,-6.7,-4.9,6.6,6.9,mat='roof')
    for u in (-11,-6,-1,4,9): s.column(u,-6.5,0,6.6,r=0.11)
    s.pyramid(5,-5.8,1.6,1.2,3.7,5.2,mat='roof')
    # materials / refinement
    s.band(-12.2,12.5,-4.9,11.3,6.5,7.0,mat='trim',off=0.1); s.chimney(-6,3,9.8,11.4,w=0.8,mat='accent')

    # stage-5 fix: partition, steep front gable, bay, tower, porch detail
    for v in (-4.9,11.3): s.box(12.12,12.48,v-0.18,v+0.18,0,7.0,mat='trim')
    s.walls(1.8,8.2,-6.1,-4.2,0,7.0)
    s.roof_gable(1.8,8.2,-6.1,3.2,7.0,11.6,axis='v',over=0.22)
    s.brackets(((1.9,-6.22),(8.1,-6.22)),7.0,n=9)
    for h0,h1 in ((1.0,3.2),(4.2,6.6),(7.6,9.6)):
        s.win(((1.8,-6.14),(8.2,-6.14)),0.5,1.15,h0,h1)
    s.cyl(-4.6,-4.9,1.95,0,6.9,mat='wall',seg=12)
    s.cone(-4.6,-4.9,2.35,6.9,8.6,mat='roof',seg=12)
    for h0,h1 in ((1.0,3.2),(4.2,6.4)):
        s.win(((-5.7,-6.72),(-3.5,-6.72)),0.5,1.25,h0,h1)
    s.cyl(11.0,-3.5,2.68,0,10.9,mat='wall',seg=14)
    s.cone(11.0,-3.5,3.15,10.9,14.0,mat='roof',seg=14)
    for h0,h1 in ((1.2,3.6),(4.6,7.0),(7.9,10.2)):
        s.win(((9.9,-6.05),(12.1,-6.05)),0.5,1.05,h0,h1)
    s.rail(((-12.0,-6.6),(12.3,-6.6)),0.15,1.05,n=34)
    s.rail(((-1.8,-6.6),(12.3,-6.6)),3.7,4.6,n=20)
    s.brackets(((-12.0,-6.72),(12.3,-6.72)),3.4,n=24)
    s.roof_gable(3.4,6.8,-7.6,-4.9,3.7,5.5,axis='v',gable='trim',over=0.14)
    s.win(((3.4,-7.68),(6.8,-7.68)),0.5,0.8,4.15,4.95,'disc')
    for u in (3.7,6.5): s.column(u,-7.35,0,3.7,r=0.14)
    for u,v in ((-8.0,3.2),(5.0,7.5)):
        s.chimney(u,v,9.4,11.6,w=0.85,mat='wall')
        s.box(u-0.62,u+0.62,v-0.62,v+0.62,11.25,11.65,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/ridge 10.4m, tower 13.8m; Overture height 10.1m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
