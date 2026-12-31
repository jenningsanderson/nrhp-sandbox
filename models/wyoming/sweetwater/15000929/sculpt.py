#!/usr/bin/env python3
"""Saints Cyril and Methodius Catholic Church and Rectory, 633 Bridger Ave., Rock Springs (15000929). Stage 5 fix of stage-3 HELD mean 2.90.
Evidence: 1925 Romanesque creamy-yellow brick, gable green-metal roof, raised basement, 125ft tower south facade buttresses, arch entry/dentils, 3+3 tower windows, belfry paired arches, corner finial turrets, steep white cone+16ft cross, 6 buttresses/arched stained glass per side, semi-octagon apse, rear wings, very tall slender chimney NW corner. Rectory 1920 red-brick bungalow west, 1950s lighter front addition clearly delineated, arched entry. Cached nomination text + photos viewed.
Match: Church 88dd87ac v2 named point-in 499m2; rectory 6d2712d6 v2 163m2 west front aligned; both modelled, FOOTPRINTS unchanged. footprintProblem wrong-shape (outline incl buttresses/wings, height 6.55 vs 38.1 tower); anchor church ring mean unverified, never NRHP point.
u at -5deg from east, metres rel primary ring vertex-mean anchor. No args, writes candidate.gltf stage 5. No generator/textures.
"""
FOOTPRINTS=[{'gersId': '88dd87ac-6402-42a5-84f9-94df35fbf2a0', 'version': 2, 'outline': [[-109.2197588, 41.5915655], [-109.2199895, 41.5915798], [-109.2199963, 41.5915227], [-109.2199308, 41.5915186], [-109.2199538, 41.5913076], [-109.2198728, 41.5913026], [-109.2197836, 41.591297], [-109.2197642, 41.5914709], [-109.2197083, 41.5914674], [-109.2197002, 41.59154], [-109.2197612, 41.5915438], [-109.2197588, 41.5915655]]}, {'gersId': '6d2712d6-1cf6-4459-bd9b-e978d9288f01', 'version': 2, 'outline': [[-109.220114, 41.591272], [-109.219999, 41.591272], [-109.219999, 41.591425], [-109.220114, 41.591425], [-109.220114, 41.591272]]}]
import math, sys
from pathlib import Path
REF="15000929"; NAME='Saints Cyril and Methodius Catholic Church and Rectory'; GERS="88dd87ac-6402-42a5-84f9-94df35fbf2a0"
ANG=-5; EAVE=11.0; TOTAL=38.1
WALL=[0.9, 0.73, 0.46, 1]; ROOF=[0.25, 0.45, 0.42, 1]; ACCENT=[0.55, 0.34, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-109.219831525, 41.59147345); WKB="0103000000010000000c00000086c03687104e5bc090f8156bb8cb4440a8fdd64e144e5bc0b3fc0ae3b8cb44406d6f5c6b144e5bc0baab0d04b7cb44408558a258134e5bc0e4fca8e1b6cb444061681ab9134e5bc029f0a9f7afcb4440eb515d65124e5bc01785b8cdafcb44409e8c3bef104e5bc0889cbe9eafcb444039f5dc9d104e5bc091048651b5cb444039ca66b30f4e5bc038d32934b5cb44402e7b6d910f4e5bc04f232d95b7cb444080bb4791104e5bc066930db5b7cb444086c03687104e5bc090f8156bb8cb4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR); T,_th=uv_transform(ANG)
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.0m total 38.1m; see README.')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Nave + south tower; creamy-yellow brick wall brightened so it renders
    # creamy (stage 3 read flat grey), white (trim) spire cone + cross.
    s.walls(-9.5,6.5,-11,11.5,0,1.4,mat="accent")
    s.walls(-9.5,6.5,-11,11.5,1.4,11)
    s.roof_gable(-9.5,6.5,-11,11.5,11,15.5,axis="v",over=0.4,mat="roof",gable="wall")
    s.walls(-4.6,1.6,-17.5,-11,0,24)
    s.cone(-1.5,-14.2,4.6,24,35.5,mat="trim",seg=8)
    s.box(-1.65,-1.35,-14.35,-14.05,35.5,38.1,"accent")
    s.box(-2.3,-0.7,-14.3,-14.1,36.9,37.2,"accent")
    # Semi-octagon apse + rear one-story wings.
    s.prism([(-6,11.5),(3,11.5),(1.5,15),(-1.5,16.2),(-4.5,15)],0,8,mat="wall",cap="roof")
    s.walls(-12.5,-9.5,7,11.5,0,5); s.box(-12.6,-9.4,6.9,11.6,5,5.35,"roof")
    s.walls(6.5,9.5,7,11.5,0,5); s.box(6.4,9.6,6.9,11.6,5,5.35,"roof")
    # NW chimney SEATED in nave roof slope at NW corner (stage 3 floated at
    # z13-19 beside tower): base below slope surface, tall slender stack.
    s.chimney(-8.5,10.4,10.4,16.9,w=0.85,mat="accent")
    # Entry arch + dentil cornice, 3 rectangular + 3 arched tower windows.
    s.win(((-3.6,-17.5),(0.6,-17.5)),0.5,3.0,1.2,6.2,"arch",mat="trim")
    s.win(((-3.2,-17.5),(0.2,-17.5)),0.5,2.2,1.2,4.6,"door")
    s.band(-4.6,1.6,-17.5,-11,6.35,6.75,mat="trim",off=0.16)
    for u in (-3.4,-1.5,0.4):
        s.win(((u-0.45,-17.5),(u+0.45,-17.5)),0.5,0.75,8,12.5)
        s.win(((u-0.45,-17.5),(u+0.45,-17.5)),0.5,0.75,15,18.5,"arch",mat="roof")
    # Belfry: PAIRED arched louvred openings per face (not one solid arch),
    # dentil bands below/above.
    for c in (-2.75,-0.25):
        s.win(((c-0.55,-17.5),(c+0.55,-17.5)),0.5,1.1,19.6,23.4,"arch")
    for side in (-4.6,1.6):
        for c in (-15.6,-12.9):
            s.win(((side,c-0.55),(side,c+0.55)),0.5,1.1,19.6,23.4,"arch")
    s.band(-4.6,1.6,-17.5,-11,18.7,19.3,mat="trim",off=0.14)
    s.band(-4.6,1.6,-17.5,-11,23.6,24.1,mat="trim",off=0.16)
    # Corner finial turrets at proper scale: brick shafts + green caps.
    for u,v in ((-4.6,-17.5),(1.6,-17.5),(-4.6,-11),(1.6,-11)):
        s.cyl(u,v,0.72,19.3,25.4,mat="wall",seg=8)
        s.cone(u,v,0.88,25.4,28.1,mat="roof",seg=8)
    # Sides: six buttresses interspersed with arched stained glass (muted
    # teal glazing, mat=roof) in regular rhythm; front flanking arches.
    for side in (-9.5,6.5):
        for i in range(6):
            v=-8+i*3.4
            s.win(((side,v-0.8),(side,v+0.8)),0.5,1.3,3.5,9.5,"arch",mat="roof")
            s.box(side-0.45,side+0.45,v+1.25,v+2.15,0,10.2,"wall")
    for u in (-7.5,4.5):
        s.win(((u-0.8,-11),(u+0.8,-11)),0.5,1.3,3.5,9.5,"arch",mat="roof")
    for u,v in ((-9.5,-11),(6.5,-11)): s.box(u-0.7,u+0.7,v-0.7,v+0.7,0,8.5,"wall")
    s.band(-9.5,6.5,-11,11.5,10.55,11.05,mat="trim",off=0.12)
    s.steps(((-4.2,-17.5),(1.2,-17.5)),0.5,w=4.6,top=1.2,n=5)
    # Rectory at bungalow scale inside 163m2 footprint: 1950s lighter-brick
    # (creamy wall) 2-story front addition delineated from 1920 red-brick
    # (accent) original behind; arched entry, regular window rhythm.
    s.walls(-22.5,-14.0,-19.5,-14.5,0,6.2)
    s.roof_hip(-22.5,-14.0,-19.5,-14.5,6.2,7.7,inset=2.2,over=0.35,mat="roof")
    s.walls(-22.5,-14.0,-14.5,-6.5,0,5.4,mat="accent")
    s.roof_gable(-22.5,-14.0,-14.5,-6.5,5.4,7.5,axis="v",over=0.35,mat="roof",gable="accent")
    s.band(-22.5,-14.0,-19.5,-14.5,6.0,6.3,mat="trim",off=0.1)
    s.win(((-19.0,-19.5),(-17.5,-19.5)),0.5,1.3,0.3,3.1,"arch",mat="trim")
    s.win(((-18.7,-19.5),(-17.8,-19.5)),0.5,0.85,0.3,2.7,"door")
    for u in (-21.3,-15.2):
        s.win(((u-0.8,-19.5),(u+0.8,-19.5)),0.5,1.4,1.2,3.3)
        s.win(((u-0.7,-19.5),(u+0.7,-19.5)),0.5,1.2,4.1,5.7)
    s.win(((-19.0,-19.5),(-17.5,-19.5)),0.5,1.2,4.1,5.7)
    for v in (-17,-11,-8):
        s.win(((-22.5,v-0.7),(-22.5,v+0.7)),0.5,1.2,1.4,3.4)
    for v in (-11,-8):
        s.win(((-14.0,v-0.7),(-14.0,v+0.7)),0.5,1.2,1.4,3.4)
    return s
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-rejudge","heldReason":"stage3 HELD mean 2.90; stage5 fix pending independent re-judge; see README"}))
